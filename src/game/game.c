#include "rules.h"
#include "font.h"
#include "backgrounds.h"
#define RGB(r,g,b) ((r)|((g)<<5)|((b)<<10))
typedef uint16_t Color;
static const Color INK=RGB(4,8,9), PAPER=RGB(29,28,23), WHITE=RGB(31,31,28);
static const Color GOLD=RGB(29,21,9), MUTED=RGB(14,17,15), GREEN=RGB(10,20,13);
volatile GameState game_state __attribute__((section(".game_state"),aligned(4)));
#ifdef GAME_PREVIEW
static Color preview_pixels[240*160];
#define VRAM preview_pixels
#else
#define VRAM ((volatile Color *)0x06000000)
#define REG16(a) (*(volatile uint16_t *)(a))
#define REG32(a) (*(volatile uint32_t *)(a))
#endif

/* Ordinary Mode 3 VRAM remains the cartridge's display on native GBA/mGBA.
   The host observes these volatile words to avoid sampling an unfinished draw.
   Compiler barriers also order the nonvolatile DMA destination writes. */
static __attribute__((unused)) void frame_begin(void) {
    game_state.render_busy=1;
    __asm__ volatile("" ::: "memory");
}
static __attribute__((unused)) void frame_end(void) {
    __asm__ volatile("" ::: "memory");
    game_state.render_busy=0;
    uint32_t next=game_state.render_seq+1;
    game_state.render_seq=next?next:1;
}

static void fill(Color *dest, unsigned count, Color value) {
#ifdef GAME_PREVIEW
    unsigned i; for(i=0;i<count;i++) dest[i]=value;
#else
    volatile Color source=value;
    REG32(0x040000d4)=(uint32_t)&source;
    REG32(0x040000d8)=(uint32_t)dest;
    REG32(0x040000dc)=0x81000000u|count; /* DMA3 immediate, fixed source, 16-bit. */
#endif
}
static void copy(Color *dest,const Color *src,unsigned count) {
#ifdef GAME_PREVIEW
    unsigned i; for(i=0;i<count;i++) dest[i]=src[i];
#else
    REG32(0x040000d4)=(uint32_t)src;
    REG32(0x040000d8)=(uint32_t)dest;
    REG32(0x040000dc)=0x80000000u|count;
#endif
}
static void rect(int x,int y,int w,int h,Color c) {
    int row;
    if(x<0) { w+=x; x=0; } if(y<0) { h+=y; y=0; }
    if(x+w>240) w=240-x;
    if(y+h>160) h=160-y;
    if(w<=0||h<=0) return;
    for(row=0;row<h;row++) fill((Color *)(VRAM+(y+row)*240+x),(unsigned)w,c);
}
static void pixel(int x,int y,Color c) {
    if((unsigned)x<240u && (unsigned)y<160u) VRAM[y*240+x]=c;
}
static void text(int x,int y,const char *s,Color c,int scale) {
    while(*s) {
        int row,col; unsigned char ch=(unsigned char)*s++;
        for(row=0;row<7;row++) {
            unsigned bits=0;
            if(ch>='A'&&ch<='Z') bits=font_letters[ch-'A'][row];
            else if(ch>='0'&&ch<='9') bits=font_digits[ch-'0'][row];
            else if(ch=='-') bits=row==3?14:0;
            else if(ch=='+') bits=row==3?14:((row>1&&row<5)?4:0);
            else if(ch=='/') bits=(row>=1&&row<=5)?(1u<<(row-1)):0;
            else if(ch=='.') bits=row==6?4:0;
            else if(ch=='\'') bits=row<2?4:0;
            else if(ch==':') bits=(row==2||row==5)?4:0;
            else if(ch=='!') bits=(row<4||row==6)?4:0;
            else if(ch=='<') bits=row<4?(1u<<row):(1u<<(6-row));
            else if(ch=='>') bits=row<4?(8u>>row):(8u>>(6-row));
            else if(ch=='@') bits=font_at[row];
            else if(ch==0x18) bits=font_arrow_up[row];
            else if(ch==0x19) bits=font_arrow_down[row];
            else if(ch==0x1A) bits=font_arrow_left[row];
            else if(ch==0x1B) bits=font_arrow_right[row];
            for(col=0;col<5;col++) if(bits&(16u>>col)) {
                if(scale==1) pixel(x+col,y+row,c); else rect(x+col*scale,y+row*scale,scale,scale,c);
            }
        }
        x+=6*scale;
    }
}
static void number(int x,int y,uint32_t n,Color c,int scale) {
    char digits[11]; unsigned i=10;digits[i]=0;
    do {digits[--i]=(char)('0'+n%10u);n/=10u;}while(n);
    text(x,y,digits+i,c,scale);
}
/* Captions are measured rather than hand-placed: every fixed x offset in the
   old title and about screens ran off the right edge on a long line. */
static unsigned text_width(const char *s,int scale) {
    unsigned n=0;
    while(*s++) n++;
    return n*(unsigned)(6*scale);
}
static void text_center(int y,const char *s,Color c,int scale) {
    int x=(240-(int)text_width(s,scale))/2;
    text(x>0?x:1,y,s,c,scale);
}
static void line(int x,int y,int x2,int y2,Color c) {
    int dx=x2>x?x2-x:x-x2, sx=x<x2?1:-1;
    int dy=y2>y?y-y2:y2-y, sy=y<y2?1:-1,err=dx+dy;
    for(;;) { int e; pixel(x,y,c); if(x==x2&&y==y2) break;
        e=err+err; if(e>=dy) {err+=dy;x+=sx;} if(e<=dx) {err+=dx;y+=sy;}
    }
}
#include "bird_art.h"
#include "lens_art.h"
#include "field_activity.h"
#include "focus_art.h"
#include "seawatch_art.h"
#include "flight_art.h"
static const char *const habitat_names[]={"WOODLAND","WETLAND","MEADOW"};
static const char *const sea_habitat_names[]={"OPEN SEA","ISLETS","NIGHT RUN"};
static const char *habitat_name(unsigned h) {
    return game_state.region==SEA_MAP?sea_habitat_names[h]:habitat_names[h];
}
static const char *const time_names[]={"DAWN","NOON","DUSK"};
static const char *const messages[]={
    "", "PHOTO SAVED", "ALREADY IN YOUR GUIDE", "LOW ENERGY - B TO REST",
    "RETURN AT THE BEST TIME", "NEW DAY - ALERT CLEARED", "SURVEY ENDED", "",
    "MISSED - TRY AGAIN", "BIRD FLED - LOST 1 ENERGY", "WATCH CANCELLED", "",
    "BIRD ESCAPED - LOST 1 ENERGY", "DAILY STAMP EARNED", "SHIELD SAVED YOUR ENERGY",
    "FLOCK SHOT! +3 POINTS"
};
static void field_backdrop(void) {
    unsigned h=game_state.habitat;
    lens_backdrop(h);
    if(h==0) {
        line(140,78,151,84,RGB(9,9,6));line(128,82,177,82,RGB(9,9,6));
    }
    focus_capture();
}
static void idle_pixel(int x,int y,Color color) {
    if((unsigned)x<FOCUS_AREA_W && (unsigned)y<FOCUS_AREA_H)
        camera_output.perched[y*FOCUS_AREA_W+x]=color;
}
void field_idle(void) {
    unsigned id=selected_species();
    unsigned beat=field_activity_beat(&game_state),action=field_activity(&game_state);
    static const int8_t flight_x[]={0,-4,-8,-11,-8,-4,0,0};
    static const int8_t flight_y[]={0,-3,-7,-9,-7,-3,0,0};
    Color art[38*27];
    /* The bird sits where the last search left it; away from its best hour
       a picky bird is only a distant speck. The telescope zooms from the
       distant speck (scale 2) to the close-up bird (scale 4). */
    int absent=birds[id].cost==3 && game_state.time!=birds[id].preferred;
    int scale=game_state.phase==PAN?(game_state.idle_ticks>=26?4:(game_state.idle_ticks>=13?3:2)):2;
    int offset=(int)(game_state.bird_x-game_state.camera_x);
    if (offset<-20) offset=-20;
    if (offset>20) offset=20;
    int lift=(int)game_state.bird_y;
    if (lift<-6) lift=-6;
    if (lift>6) lift=6;
    int sad=game_state.sad_ticks!=0;
    if(action==3 && beat<6 && !sad) bird_flight_pixels(art,id,beat&1);
    else bird_pixels(art,(int)id,action==2 && !sad);
    copy(camera_output.perched,focus_background,FOCUS_AREA_W*FOCUS_AREA_H);
    if (absent) {
        for(int y=0;y<27;y++) for(int x=0;x<38;x++) {
            Color c=art[y*38+x];
            if(c==0x8000u) continue;
            int px=14+x/2+offset/2, py=6+y/4+lift/2;
            idle_pixel(px,py,c);
        }
    } else for(int y=0;y<27;y++) for(int x=0;x<38;x++) {
        Color c=art[y*38+x];
        if(c==0x8000u) continue;
        if(game_state.trail_mode)c=RGB(9,14,14);
        int px=12+x*scale/2+offset*scale/2, py=4+y*scale/2+lift;
        if (sad) {
            if (y<9) py+=3; /* the head droops after a failed watch */
        } else if(action==0 && (beat==2 || beat==3 || beat==5)) {
            py+=(x-12)/3;px+=(y-10)/5;
        } else if(action==1) py-=(int)(beat&1u)*2;
        else if(action==2) py=4+(y*2)/3+lift+(int)((beat>>1)&1u); /* doze: squashed, every row drawn */
        else if(action==3) { px+=flight_x[beat];py+=flight_y[beat]; }
        idle_pixel(px,py,c);
        if (scale==4) { idle_pixel(px+1,py,c); idle_pixel(px,py+1,c); idle_pixel(px+1,py+1,c); }
    }
    if(absent) { /* distant birds have no close-up activity marks */ }
    else if(action==0 && beat>=1 && beat<=5) {
        idle_pixel(84,40,GOLD);idle_pixel(85,40,GOLD);idle_pixel(88,42,PAPER);
    } else if(action==1 && (beat&3u)!=3) {
        int x=82+(int)(beat&3u)*3,y=12-(int)(beat&3u)*2;
        for(int j=0;j<7;j++) idle_pixel(x,y+j,INK);
        for(int i=0;i<4;i++) { idle_pixel(x+i,y,INK);idle_pixel(x-3+i,y+6,INK); }
        idle_pixel(x-2,y+7,INK);
    } else if(action==2 && beat>1) {
        int x=82+(int)(beat>>2)*3,y=9-(int)(beat>>2)*2;
        for(int i=0;i<4;i++) {
            idle_pixel(x+i,y,INK);idle_pixel(x+3-i,y+i,INK);idle_pixel(x+i,y+3,INK);
        }
    }
    /* A passing flock sweeps the field for a quick bonus shot. */
    if (game_state.flock_ticks) {
        int ft=96-(int)game_state.flock_ticks;
        for (int i=0;i<5;i++) {
            int fx=((ft*6+i*44)%150)+2, fy=22+((i*13+ft/3)%36);
            idle_pixel(fx,fy,INK);idle_pixel(fx+1,fy+((ft+i)&1),INK);
            idle_pixel(fx+2,fy,INK);idle_pixel(fx+3,fy+1,RGB(8,11,12));
        }
    }
    for(unsigned y=0;y<FOCUS_AREA_H;y++)
        lens_row(FOCUS_AREA_X,(int)y+FOCUS_AREA_Y,
                 camera_output.perched+y*FOCUS_AREA_W,FOCUS_AREA_W);
}
static void caption_top(void) {
    unsigned id=selected_species();
    rect(0,98,240,10,PAPER);
    text(7,100,game_state.trail_mode?"UNKNOWN / SOUND TRAIL":species_is_guest(id)?"ROBIN - SPECIAL GUEST":birds[id].name,rules_atlas_has(&game_state,id)?INK:GOLD,1);
}
static void field_caption(void);
static void badge_banner(void) {
    if (!game_state.badge_banner_ticks) return;
    /* Occupy the name row, outside the circular scene and its animated pixels. */
    rect(0,98,240,10,GOLD);
    text(7,100,"BADGE",INK,1);
    text(48,100,campaign_badge_name(game_state.badge_banner_id),INK,1);
}
static void badge_banner_step(void) { caption_top();badge_banner(); }

static void field_caption(void) {
    unsigned slot=game_state.habitat*3+game_state.selection,id=selected_species();
    const Bird *b=&birds[id];
    rect(0,98,240,62,PAPER);
    caption_top();
    text(7,112,species_is_guest(id)?"VISITOR":habitat_name(game_state.habitat),INK,1);
    text(76,112,time_names[game_state.time],INK,1);
    text(109,112,"D",MUTED,1);number(117,112,game_state.day,INK,1);
    text(140,112,species_rarity_text(id),MUTED,1);
    number(166,112,rules_count(game_state.region_seen[game_state.region]),GREEN,1);
    text(172,112,"/9",MUTED,1);
    for(unsigned i=0;i<3;i++) {
        rect(196+(int)i*12,116,9,3,i==game_state.selection?GREEN:RGB(22,23,19));
        if(game_state.region_seen[game_state.region]&(1u<<(game_state.habitat*3+i)))
            rect(199+(int)i*12,112,3,2,GOLD);
    }
    if(game_state.seen&(1u<<slot)) text(7,129,"RECORDED",GREEN,1);
    else {text(7,129,"COST",MUTED,1);number(37,129,rules_cost(&game_state),INK,1);}
    text(68,129,"BEST",MUTED,1);text(99,129,time_names[b->preferred],INK,1);
    for(unsigned i=0;i<DAY_ENERGY;i++)
        rect(180+(int)i*5,130,3,5,i<game_state.energy?GREEN:RGB(24,24,20));
    const char *hint=messages[game_state.message];
    if(game_state.message==MSG_READY || game_state.message==MSG_DAY) {
        if(campaign_boss_target(&game_state) && !(game_state.boss_mask&(1u<<game_state.region)))
            hint=game_state.region==11?"BOSS - CLEAN GOLD IN FLIGHT":"BOSS - CLEAN GOLD PHOTO";
        else hint=0;
    }
    if(game_state.trail_mode && (!hint || game_state.message==MSG_READY))hint=field_activity_cue(&game_state);
    if(game_state.reminder==slot+1 && game_state.reminder_map==game_state.region && game_state.time==b->preferred && !(game_state.seen&(1u<<slot)))hint="GUIDE HERE - YOUR BOOKED BIRD";
    if(game_state.flock_ticks) hint="PASSING FLOCK - A SNAP +3 POINTS";
    if(hint) text(7,140,hint,INK,1);
    else {
        text(7,140,"TODAY",MUTED,1);
        text(48,140,birds[region_species(game_state.region,rules_subject(&game_state))].name,INK,1);
    }
    rect(0,148,240,12,INK);
    text(7,151,game_state.flock_ticks?"A SNAP FLOCK   B REST   SEL GUIDE":GLYPH_UD " PICK  A WATCH  B REST  SEL GUIDE",PAPER,1);
    badge_banner();
}
static unsigned pan_direction;
static void pan_caption(void) {
    pan_direction=field_search_direction(&game_state);
    int visible=field_search_visible(&game_state);
    int burst=birds[selected_species()].cost>1;
    rect(0,98,240,62,PAPER);
    if(game_state.trail_mode) {
        text(7,102,visible?birds[selected_species()].name:field_activity_cue(&game_state),INK,1);
        unsigned t=game_state.encounter_ticks;
        text(7,116,t>=48?(game_state.region==11?"TAKEOFF READY":"READY"):"WAIT",GREEN,1);
        rect(99,117,48,4,MUTED);rect(99,117,t>48?48:(int)t,4,GREEN);
        static const char *const sky[]={"CLEAR","WIND","RAIN","MIST"};
        text(172,116,sky[game_state.weather],MUTED,1);
    } else {
        text(7,102,"FIND THE BIRD",GOLD,1);
        text(7,116,GLYPH_ALL " MOVE - FIND THE BIRD",INK,1);
    }
    text(7,129,game_state.message==MSG_TIRED?"BURST NEEDS 1 MORE ENERGY":field_search_hint(&game_state),visible?GREEN:MUTED,1);
    rect(0,148,240,12,INK);
    text(7,151,burst?GLYPH_ALL " FIND  A WATCH  ENTER BURST":GLYPH_ALL " FIND   A WATCH   B BACK",PAPER,1);
}
static void gameplay(void) { field_backdrop();field_idle();field_caption(); }
static void pan_bird(void) {
    unsigned id=selected_species();
    unsigned pose=field_activity(&game_state),beat=field_activity_beat(&game_state);
    int bx=watch_bird_x(),by=watch_bird_y();
    Color art[38*27];
    activity_pixels(art,id,pose,beat);
    WatchBox bounds={bx-44,by-26,bx+32,by+28};
    watch_begin(bounds);
    for(int v=0;v<27;v++) for(int u=0;u<38;u++){
        Color c=art[v*38+u];
        if(c==0x8000u)continue;
        int x=bx+2*(u-22),y=by+2*(v-13);
        watch_ink(x,y,c);watch_ink(x+1,y,c);
        watch_ink(x,y+1,c);watch_ink(x+1,y+1,c);
    }
    if(game_state.trail_mode && game_state.region==2 && game_state.encounter_ticks<48) {
        /* Reeds bend out of the glass during the first 48 search ticks. */
        int lean=(int)(game_state.encounter_ticks/2);
        for(int j=-2;j<=2;j++)for(int k=0;k<37;k++) {
            int x=bx+9*j+(j<0?-lean:lean)+k/9;
            if(x>bx+30 || x<bx-43)continue;
            watch_ink(x,by+22-k,RGB(11,17,9));
            if(k>=29)watch_ink(x+1,by+22-k,RGB(28,23,11));
        }
    }
    watch_submit();
}
static void pan_screen(void) {
    watch_reset();
    pan_bird();
    pan_caption();
}
static int gold_visible(void) {
    unsigned id=game_state.habitat*3+game_state.selection;
    return (game_state.trail_mode || (game_state.region/3==1 && !game_state.assist) || id==rules_subject(&game_state) || campaign_boss_target(&game_state)) && !game_state.focus_misses &&
           (birds[region_species(game_state.region,id)].cost==1 || game_state.focus_stage>0);
}
static void focus_meter(void) {
    unsigned lo=rules_focus_start(&game_state),width=rules_focus_width(&game_state);
    rect(16,124,208,14,PAPER);rect(16,125,208,12,INK);
    rect(28+(int)lo*3,126,(int)width*3,10,GREEN);
    if(gold_visible()) rect(28+(int)rules_gold_start(&game_state)*3,126,6,10,GOLD);
    rect(28+(int)game_state.focus_pos*3,124,2,14,WHITE);
}
static void focus_cursor(unsigned previous_pos) {
    unsigned lo=rules_focus_start(&game_state),width=rules_focus_width(&game_state);
    int x=28+(int)previous_pos*3;
    /* Restore only the old two-pixel marker, keeping the target bar visible. */
    rect(x,124,2,14,PAPER);rect(x,125,2,12,INK);
    if(previous_pos>=lo && previous_pos<lo+width) {
        unsigned gold=rules_gold_start(&game_state);
        int over_gold=gold_visible() && previous_pos>=gold && previous_pos<gold+2;
        rect(x,126,2,10,over_gold?GOLD:GREEN);
    }
    rect(28+(int)game_state.focus_pos*3,124,2,14,WHITE);
    if(!game_state.airborne && focus_drawn_level!=rules_focus_blur(&game_state)) focus_bird();
    if(game_state.focus_stage) {
        rect(203,139,18,7,PAPER);
        number(203,139,game_state.follow_left,INK,1);
    }
}
static void score_stars(int x,int y,unsigned score,Color on,Color off);
static void happy(void) {
    watch_reset();focus_bird();
    rect(0,98,240,62,PAPER);
    text(8,101,birds[selected_species()].name,INK,1);
    unsigned points=game_state.last_print.points;
    score_stars(8,113,points,RGB(22,12,2),RGB(21,21,17));
    number(63,113,print_total(points),INK,1);text(82,113,"/100",INK,1);
    text(117,113,game_state.improved&8?"NEW BEHAVIOR":game_state.improved&2?"NEW BEST":"LATEST PRINT",INK,1);
    text(8,125,game_state.message==MSG_STAMP?"DAILY STAMP EARNED":"PHOTO SAVED",GREEN,1);
    if(game_state.energy_earned) {
        text(136,125,game_state.energy_earned==2?"+2 ENERGY":"+1 ENERGY",GREEN,1);
    } else if(game_state.message==MSG_STAMP) {
        if(game_state.region==9)text(136,125,"BIRCH GUARD",GREEN,1);
        if(game_state.region==10)text(136,125,"MIRROR +4",GREEN,1);
    }
    if(game_state.photo_flags&4)text(8,135,"OFF TIME / REBOOK WITH GUIDE",GREEN,1);
    else if(game_state.photo_flags)text(8,135,game_state.photo_flags==3?"SCENE +5  PLAN +4":game_state.photo_flags==1?"LOCAL SCENE +5":"PLAN +4",GREEN,1);
    else if(game_state.record_count==1)text(8,135,"TAB THEN " GLYPH_UP " AND ENTER FOR SCORE",INK,1);
    if(game_state.earned_badges) {
        unsigned badge=0;
        while(!(game_state.earned_badges&(1u<<badge))) badge++;
        text(8,144,"BADGE",MUTED,1);text(48,144,campaign_badge_name(badge),INK,1);
    } else text(8,144,"A CONTINUE",MUTED,1);
}
static void focus_panel(void) {
    unsigned id=selected_species();
    int following=game_state.focus_stage!=0,tracking=birds[id].cost>1 && !following;
    rect(0,98,240,62,PAPER);
    text(8,103,species_is_guest(id)?"ROBIN - SPECIAL GUEST":birds[id].name,rules_atlas_has(&game_state,id)?INK:GOLD,1);
    text(177,114,game_state.focus_stage==2?"BURST":tracking?"1/2 TRACK":(following?"2/2 SHOOT":"1/1 SHOOT"),GREEN,1);
    const char *target="A IN GREEN";
    if(gold_visible()) {
        int restore=game_state.region/3==1 && !game_state.assist;
        if(campaign_boss_target(&game_state))target=restore?"GOLD BOSS +1 ENERGY":"GOLD FOR BOSS";
        else if(game_state.habitat*3+game_state.selection==rules_subject(&game_state))
            target=restore?"GOLD STAMP +1 ENERGY":"GOLD FOR A STAMP";
        else target=restore?"GOLD +1 ENERGY":"A IN GREEN";
    }
    text(8,114,game_state.message==MSG_MISS?"TRY GREEN AGAIN":target,INK,1);
    focus_meter();
    text(8,139,"TRIES",MUTED,1);number(44,139,3-game_state.focus_misses,INK,1);
    if(following) {text(159,139,"STEPS",MUTED,1);number(203,139,game_state.follow_left,INK,1);}
    rect(0,148,240,12,INK);
    text(8,151,tracking?"A TRACK":"A SHOOT",PAPER,1);
    int penalty=(following || game_state.focus_misses) && !game_state.assist && !game_state.flight_guard;
    text(100,151,penalty?"B CANCEL -1 ENERGY":"B CANCEL",PAPER,1);
}
static void framing_panel(void) {
    rect(0,98,240,62,PAPER);
    text(8,104,species_is_guest(selected_species())?"ROBIN - SPECIAL GUEST":birds[selected_species()].name,rules_atlas_has(&game_state,selected_species())?INK:GOLD,1);
    text(176,137,"IN FLIGHT",GREEN,1);
    text(8,122,game_state.message==MSG_MISS?"MISSED - CENTER THE BIRD":"CENTER THE BIRD IN THE FRAME",INK,1);
    text(8,137,"TRIES",MUTED,1);number(44,137,3-game_state.focus_misses,INK,1);
    rect(0,148,240,12,INK);text(8,151,GLYPH_ALL " AIM   A LOCK   B CANCEL",PAPER,1);
}
static void framing(void) {watch_reset();framing_panel();flight_frame();}
static void focusing(void) {
    focus_panel();
    watch_reset();
    if(game_state.airborne) flight_frame();
    else focus_bird();
}
static void title_patch(int x0, int y0, int w, int h) {
    /* Repaint a rectangle of the plain dawn sky the cover bird flies over. */
    for (int y=y0;y<y0+h;y++) {
        if (y<0 || y>=70) continue;
        unsigned t=(unsigned)y*7/70;
        Color c=(Color)RGB(8+t,12+t,16+t*2);
        rect(x0<0?0:x0,y,w,1,c);
    }
    /* The stars sit in the bird's lane; put back any the patch covers. */
    for (int i=0;i<8;i++) {
        int sx=6+(i*7)%52, sy=6+(i*7)%16;
        if (sx>=x0 && sx<x0+w && sy>=y0 && sy<y0+h) {
            pixel(sx,sy,PAPER);pixel(sx+1,sy+1,RGB(20,24,24));
        }
    }
}
static unsigned title_bird_x, title_bird_y;
static void title_bird_at(int bx, int by, unsigned t) {
    Color art[38*27];
    bird_flight_pixels(art,(int)(30+((t/10)%9)),(t/6)&1);
    for (int v=0;v<27;v++) for (int u=0;u<38;u++) {
        Color c=art[v*38+u];
        if (c==0x8000u) continue;
        int px=bx+(u-22)*2, py=by+(v-13)*2;
        pixel(px,py,c);pixel(px+1,py,c);pixel(px,py+1,c);pixel(px+1,py+1,c);
    }
}
static void title_frame(void) {
    /* The cover bird moves incrementally: repaint its old sky patch, then
       draw it one step further. The title lettering is drawn last so the
       bird always passes BEHIND it. */
    unsigned t=game_state.idle_ticks;
    title_patch((int)title_bird_x-44,(int)title_bird_y-30,88,60);
    int pos=(int)(t&255u); if(pos>239) pos=479-pos;
    int bx=pos-40;
    int k=(int)((t>>4)&3u);
    int by=24+(k==3?0:k)*6;
    title_bird_at(bx,by,t);
    title_bird_x=(unsigned)bx;title_bird_y=(unsigned)by;
    text(70,4,"FEATHER FIELD",PAPER,2);
    text(118,60,"BIRDING NOTES",GOLD,1);
}
static void title(void) {
    static const char *const rows[]={"NEW WALK","LOAD GAME","ABOUT","TEST MODE"};
    unsigned t=game_state.idle_ticks;
    /* Dawn cover: a graded sky, a dark shore with reeds and a few stars. */
    for (int y=0;y<70;y++) {
        unsigned k=(unsigned)y*7/70;
        rect(0,y,240,1,RGB(8+k,12+k,16+k*2));
    }
    rect(0,70,240,1,RGB(23,26,23));
    rect(0,71,240,33,RGB(7,9,10));
    for (int i=0;i<8;i++) {
        int sx=6+(i*7)%52, sy=6+(i*7)%16;
        pixel(sx,sy,PAPER);pixel(sx+1,sy+1,RGB(20,24,24));
    }
    for (int i=0;i<6;i++) {
        int rx=8+i*42, ry=80+(i*5)%14;
        rect(rx,ry,2,7+(i%3)*3,RGB(10,12,9));
        line(rx,ry+3,rx+3,ry-3,RGB(10,12,9));
    }
    text(70,4,"FEATHER FIELD",PAPER,2);
    text(118,60,"BIRDING NOTES",GOLD,1);
    int pos=(int)(t&255u); if(pos>239) pos=479-pos;
    int bx=pos-40;
    int k=(int)((t>>4)&3u);
    int by=24+(k==3?0:k)*6;
    title_bird_at(bx,by,t);
    title_bird_x=(unsigned)bx;title_bird_y=(unsigned)by;
    /* Four rows share a 50px panel: one gold bar marks the cursor, the three
       quiet rows are plain labels, and every label shares the same centre. */
    rect(0,99,240,50,INK);
    for (unsigned i=0;i<4;i++) {
        int y=100+(int)i*12;
        int active=i==game_state.menu_row;
        if (active) rect(60,y,120,11,GOLD);
        int w=(int)text_width(rows[i],1);
        text(120-w/2,y+2,rows[i],active?INK:PAPER,1);
        if (active) text(120+w/2+6,y+2,">",INK,1);
    }
    rect(0,149,240,11,INK);
    text_center(151,GLYPH_UD " PICK   A GO",MUTED,1);
}
/* Every caption is measured and centred, and the long credits wrap onto two
   lines, so nothing runs off the 240px field. */
static void about_screen(void) {
    rect(0,0,240,160,RGB(9,10,9));
    text_center(18,"FEATHER FIELD",PAPER,2);
    text_center(36,"A BIRDING WALK",GOLD,1);
    rect(60,50,120,1,MUTED);
    text_center(58,GLYPH_ALL " MOVE   A TALK   X ROUTES",PAPER,1);
    text_center(70,"TAB ATLAS   ENTER BADGES   ESC PAUSE",PAPER,1);
    text_center(84,"THIRTY-NINE BIRDS. SEVEN SONGS.",PAPER,1);
    text_center(95,"AN ORIGINAL GBA GAME",MUTED,1);
    text_center(105,"ON A SELF-BUILT ARM KERNEL",MUTED,1);
    if (game_state.about_gift) {
        text_center(118,"A GIFT KEPT IN THE KEEPSAKE CASE",MUTED,1);
        text_center(128,"FIRE-TAILED MYZORNIS",RGB(14,22,9),1);
        text_center(138,"CROWPAW@2026",GOLD,1);
    } else
        text_center(130,"CROWPAW@2026",GOLD,1);
    rect(0,148,240,12,INK);
    text_center(151,"Z / B BACK",PAPER,1);
}
#include "overworld_art.h"
#include "guide_art.h"
#include "gift_art.h"
#include "expedition_art.h"
#include "finale_art.h"
static void restart_card(void) {
    int sea=game_state.region==SEA_MAP;
    rect(0,0,240,160,INK);rect(12,19,216,119,PAPER);
    rect(12,19,216,3,GOLD);
    text(25,32,sea?"RESTART VOYAGE?":"RESTART TRIP?",INK,2);
    text(25,59,sea?"THIS VOYAGE WILL RESET.":"ALL THREE DAYS WILL RESET.",INK,1);
    text(25,72,"YOUR ATLAS AND GIFTS STAY.",INK,1);
    text(25,87,"POINTS",MUTED,1);number(68,87,game_state.score,INK,1);
    text(125,87,"PHOTOS",MUTED,1);number(169,87,game_state.observations,INK,1);
    if(!sea)text(25,97,"RESTART ADVANCES ONE SEASON",INK,1);
    rect(23,106,194,19,INK);
    text(31,112,"B KEEP PLAYING",GOLD,1);text(150,112,"A RESTART",WHITE,1);
}
static void results(void) {
    unsigned map=game_state.region, n=rules_count(game_state.seen);
    unsigned site=rules_count(game_state.region_seen[map]);
    int sea=map==SEA_MAP;
    rect(0,0,240,160,INK);
    text(16,10,sea?"SEAWATCH REPORT":"FIELD REPORT",GOLD,2);
    text(16,34,sea?"WESTERN PACIFIC":trail_guides[map].province,PAPER,1);
    text(16,53,sea?"BEST WATCH":"DAILY STAMPS",MUTED,1);
    number(98,53,sea?game_state.sea_best:rules_count(game_state.stamps),WHITE,1);
    if(!sea)text(106,53,"/3",MUTED,1);
    number(160,32,game_state.score,GOLD,2);text(160,53,"POINTS",PAPER,1);
    if(sea) {
        text(16,64,"BIRDS",PAPER,1);number(51,64,game_state.score-game_state.event_points,GOLD,1);
        text(83,64,"EVENT",PAPER,1);number(119,64,game_state.event_points,GOLD,1);
        text(148,64,"TRACK",PAPER,1);number(186,64,game_state.deck_stamps,GOLD,1);
    } else rect(16,68,208,1,MUTED);
    text(16,78,"TRIP",PAPER,1); number(60,78,n,GOLD,1); text(68,78,"/9",PAPER,1);
    text(128,78,"SITE",PAPER,1); number(172,78,site,GOLD,1); text(180,78,"/9",PAPER,1);
    for(unsigned i=0;i<9;i++) {
        rect(16+(int)i*10,91,8,5,game_state.seen&(1u<<i)?GOLD:MUTED);
        rect(128+(int)i*10,91,8,5,game_state.region_seen[map]&(1u<<i)?GREEN:MUTED);
    }
    if(sea) {
        text(16,108,"WATCHES WITH A MARK",PAPER,1);number(150,108,game_state.productive_legs,GOLD,1);
        text(157,108,"/3",PAPER,1);
        text(16,122,game_state.productive_legs==3?"SEA LEGS - ALL THREE LOGGED":
              game_state.productive_legs==2?"BELL EARNED - AIM FOR THREE":"LOG TWO WATCHES FOR THE BELL",GOLD,1);
    } else {
        text(16,108,site==9?"SITE COMPLETE - NINE SPECIES":"SITE TOTAL CARRIES OVER",GOLD,1);
        if(site!=9) {
            unsigned slot=0;while(slot<9 && (game_state.region_seen[map]&(1u<<slot)))slot++;
            if(slot<9) {
                const Bird *next=&birds[region_species(map,slot)];
                text(16,122,time_names[next->preferred],PAPER,1);text(58,122,next->name,PAPER,1);
            }
        } else text(16,122,"ALL LOCAL BIRDS IN YOUR ATLAS",PAPER,1);
    }
    rect(0,144,240,16,PAPER);text(16,149,"B MAP",INK,1);text(143,149,"ENTER REPLAY",INK,1);
}
static void redraw(void) {
    if(game_state.phase==RESTART_CONFIRM)restart_card();
    else if(game_state.phase==TITLE) title();
    else if(game_state.phase==PLAY) gameplay();
    else if(game_state.phase==FRAMING) framing();
    else if(game_state.phase==FOCUS) focusing();
    else if(game_state.phase==HAPPY) happy();
    else if(game_state.phase==FIELD_BOOK) book_screen();
    else if(game_state.phase==TEAM_PICK) team_screen();
    else if(game_state.phase==JOURNAL) atlas();
    else if(game_state.phase==ACHIEVEMENTS) campaign_badges();
    else if(game_state.phase==ROUTES) route_picker();
    else if(game_state.phase==WARDROBE) wardrobe_screen();
    else if(game_state.phase==TUTORIAL) tutorial_screen();
    else if(game_state.phase==PAUSE) pause_screen();
    else if(game_state.phase==SEA_PORT) sea_port_screen();
    else if(game_state.phase==SEAWATCH) seawatch_screen();
    else if(game_state.phase==PAN) pan_screen();
    else if(game_state.phase==ABOUT) about_screen();
    else if(game_state.phase==GIFTS) gifts_screen();
    else if(game_state.phase==REWARD_ANIM) reward_anim_screen();
    else if(game_state.phase==FINALE) finale_screen();
    else if(game_state.phase==WHARF_CONFIRM) wharf_confirm_screen();
    else if(game_state.phase==NPC_DIALOG) guide_screen();
    else if(game_state.phase==OVERWORLD) overworld();
    else results();
    game_state.redraws++;
}
static __attribute__((unused)) void draw_input_change(unsigned old_phase) {
    if(old_phase==FRAMING && game_state.phase==FRAMING) {
        flight_frame();
        if(game_state.message==MSG_MISS) framing_panel();
    } else if(old_phase==FOCUS && game_state.phase==FOCUS) {
        focus_panel();
        if(game_state.airborne) flight_frame();
        if(!game_state.airborne && focus_drawn_level!=rules_focus_blur(&game_state)) focus_bird();
        game_state.redraws++;
    } else if(old_phase==GIFTS && game_state.phase==GIFTS) {
        gift_details();
    } else if(old_phase==WARDROBE && game_state.phase==WARDROBE) {
        wardrobe_update();
    } else if(old_phase==PAN && game_state.phase==PAN) {
        pan_bird();pan_caption();
    } else if(old_phase==NPC_DIALOG && game_state.phase==NPC_DIALOG) {
        guide_page_update();
    } else if(old_phase==ROUTES && game_state.phase==ROUTES) {
        route_update();
    } else redraw();
}
void game_main(void) {
#ifndef GAME_PREVIEW
    uint32_t previous=0,scanline,input_clock=0,host_last=0,clock_phase=TITLE,drawn_audio=0;
    REG16(0x04000000)=0x0403; /* Mode 3, BG2 on. */
    rules_init(&game_state); frame_begin(); redraw(); frame_end();
    scanline=REG16(0x04000006);
    for(;;) {
        uint32_t keys=(~REG16(0x04000130))&0x1ffu;
        uint32_t pressed=keys&~previous;
        unsigned old_phase=game_state.phase,old_count=game_state.record_count,old_mode=game_state.photo_mode;
        ++input_clock;
        if(pressed && rules_input(&game_state,pressed)) {
            frame_begin();
            if((old_phase==TITLE && game_state.phase==WARDROBE) || (game_state.phase==PLAY && (pressed&KEY_START)))
                game_state.random_state=input_clock*2654435761u+scanline;
            if(old_phase==SEAWATCH && game_state.record_count!=old_count)sea_expose=1;
            if(old_phase==FIELD_BOOK && (pressed&KEY_A) && !game_state.book_page && game_state.favorite>=31 &&
               game_state.favorite==game_state.album_cursor+1 && game_state.favorite<=39 && game_state.pinned_print.points) {
                unsigned src=old_mode==PRINT_LAST?SEA_LAST:old_mode==PRINT_FIRST?SEA_FIRST:game_state.favorite-31;
                copy(sea_prints[SEA_PIN],sea_prints[src],SEA_PIXELS);
            }
            draw_input_change(old_phase);
            frame_end();
        }
        if(game_state.phase==PAUSE && drawn_audio!=game_state.audio_off) {
            frame_begin();redraw();frame_end();
        }
        drawn_audio=game_state.audio_off;
        previous=keys;
        uint32_t current=REG16(0x04000006),old_pos=game_state.focus_pos;
        unsigned tick_phase=game_state.phase,old_banner=game_state.badge_banner_ticks,old_flock=game_state.flock_ticks;
        unsigned old_map_inputs=game_state.input_count;
        unsigned steps=current<scanline,changed=0;
        uint32_t host=game_state.host_clock;
        if(tick_phase==SEAWATCH && host) {
            steps=clock_phase==SEAWATCH?host-host_last:0;
            if(steps>60)steps=60; /* bound recovery after a suspended VM */
        }
        host_last=host;clock_phase=tick_phase;
        while(steps--) {
            changed|=rules_tick(&game_state,keys);
            if(game_state.phase!=tick_phase)break;
        }
        if(changed) {
            frame_begin();
            if(tick_phase!=game_state.phase) redraw();
            else if(tick_phase==PLAY && game_state.phase==PLAY) {
                field_idle();
                if (old_flock && !game_state.flock_ticks) field_caption();
                else if (old_banner && !game_state.badge_banner_ticks) badge_banner_step();
            }
            else if(game_state.phase==OVERWORLD) {
                if (tick_phase==OVERWORLD && game_state.input_count==old_map_inputs) overworld_motion();
                else redraw(); /* a phase change needs the full map render */
            }
            else if(game_state.phase==FRAMING) flight_frame();
            else if(game_state.phase==FOCUS) {
                focus_cursor(old_pos);
                if(game_state.airborne) flight_frame();
            }
            else if(game_state.phase==HAPPY) focus_bird();
            else if(game_state.phase==SEAWATCH) seawatch_frame();
            else if(game_state.phase==PAN) {
                pan_bird();
                if(game_state.trail_mode || pan_direction!=field_search_direction(&game_state)) pan_caption();
            }
            else if(game_state.phase==REWARD_ANIM) reward_anim_frame();
            else if(game_state.phase==FINALE) finale_frame();
            else if(game_state.phase==TITLE) title_frame();
            else if(game_state.phase==ROUTES) route_update();
            else if(game_state.phase==NPC_DIALOG) guide_page_update();
            else redraw();
            frame_end();
        }
        scanline=current;
        /* Both flight and the focus meter advance on guest VCOUNT wraps. */
    }
#endif
}
