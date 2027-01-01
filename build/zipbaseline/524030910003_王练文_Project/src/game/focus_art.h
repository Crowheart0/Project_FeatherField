/* Cached premultiplied RGBA blur of the bird only. All math is integer ARM7. */
enum { FOCUS_ART_W=50, FOCUS_ART_H=39, FOCUS_AREA_X=110, FOCUS_AREA_Y=36,
       FOCUS_AREA_W=104, FOCUS_AREA_H=62 };
static uint32_t focus_layers[7][FOCUS_ART_W*FOCUS_ART_H];
static uint32_t focus_scratch[FOCUS_ART_W*FOCUS_ART_H];
static Color focus_background[FOCUS_AREA_W*FOCUS_AREA_H];
/* Both modes rebuild their staging pixels before each DMA transfer. */
static union {
    Color perched[FOCUS_AREA_W*FOCUS_AREA_H];
    Color flying[80][240];
} camera_output;
static unsigned focus_cached_bird,focus_drawn_level;
static uint32_t focus_average(uint32_t a,uint32_t b,uint32_t c) {
    return ((a+2*b+c+0x02020202u)>>2)&0x3f3f3f3fu;
}
static void focus_blur_levels(uint32_t layers[][FOCUS_ART_W*FOCUS_ART_H]) {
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
static void focus_prepare(unsigned id) {
    if(focus_cached_bird==id+1) return;
    Color art[38*27];
    for(unsigned pose=0;pose<2;pose++) {
        unsigned level=pose?6:0;bird_pixels(art,(int)id,(int)pose);
        for(unsigned i=0;i<FOCUS_ART_W*FOCUS_ART_H;i++) focus_layers[level][i]=0;
        for(unsigned y=0;y<27;y++) for(unsigned x=0;x<38;x++) {
            Color c=art[y*38+x];
            if(c!=0x8000u) focus_layers[level][(y+6)*FOCUS_ART_W+x+6]=
                (c&31u)|(((c>>5)&31u)<<8)|(((c>>10)&31u)<<16)|(32u<<24);
        }
    }
    focus_blur_levels(focus_layers);
    focus_cached_bird=id+1;
}
static Color focus_blend(uint32_t foreground,Color background) {
    unsigned alpha=foreground>>24,remain=32-alpha;
    unsigned r=(foreground&63)+((background&31)*remain>>5);
    unsigned g=((foreground>>8)&63)+(((background>>5)&31)*remain>>5);
    unsigned b=((foreground>>16)&63)+(((background>>10)&31)*remain>>5);
    return RGB(r>31?31:r,g>31?31:g,b>31?31:b);
}
static void focus_capture(void) {
    for(unsigned y=0;y<FOCUS_AREA_H;y++) for(unsigned x=0;x<FOCUS_AREA_W;x++)
        focus_background[y*FOCUS_AREA_W+x]=VRAM[(y+FOCUS_AREA_Y)*240+x+FOCUS_AREA_X];
    focus_prepare(region_species(game_state.region,game_state.habitat*3+game_state.selection));
}
static void focus_bird(void) {
    static const uint8_t hops[6]={0,3,6,4,2,0};
    unsigned happy=game_state.phase==HAPPY,level=happy?6:rules_focus_blur(&game_state);
    unsigned frame=happy?game_state.focus_ticks/12:0;
    int hop=happy?hops[frame<6?frame:5]:0;
    for(unsigned i=0;i<FOCUS_AREA_W*FOCUS_AREA_H;i++) camera_output.perched[i]=focus_background[i];
    for(int y=0;y<FOCUS_ART_H;y++) for(int x=0;x<FOCUS_ART_W;x++) {
        uint32_t color=focus_layers[level][y*FOCUS_ART_W+x];
        if(!(color>>24)) continue;
        for(int dy=0;dy<2;dy++) for(int dx=0;dx<2;dx++) {
            int px=x*2+dx,py=y*2-8-hop+dy;
            if((unsigned)px<FOCUS_AREA_W && (unsigned)py<FOCUS_AREA_H) {
                unsigned index=py*FOCUS_AREA_W+px;
                camera_output.perched[index]=focus_blend(color,focus_background[index]);
            }
        }
    }
    /* Compose first, then DMA the finished patch: never clear a visible bird. */
    for(unsigned y=0;y<FOCUS_AREA_H;y++)
        copy((Color *)(VRAM+(y+FOCUS_AREA_Y)*240+FOCUS_AREA_X),camera_output.perched+y*FOCUS_AREA_W,FOCUS_AREA_W);
    if(happy) {
        int y=46-(int)frame;Color rose=RGB(31,13,14);
        rect(195,y,3,2,rose);rect(200,y,3,2,rose);rect(194,y+2,10,3,rose);
        rect(196,y+5,6,2,rose);rect(198,y+7,2,2,rose);
    } else {
        Color c=level?GOLD:GREEN;
        for(int side=0;side<2;side++) {
            int x=side?207:119,dx=side?-7:7;
            line(x,38,x+dx,38,c);line(x,38,x,44,c);
            line(x,94,x+dx,94,c);line(x,88,x,94,c);
        }
    }
    focus_drawn_level=level;
}
