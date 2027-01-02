/* Cached premultiplied RGBA blur of the bird only. All math is integer ARM7. */
enum { FOCUS_ART_W=50, FOCUS_ART_H=39, FOCUS_AREA_X=97, FOCUS_AREA_Y=32,
       FOCUS_AREA_W=104, FOCUS_AREA_H=62 };
static uint32_t focus_layers[7][FOCUS_ART_W*FOCUS_ART_H];
/* PLAY always enters through gameplay() -> field_backdrop() -> focus_capture().
   Only its idle animation needs that tile. FRAMING/FOCUS/HAPPY may reuse the
   bytes for a complete horizontal blur, consumed before the next level.
   Keep this separate from camera_output.watch, which survives dirty redraws. */
static union {
    uint32_t blur[FOCUS_ART_W*FOCUS_ART_H];
    Color idle[FOCUS_AREA_W*FOCUS_AREA_H];
} focus_work;
static unsigned focus_cached_bird,focus_drawn_level;
static unsigned selected_species(void) {
    return region_species(game_state.region,game_state.habitat*3+game_state.selection);
}
static uint32_t focus_average(uint32_t a,uint32_t b,uint32_t c) {
    return ((a+2*b+c+0x02020202u)>>2)&0x3f3f3f3fu;
}
static void focus_blur_levels(uint32_t layers[][FOCUS_ART_W*FOCUS_ART_H]) {
    uint32_t *focus_scratch=focus_work.blur;
    for(unsigned level=1;level<6;level++) {
        int radius=level<4?1:2;
        for(int y=0;y<FOCUS_ART_H;y++) for(int x=0;x<FOCUS_ART_W;x++) {
            unsigned i=y*FOCUS_ART_W+x;
            uint32_t a=x>=radius?layers[level-1][i-radius]:0;
            uint32_t c=x+radius<FOCUS_ART_W?layers[level-1][i+radius]:0;
            focus_scratch[i]=focus_average(a,layers[level-1][i],c);
        }
        for(int y=0;y<FOCUS_ART_H;y++) for(int x=0;x<FOCUS_ART_W;x++) {
            unsigned i=y*FOCUS_ART_W+x;
            uint32_t a=y>=radius?focus_scratch[i-radius*FOCUS_ART_W]:0;
            uint32_t c=y+radius<FOCUS_ART_H?focus_scratch[i+radius*FOCUS_ART_W]:0;
            layers[level][i]=focus_average(a,focus_scratch[i],c);
        }
    }
}
/* Use identical silhouettes in the search, the focused image and the print. */
static void activity_pixels(Color *art,unsigned id,unsigned pose,unsigned beat) {
    if(pose==FIELD_FLUTTER){bird_flight_pixels(art,id,beat&1);return;}
    bird_pixels(art,id,pose==FIELD_REST);
    if(pose==FIELD_FORAGE && (beat==2 || beat==5)){
        for(int x=21;x<38;x++){
            for(int y=14;y>0;y--)art[38*y+x]=art[38*(y-1)+x];
            art[x]=0x8000u;
        }
    }
    if(pose==FIELD_SING && (beat&3)!=3){
        int x=34+(beat&1);
        for(int y=1;y<=5;y++)if(art[y*38+x]==0x8000u)art[y*38+x]=INK;
        for(int y=1;y<=2;y++){
            if(art[38+x+y]==0x8000u)art[38+x+y]=INK;
            if(art[(4+y)*38+x-1]==0x8000u)art[(4+y)*38+x-1]=INK;
        }
    }
}
static void focus_prepare(unsigned id) {
    unsigned action=field_activity(&game_state),beat=field_activity_beat(&game_state);
    unsigned cache=1+id+(action<<6)+(beat<<8);
    if(focus_cached_bird==cache) return;
    Color art[38*27];
    for(unsigned pose=0;pose<2;pose++) {
        unsigned level=pose?6:0;
        if(pose)bird_pixels(art,(int)id,1);else activity_pixels(art,id,action,beat);
        for(unsigned i=0;i<FOCUS_ART_W*FOCUS_ART_H;i++) focus_layers[level][i]=0;
        for(unsigned y=0;y<27;y++) for(unsigned x=0;x<38;x++) {
            Color c=art[y*38+x];
            if(c!=0x8000u) focus_layers[level][(y+6)*FOCUS_ART_W+x+6]=
                (c&31u)|(((c>>5)&31u)<<8)|(((c>>10)&31u)<<16)|(32u<<24);
        }
    }
    focus_blur_levels(focus_layers);
    focus_cached_bird=cache;
}
static Color focus_blend(uint32_t foreground,Color background) {
    unsigned alpha=foreground>>24,remain=32-alpha;
    unsigned r=(foreground&63)+((background&31)*remain>>5);
    unsigned g=((foreground>>8)&63)+(((background>>5)&31)*remain>>5);
    unsigned b=((foreground>>16)&63)+(((background>>10)&31)*remain>>5);
    return RGB(r>31?31:r,g>31?31:g,b>31?31:b);
}
#include "watch_art.h"
static void focus_capture(void) {
    /* PLAY keeps its small idle tile. Capture unfiltered source data so a
       keepsake filter is applied once, when that tile reaches the lens. */
    for(int y=0;y<FOCUS_AREA_H;y++){
        Color *row=focus_work.idle+y*FOCUS_AREA_W;
        copy(row,watch_raw_row(y+FOCUS_AREA_Y)+FOCUS_AREA_X,FOCUS_AREA_W);
        watch_branch_row(row,FOCUS_AREA_X,FOCUS_AREA_X+FOCUS_AREA_W,y+FOCUS_AREA_Y);
    }
}
static void focus_bird(void) {
    static const uint8_t hops[]={0,3,6,4,2,0};
    unsigned happy=game_state.phase==HAPPY,level=happy?6:rules_focus_blur(&game_state);
    unsigned frame=happy?game_state.focus_ticks/12:0;
    if(frame>5)frame=5;
    int bx=watch_bird_x(),by=watch_bird_y()-(happy?hops[frame]:0);
    focus_prepare(selected_species());
    watch_begin(watch_sprite_box(bx,by,0));
    watch_sprite(focus_layers[level],bx,by,0);
    if(happy){
        static const char *const heart[]={"01100110","11111111","11111111","01111110","00111100","00011000"};
        for(int y=0;y<6;y++) for(int x=0;x<8;x++)
            if(heart[y][x]=='1') watch_ink(bx+22+x,by-21+y,RGB(31,13,14));
    } else watch_reticle(bx,by,33,23,level?GOLD:GREEN,0);
    watch_submit();
    focus_drawn_level=level;
}
