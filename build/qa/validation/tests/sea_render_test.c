/* Native regression for sea compositing, lens geometry, and held panning. */
#define GAME_PREVIEW
#include "../src/game/game.c"
#include <stdio.h>
#include <string.h>

static Color saved_sea[240*160];
static unsigned compared,failed;
static void expect(int ok,const char *why) {
    if(!ok){fprintf(stderr,"FAIL: %s\n",why);failed++;}
}
static void empty_sea(void) {
    rules_init(&game_state);
    game_state.phase=SEAWATCH;game_state.region=SEA_MAP;
    game_state.sea_day=1;game_state.sea_spawn=500;
    game_state.sea_pan=0;
    for(unsigned i=0;i<SEA_FLOCK;i++)game_state.flock[i].state=SEA_GONE;
}
static void bird_at(unsigned i,unsigned size,int x,int y) {
    game_state.flock[i].species=30+i;
    game_state.flock[i].size=size;game_state.flock[i].speed=28;
    game_state.flock[i].x=x*16;game_state.flock[i].y=y;
    game_state.flock[i].state=SEA_MARK;
}
static void compare_frame(const char *why) {
    seawatch_frame();
    memcpy(saved_sea,preview_pixels,sizeof saved_sea);
    for(unsigned i=0;i<240u*160u;i++)preview_pixels[i]=0x7fffu;
    seawatch_screen();
    expect(!memcmp(saved_sea,preview_pixels,sizeof saved_sea),why);compared++;
}
int main(void) {
    for(unsigned size=0;size<3;size++){
        empty_sea();bird_at(0,size,100,42);seawatch_screen();
        game_state.flock[0].x+=7*16;game_state.sea_clock=4;
        compare_frame("moving bird leaves no trail at every size");
        game_state.flock[0].state=SEA_GONE;game_state.sea_clock=8;
        compare_frame("removed bird clears its entire old footprint");
    }
    empty_sea();bird_at(0,2,101,42);bird_at(1,2,108,45);seawatch_screen();
    game_state.flock[0].x+=7*16;game_state.flock[1].x-=7*16;game_state.sea_clock=4;
    compare_frame("overlapping birds compose in stable order");
    empty_sea();seawatch_screen();
    expect(preview_pixels[95*240+120]!=INK,"lower lens has a complete sky");
    game_state.sea_clock=SEA_SESSION_TICKS/2;seawatch_screen();
    expect(preview_pixels[18*240+180]==RGB(8,12,14),"timebar reaches half width at half time");
    game_state.sea_clock=SEA_SESSION_TICKS;seawatch_screen();
    expect(preview_pixels[18*240]==RGB(8,12,14),"timebar is empty at session end");
    game_state.sea_clock=0;seawatch_screen();
    expect(preview_pixels[18*240+239]==RGB(24,28,26),"timebar is full at session start");
    int camera=game_state.sea_pan;
    for(unsigned i=0;i<12;i++)rules_tick(&game_state,KEY_RIGHT);
    expect(game_state.sea_pan>camera,"holding right pans the sea camera");
    camera=game_state.sea_pan;
    for(unsigned i=0;i<12;i++)rules_tick(&game_state,KEY_LEFT);
    expect(game_state.sea_pan<camera,"holding left pans the sea camera");
    for(unsigned scope=0;scope<2;scope++) {
        empty_sea();game_state.scope=scope;seawatch_screen();
        for(unsigned step=0;step<40;step++) {
            rules_input(&game_state,step<20?KEY_LEFT:KEY_RIGHT);
            game_state.sea_clock+=4;
            compare_frame("panning clears the entire old lens footprint");
            memcpy(saved_sea,preview_pixels,sizeof saved_sea);
            game_state.sea_mark_ticks=90;game_state.sea_mark_id=33;
            seawatch_screen();
            int damaged=0;
            for(int y=22;y<143;y++)for(int x=0;x<240;x++)
                if(sea_in_circle(x-sea_view_x(),y-SEA_CENTER_Y,sea_view_r()) &&
                   preview_pixels[y*240+x]!=saved_sea[y*240+x]) damaged++;
            expect(!damaged,"portrait and species name never cover the lens");
            game_state.sea_mark_ticks=0;game_state.sea_clock+=4;
            compare_frame("expired popup and portrait clear completely");
        }
        rules_input(&game_state,KEY_SELECT);game_state.sea_clock+=4;
        compare_frame("scope switch clears old larger or displaced lens");
    }
    empty_sea();game_state.scope=1;bird_at(0,0,150,80);seawatch_screen();
    unsigned bird_pixels=0;
    for(int y=70;y<90;y++)for(int x=100;x<155;x++)
        if(preview_pixels[y*240+x]==bird_styles[30].edge)bird_pixels++;
    expect(!bird_pixels,"monocular projects a distant bird outside the zoomed field");
    bird_at(0,0,130,80);seawatch_screen();
    unsigned projected_pixels=0;
    for(int y=70;y<90;y++)for(int x=138;x<154;x++)
        if(preview_pixels[y*240+x]==bird_styles[30].edge)projected_pixels++;
    expect(projected_pixels>0,"monocular magnifies bird offset about lens center");
    printf("Sea regression: %u frame comparisons, %u failures.\n",compared,failed);
    return failed?1:0;
}
