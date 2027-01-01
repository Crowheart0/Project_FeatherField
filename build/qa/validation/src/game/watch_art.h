/* One screen-space coordinate system and one staging surface for every watch
 * phase. Rectangles use exclusive right/bottom edges. The 161x93 bounding
 * box contains both binocular circles, including their top and bottom rims. */
enum { WATCH_LEFT=LENS_LEFT-LENS_RADIUS, WATCH_RIGHT=LENS_RIGHT+LENS_RADIUS+1,
       WATCH_TOP=LENS_Y-LENS_RADIUS, WATCH_BOTTOM=LENS_Y+LENS_RADIUS+1,
       WATCH_W=WATCH_RIGHT-WATCH_LEFT, WATCH_H=WATCH_BOTTOM-WATCH_TOP };
typedef struct {int x0,y0,x1,y1;} WatchBox;
static union {
    Color perched[FOCUS_AREA_W*FOCUS_AREA_H]; /* PLAY's idle animation */
    Color watch[WATCH_H][WATCH_W];
    Color sea[97*97]; /* mutually exclusive with the land camera */
} camera_output;
static WatchBox watch_previous,watch_dirty;
static int watch_full;
static int watch_min(int a,int b) {return a<b?a:b;}
static int watch_max(int a,int b) {return a>b?a:b;}
static int watch_bird_x(void) {return 120+game_state.bird_x-game_state.camera_x;}
static int watch_bird_y(void) {return 56+game_state.bird_y-game_state.camera_y;}
static WatchBox watch_union(WatchBox a,WatchBox b) {
    return (WatchBox){watch_min(a.x0,b.x0),watch_min(a.y0,b.y0),
                      watch_max(a.x1,b.x1),watch_max(a.y1,b.y1)};
}
static const Color *watch_raw_row(int y) {
    unsigned back=game_state.habitat+(game_state.region==SEA_MAP?3:0);
    return backgrounds[back]+240*(y<18?0:y-18);
}
static void scene_branch(Color *dst,int x0,int x1,int y,unsigned habitat) {
    if(habitat!=0 || y<78 || y>84) return;
    /* Rasterization of the two original branch lines, before lens filtering. */
    static const uint8_t starts[]={140,141,143,145,147,149,151};
    static const uint8_t ends[]  ={141,143,145,147,149,151,152};
    int a=y==82?128:starts[y-78], b=y==82?178:ends[y-78];
    for(int x=watch_max(a,x0);x<watch_min(b,x1);x++) dst[x-x0]=RGB(9,9,6);
}
static void watch_branch_row(Color *dst,int x0,int x1,int y){scene_branch(dst,x0,x1,y,game_state.habitat);}
static void watch_reset(void) {watch_full=1;}
static void watch_begin(WatchBox current) {
    WatchBox box=watch_union(watch_previous,current);
    watch_previous=current;
    if(watch_full) box=(WatchBox){WATCH_LEFT,WATCH_TOP,WATCH_RIGHT,WATCH_BOTTOM};
    box.x0=watch_max(box.x0,WATCH_LEFT);box.y0=watch_max(box.y0,WATCH_TOP);
    box.x1=watch_min(box.x1,WATCH_RIGHT);box.y1=watch_min(box.y1,WATCH_BOTTOM);
    watch_dirty=box;
    if(box.x1<=box.x0)return;
    for(int y=box.y0;y<box.y1;y++) {
        Color *row=&camera_output.watch[y-WATCH_TOP][box.x0-WATCH_LEFT];
        copy(row,watch_raw_row(y)+box.x0,(unsigned)(box.x1-box.x0));
        watch_branch_row(row,box.x0,box.x1,y);
    }
}
static void watch_ink(int x,int y,Color c) {
    if(x>=watch_dirty.x0 && x<watch_dirty.x1 && y>=watch_dirty.y0 && y<watch_dirty.y1)
        camera_output.watch[y-WATCH_TOP][x-WATCH_LEFT]=c;
}
/* Fixed in lens coordinates. Dirty rectangles never move weather with the subject. */
static void scene_weather(unsigned sky){
    if(sky<2)return;
    for(int j=0;j<24;j++){
        int x=48+(j*17)%137,y=12+(j*29)%76;
        for(int k=0;k<(sky==3?7:4);k++)watch_ink(x+(sky==3?k:0),y+(sky==2?k:0),RGB(24,27,28));
    }
}
static void watch_submit(void) {
    if(game_state.trail_mode)scene_weather(game_state.weather);
    if(watch_full) {
        /* Clear the telescope body directly; the visible apertures receive
           exactly one transfer per span, already containing the subject. */
        rect(0,0,240,WATCH_TOP,INK);
        rect(0,WATCH_BOTTOM,240,98-WATCH_BOTTOM,INK);
        for(int y=WATCH_TOP;y<WATCH_BOTTOM;y++){
            int h=lens_width(y),left=LENS_LEFT-h,right=LENS_RIGHT+h;
            rect(0,y,left,1,INK);rect(right+1,y,239-right,1,INK);
            if(LENS_LEFT+h+1<LENS_RIGHT-h)
                rect(LENS_LEFT+h+1,y,LENS_RIGHT-LENS_LEFT-2*h-1,1,INK);
        }
        watch_full=0;
    }
    int width=watch_dirty.x1-watch_dirty.x0;
    if(width<=0)return;
    for(int y=watch_dirty.y0;y<watch_dirty.y1;y++)
        lens_row(watch_dirty.x0,y,&camera_output.watch[y-WATCH_TOP][watch_dirty.x0-WATCH_LEFT],width);
}
/* Both flight wing poses and perched poses use a 38x27 source, centered at
 * (22,13) and padded with six pixels for the blur. Always project at 2x. */
static WatchBox watch_sprite_box(int bx,int by,int flipped) {
    int left=bx-(flipped?42:56);
    return (WatchBox){left,by-38,left+2*FOCUS_ART_W,by-38+2*FOCUS_ART_H};
}
static void watch_sprite(const uint32_t *layer,int bx,int by,int flipped) {
    WatchBox box=watch_sprite_box(bx,by,flipped);
    int left=watch_max(box.x0,watch_dirty.x0),right=watch_min(box.x1,watch_dirty.x1);
    int top=watch_max(box.y0,watch_dirty.y0),bottom=watch_min(box.y1,watch_dirty.y1);
    for(int y=top;y<bottom;y++){
        const uint32_t *src=layer+((y-box.y0)/2)*FOCUS_ART_W;
        for(int x=left;x<right;x++){
            int u=(x-box.x0)/2;
            uint32_t fg=src[flipped?FOCUS_ART_W-1-u:u];
            if(fg>>24) {
                Color *p=&camera_output.watch[y-WATCH_TOP][x-WATCH_LEFT];
                *p=focus_blend(fg,*p);
            }
        }
    }
}
static void watch_reticle(int cx,int cy,int hw,int hh,Color color,int center) {
    for(int dx=-1;dx<=1;dx+=2) for(int dy=-1;dy<=1;dy+=2){
        int x=cx+dx*hw,y=cy+dy*hh;
        for(int i=0;i<6;i++){
            watch_ink(x-dx*i,y,color);watch_ink(x,y-dy*i,color);
        }
    }
    if(center){
        watch_ink(cx-1,cy,WHITE);watch_ink(cx+1,cy,WHITE);
        watch_ink(cx,cy-1,WHITE);watch_ink(cx,cy+1,WHITE);
    }
}
