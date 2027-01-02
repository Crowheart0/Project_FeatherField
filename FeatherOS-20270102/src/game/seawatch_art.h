/* Seawatch view: one round window of open sea through two scopes. The window
   slides along the horizon with the arrows; the painted sea stays put in world
   space, so panning reveals another stretch of it. Above the plate's horizon the
   sky is the painted art, below it the water is continued procedurally, so the
   glass never ends in black. */
#include "sea_geometry.h"
enum { SEA_ART_ROWS=80, SEA_HORIZON_ROW=79, SEA_ART_OFF=20, SEA_CACHE_W=2*SEA_BINOC_R+1 };
static int sea_view_x(void) { return SEA_CENTER_X+(int)game_state.sea_pan; }
static int sea_view_r(void) { return (int)(game_state.scope?SEA_MONOC_R:SEA_BINOC_R); }
static const Color *sea_plate(void) {
    unsigned back=3u+(game_state.sea_day?game_state.sea_day-1:0);
    return backgrounds[back];
}
/* Extend the painted water below the plate: one flat sea tone taken from the
   plate's horizon row keeps the seam invisible, then the band darkens and grows
   the same short ripples the plate uses. */
static unsigned sea_base_day;
static Color sea_base_color;
static Color sea_water_base(void) {
    if (sea_base_day!=game_state.sea_day) {
        const Color *plate=sea_plate();
        int r=0,g=0,b=0,n=0;
        for (int px=20;px<220;px+=20) {
            Color c=plate[SEA_HORIZON_ROW*240+px];
            r+=(int)(c&31u); g+=(int)((c>>5)&31u); b+=(int)((c>>10)&31u); n++;
        }
        sea_base_color=RGB(r/n,g/n,b/n);
        sea_base_day=game_state.sea_day;
    }
    return sea_base_color;
}
static Color sea_water(int x,int y) {
    int depth=y-SEA_ART_ROWS+1,fade=depth>>5;
    Color base=sea_water_base();
    int r=(int)(base&31u),g=(int)((base>>5)&31u),b=(int)((base>>10)&31u);
    r=r>fade?r-fade:0; g=g>fade?g-fade:0; b=b>fade?b-fade:0;
    /* Horizontal chop, not a dither field: short bright runs every four rows. */
    if ((y&3)==0 && ((x*7+y*3)%13)<5) { r+=3; g+=3; b+=2; }
    if (((x*7+y*5)&159)<2) { r+=6; g+=6; b+=5; }
    return RGB(r>31?31:r,g>31?31:g,b>31?31:b);
}
/* Halve a signed distance without a library divide: the scope zooms by two,
   and the game links without libgcc. */
static int sea_half(int d) { return d<0 ? -((-d)>>1) : (d>>1); }
static int sea_event_at(int sx,int sy,Color *out);

/* Screen pixel of the water world under the glass. The plate sits low in the
   glass so the horizon falls about two thirds of the way up. */
static Color sea_world(int sx,int sy) {
    int cx=sea_view_x(),cy=SEA_CENTER_Y,r=sea_view_r();
    if (!sea_in_circle(sx-cx,sy-cy,r)) return INK;
    int wx=sx,wy=sy;
    if (game_state.scope) {
        wx=cx+sea_half(sx-cx);
        wy=cy+sea_half(sy-cy);
    }
    wy-=SEA_ART_OFF;
    if (wy<0) wy=0;
    if (wy<SEA_ART_ROWS) {
        if (wx<0) wx=0;
        if (wx>239) wx=239;
        return sea_plate()[wy*240+wx];
    }
    return sea_water(wx,wy);
}
static void seawatch_hud(void) {
    Color rule=RGB(8,12,14);
    rect(0,0,240,18,INK);
    text(6,2,"SEAWATCH",WHITE,1);
    text(74,2,"LOGGED",SOFT_WHITE,1);
    number(117,2,game_state.productive_legs+!!game_state.sea_count,GOLD,1);
    text(123,2,"/3",PAPER,1);
    text(168,2,"DAY",SOFT_WHITE,1);
    number(192,2,game_state.sea_day,GOLD,1);text(198,2,"/3",GOLD,1);
    text(6,10,"COUNT",SOFT_WHITE,1);number(42,10,game_state.sea_count,WHITE,1);
    text(72,10,"BEST",SOFT_WHITE,1);number(108,10,game_state.sea_best,WHITE,1);
    text(132,10,"LEFT",SOFT_WHITE,1);
    unsigned remaining=game_state.sea_clock>=SEA_SESSION_TICKS?0:SEA_SESSION_TICKS-game_state.sea_clock;
    unsigned left=(remaining+59u)/60u;
    number(168,10,left,WHITE,1);text(186,10,"S",SOFT_WHITE,1);
    rect(0,18,240,4,rule);
    unsigned bar=remaining*240u/SEA_SESSION_TICKS;
    rect(0,18,(int)bar,4,RGB(24,28,26));
    rect(0,143,240,4,rule);
    rect(0,147,240,13,INK);
    if(game_state.sea_route) {
        int height=0;
        if(game_state.deck_last)text(7,24,"TRACK +6",GOLD,1);
        else if(game_state.deck_hint && game_state.deck_hint<=SEA_FLOCK) {
            unsigned i=game_state.deck_hint-1;
            int dx=(game_state.flock[i].x>>4)-sea_view_x();
            int dy=(int)game_state.flock[i].y-SEA_CENTER_Y;
            int limit=sea_track_radius(&game_state);
            if(dy>limit || dy< -limit)height=dy;
            static const char *const clue[]={"MASK","BROWN WING","RED FOOT","FORK","RED TAIL","WHITE TAIL","DARK M","LONG WING","PALE BAND"};
            text(7,24,dx<0?"LEFT":dx>0?"RIGHT":"HERE",PAPER,1);
            if((game_state.squad&1u) || game_state.deck_target)
                text(43,24,clue[game_state.flock[i].species-30],GOLD,1);
        } else text(7,24,"SCAN",SOFT_WHITE,1);
        if(deck_ready(&game_state))text(122,24,"A TRACK SHOT",GOLD,1);
        else if(height)text(122,24,height<0?"HIGH / MARK ONLY":"LOW / MARK ONLY",PAPER,1);
        else {
            text(122,24,"PAN",PAPER,1);
            rect(152,25,72,4,rule);int progress=game_state.deck_hold*((game_state.squad&8u)?4:3);
            rect(152,25,progress>72?72:progress,4,GREEN);
            rect(152,30,game_state.deck_follow*12,1,GOLD);
        }
    }
    text(6,151,"A MARK",PAPER,1);
    text(52,151,game_state.scope?"MONOCULAR":"BINOCULAR",GOLD,1);
    text(110,151,GLYPH_LR " PAN",PAPER,1);
    text(204,151,"X END",PAPER,1);
}
static void sea_bird_block(int px, int py, int scale, int r, Color c) {
    for (int dy=0;dy<scale;dy++)
        for (int dx=0;dx<scale;dx++) {
            int sx=px+dx, sy=py+dy;
            if (sx<0||sx>=240||sy<0||sy>=160) continue;
            if (!sea_in_circle(sx-sea_view_x(),sy-SEA_CENTER_Y,r)) continue;
            VRAM[sy*240+sx]=c;
        }
}
static void sea_bird_draw(unsigned species, unsigned size, int px, int py, int tallied) {
    const BirdStyle *s=&bird_styles[species];
    int scale=sea_sprite_scale(&game_state,size),r=sea_view_r();
    px=sea_project_x(&game_state,px)-(15*scale)/2;
    py=sea_project_y(&game_state,py)-4*scale;
    if(tallied && game_state.sea_mark_ticks && game_state.sea_mark_id==species) {
        for(int i=0;i<5;i++)sea_bird_block(px+8+i,py-4+(i<2?i:4-i),1,GOLD,r);
    }
    for (int row=0;row<8;row++)
        for (int col=0;col<15;col++) {
            char ch=sea_feather(species,(game_state.sea_clock/6)&1u,col,row);
            if (ch==' ') continue;
            Color c = ch=='1' ? s->edge : ch=='2' ? s->coat : s->wing_light;
            sea_bird_block(px+col*scale,py+row*scale,scale,r,c);
        }
}

/* A dinghy drifting down the channel or dolphins breaking the surface: both
   live in the water itself, at plate coordinates, so they belong to the sea
   instead of riding along with the scope. */
static int sea_event_at(int sx,int sy,Color *out) {
    if (!game_state.sea_event || game_state.sea_clock>=game_state.sea_event_clock) return 0;
    int age=(int)game_state.sea_clock
           -(int)(game_state.sea_event_clock-SEA_EVENT_TICKS);
    if (age<0) return 0;
    if (game_state.sea_event==3u) {                 /* a dinghy, cut loose */
        static const char hull[5][11]={
            ".....#....",
            "....##..##",
            "..2222222.",
            "..1222221.",
            "...11111.."};
        int ex=150-age/2,ey=104;
        for (int j=0;j<5;j++) for (int i=0;i<10;i++) {
            char ch=hull[j][i];
            if (ch=='.'||ch==' ') continue;
            if (sx==ex+i && sy==ey+j) {
                *out = ch=='#' ? RGB(28,21,11) : ch=='2' ? RGB(16,11,7) : RGB(8,7,5);
                return 1;
            }
        }
        if (sx>=ex+2 && sx<=ex+9 && sy==ey+3) { *out=RGB(21,25,26); }
    } else {                                        /* dolphins off the bow */
        static const char back[5][10]={
            "..###....",
            "..####...",
            ".######..",
            "#########",
            ".##...##."};
        for (int i=0;i<3;i++) {
            int ex=52+age/2+i*26,ey=96+((i&1)?6:0);
            int dx=(sx-ex)/2,dy=(sy-ey)/2;
            if (dy<0||dy>4||dx<0||dx>8) continue;
            if (back[dy][dx]!='#') continue;
            *out = dy==0 ? RGB(31,31,30) : dy==1 ? RGB(26,29,30)
                 : dy==2 ? RGB(18,22,25) : RGB(11,14,17);
            return 1;
        }
    }
    return 0;
}
static int sea_event_live(void) {
    return game_state.sea_event && game_state.sea_clock<game_state.sea_event_clock;
}
static void __attribute__((unused)) sea_event_art(void) {
    if (!sea_event_live()) return;
    int r=sea_view_r(),cx=sea_view_x(),cy=SEA_CENTER_Y;
    /* Little masks, drawn two pixels a block so they read at 240x160. */
    static const char (*dinghy)[15]=0;
    if (game_state.sea_event==3u) {          /* a dinghy, cut loose */
        static const char hull[7][15]={
            "..............",
            "......#.......",
            "......#...#...",
            "......#..###..",
            "..2222222222..",
            "..1222222221..",
            "...11111111..."};
        Color trim=RGB(28,21,11),hullc=RGB(16,11,7),shadow=RGB(8,7,5);
        int px=cx-14,py=cy+14;
        for (int j=0;j<7;j++) for (int i=0;i<14;i++) {
            char ch=hull[j][i];
            if (ch==' ') continue;
            Color c = ch=='#' ? trim : ch=='2' ? hullc : shadow;
            sea_bird_block(px+i*2,py+j*2,2,r,c);
        }
        (void)dinghy;
    } else {                                  /* dolphins off the bow */
        static const char arc[3][7]={
            "..##..",
            ".####.",
            "##..##"};
        Color back=RGB(9,12,14),wet=RGB(26,29,30);
        for (int i=0;i<3;i++) {
            int px=cx-27+i*26,py=cy+14+((i&1)?6:0);
            for (int j=0;j<3;j++) for (int k=0;k<6;k++) {
                if (arc[j][k]!='#') continue;
                Color c = (j==0)?wet:back;
                sea_bird_block(px+k*2,py+j*2,2,r,c);
            }
            sea_bird_block(px,py+7,2,r,RGB(21,25,26));   /* a wet wake */
            sea_bird_block(px+6,py+7,2,r,RGB(21,25,26));
        }
    }
}
static void sea_event_line(void) {
    if (!sea_event_live()) return;
    text(4,108,game_state.sea_event==3u?"DINGHY":"DOLPHIN",GOLD,1);
    text(4,118,"PASSING",SOFT_WHITE,1);
}
static void sea_popup(void) {
    if (!game_state.sea_mark_ticks) return;
    text_center(SEA_POPUP_Y,birds[game_state.sea_mark_id].name,WHITE,1);
    if(game_state.last_print.points){
        number(6,97,print_total(game_state.last_print.points),GOLD,1);text(25,97,"PTS",PAPER,1);
    }
}
/* The bird just added to the list, drawn in a thought bubble beside the
   glass: the player's own recollection of what they saw. */
static void sea_thought(void) {
    if (!game_state.sea_mark_ticks) return;
    Color bubble=RGB(25,25,21);
    rect(4,54,40,38,bubble);
    rect(4,54,1,1,INK);rect(43,54,1,1,INK);rect(4,91,1,1,INK);rect(43,91,1,1,INK);
    bird((int)game_state.sea_mark_id,24,71,1);
    rect(39,94,3,3,bubble);rect(44,99,2,2,bubble);
}
static unsigned sea_painted;
/* The water and sky are still between pans. Cache their 97x97 square so
   moving birds cost row DMA copies, not thousands of procedural samples. */
#define sea_lens_cache camera_output.sea
static unsigned sea_cache_day,sea_cache_scope,sea_cache_valid,sea_cache_event;
static int sea_cache_pan;
enum { SEA_LAST=9,SEA_FIRST=10,SEA_PIN=11,PRINT_SIDE=48,SEA_PIXELS=48*48 };
static Color sea_prints[12][SEA_PIXELS];
static unsigned sea_expose;
static void freeze_sea(int cx,int cy,int r) {
    /* Sample the actual composed RGB555 scene before any HUD or check mark.
       A closer monocular uses the same print size. */
    unsigned id=game_state.last_id-1;
    if(id<30 || id>=39)return;
    Color *dst=sea_prints[SEA_LAST];
    for(int y=0;y<48;y++)for(int x=0;x<48;x++){
        int dx=((2*x+1)*r)/48-r,dy=((2*y+1)*r)/48-r;
        dst[y*48+x]=sea_in_circle(dx,dy,r)?VRAM[(cy+dy)*240+cx+dx]:INK;
    }
    /* A one-pixel primary at the rim can sit exactly between sample points.
       Preserve a real feather sample in that case, never invent a full bird. */
    const BirdStyle *s=&bird_styles[id];
    unsigned i=(game_state.last_print.scene>>10)&7u;
    if(i<SEA_FLOCK) {
        int scale=sea_sprite_scale(&game_state,game_state.flock[i].size);
        int bx=sea_project_x(&game_state,game_state.flock[i].x>>4)-(15*scale)/2;
        int by=sea_project_y(&game_state,game_state.flock[i].y)-4*scale;
        int have=0,save=-1;
        Color edge=0;
        for(int y=by;y<by+8*scale && !have;y++)for(int x=bx;x<bx+15*scale;x++){
            if(!sea_in_circle(x-cx,y-cy,r))continue;
            Color c=VRAM[y*240+x];
            if(c!=s->edge && c!=s->coat && c!=s->wing_light)continue;
            int px=r==48?(x-cx+48)/2:(x-cx+34)*48/68;
            int py=r==48?(y-cy+48)/2:(y-cy+34)*48/68;
            int loc=watch_min(46,watch_max(1,py))*48+watch_min(47,px);
            if(dst[loc]==c){have=1;break;}
            save=loc;edge=c;
        }
        if(!have && save>=0)dst[save]=edge;
    }
    if(game_state.improved&1)copy(sea_prints[id-30],dst,SEA_PIXELS);
    if(game_state.improved&4)copy(sea_prints[SEA_FIRST],dst,SEA_PIXELS);
}
static void seawatch_paint(int full) {
    /* The presentation transaction publishes this completed frame atomically.
       Clear the whole scene band so old lens positions and popups cannot stay. */
    if (full) rect(0,0,240,160,INK);
    else rect(0,22,240,121,INK);
    int cx=sea_view_x(),cy=SEA_CENTER_Y,r=sea_view_r();
    if(!sea_cache_valid || sea_cache_day!=game_state.sea_day ||
       sea_cache_scope!=game_state.scope || sea_cache_pan!=game_state.sea_pan ||
       sea_cache_event!=game_state.sea_event) {
        for(int y=-r;y<=r;y++)for(int x=-r;x<=r;x++)
            sea_lens_cache[(y+r)*SEA_CACHE_W+x+r]=sea_world(cx+x,cy+y);
        sea_cache_day=game_state.sea_day;sea_cache_scope=game_state.scope;
        sea_cache_pan=game_state.sea_pan;sea_cache_event=game_state.sea_event;sea_cache_valid=1;
    }
    for (int y=cy-r;y<=cy+r;y++)
        copy((Color *)(VRAM+y*240+cx-r),sea_lens_cache+(y-cy+r)*SEA_CACHE_W,(unsigned)(2*r+1));
    if(sea_event_live())for(int y=92;y<116;y++)for(int x=50;x<239;x++) {
        Color c;
        if(sea_in_circle(x-cx,y-cy,r) && sea_event_at(x,y,&c))pixel(x,y,c);
    }
    for (unsigned i=0;i<SEA_FLOCK;i++)
        if (game_state.flock[i].state!=SEA_GONE)
            sea_bird_draw(game_state.flock[i].species,game_state.flock[i].size,
                          (int)(game_state.flock[i].x>>4),(int)game_state.flock[i].y,
                          !sea_expose && game_state.flock[i].state==SEA_TALLIED);
    if(sea_expose){freeze_sea(cx,cy,r);sea_expose=0;}
    seawatch_hud();
    sea_event_line();
    sea_thought();
    sea_popup();
}
static void seawatch_screen(void) { sea_cache_valid=0;seawatch_paint(1); sea_painted=1; }
/* A complete scene every fourth tick, or immediately after pan/scope changes. */
static unsigned sea_last_clock; /* no initialiser: an .data word would land in ROM */
static int sea_last_pan, sea_last_scope;
static void seawatch_frame(void) {
    unsigned clock=game_state.sea_clock;
    int pan=(int)game_state.sea_pan, scope=(int)game_state.scope;
    if (!sea_painted || clock<sea_last_clock || pan!=sea_last_pan || scope!=sea_last_scope ||
        clock-sea_last_clock>=4 || game_state.sea_mark_ticks) {
        seawatch_paint(0);
        sea_last_clock=clock; sea_last_pan=pan; sea_last_scope=scope; sea_painted=1;
    }
}
