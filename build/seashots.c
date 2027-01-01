/* Scratch renderer for the sea watch: dumps the screens touched by the
 * binocular/pan work. Not part of the build. */
#define GAME_PREVIEW
#include "../src/game/game.c"
#include <stdio.h>
#include <stdlib.h>
static void save(const char *dir,const char *name) {
    char path[1024]; snprintf(path,sizeof(path),"%s/%s.ppm",dir,name);
    FILE *f=fopen(path,"wb"); if(!f) {perror(path);exit(1);}
    fputs("P6\n240 160\n255\n",f);
    for(unsigned i=0;i<240*160;i++) {
        unsigned v=preview_pixels[i];
        fputc((v&31)*255/31,f); fputc(((v>>5)&31)*255/31,f); fputc(((v>>10)&31)*255/31,f);
    }
    fclose(f);
}
static void flock_init(void) {
    game_state.phase=SEAWATCH;
    game_state.region=SEA_MAP;
    game_state.scope=0;
    game_state.sea_day=1;
    game_state.sea_clock=0;
    game_state.sea_count=7;
    game_state.sea_best=11;
    game_state.sea_pan=0;
    for(unsigned i=0;i<SEA_FLOCK;i++) game_state.flock[i].state=SEA_GONE;
    game_state.flock[0].state=SEA_MARK;game_state.flock[0].x=96*16;game_state.flock[0].y=52;
    game_state.flock[0].size=1;game_state.flock[0].speed=30;game_state.flock[0].species=37;
    game_state.flock[1].state=SEA_MARK;game_state.flock[1].x=140*16;game_state.flock[1].y=74;
    game_state.flock[1].size=0;game_state.flock[1].speed=20;game_state.flock[1].species=35;
    game_state.flock[2].state=SEA_TALLIED;game_state.flock[2].x=158*16;game_state.flock[2].y=96;
    game_state.flock[2].size=1;game_state.flock[2].speed=30;game_state.flock[2].species=38;
    game_state.flock[3].state=SEA_MARK;game_state.flock[3].x=70*16;game_state.flock[3].y=112;
    game_state.flock[3].size=2;game_state.flock[3].speed=42;game_state.flock[3].species=30;
}
int main(int argc,char **argv) {
    const char *dir=argc>1?argv[1]:".";
    rules_init(&game_state);
    flock_init();
    redraw();save(dir,"sea-wide");
    game_state.sea_pan=-40;redraw();save(dir,"sea-pan-left");
    game_state.sea_pan=40;redraw();save(dir,"sea-pan-right");
    game_state.sea_pan=0;game_state.scope=1;redraw(); save(dir,"sea-mono");
    game_state.scope=0;game_state.sea_mark_ticks=90;game_state.sea_mark_id=37;
    redraw();save(dir,"sea-mark");
    /* Ticks of flight through seawatch_frame, to look for trails. */
    game_state.sea_mark_ticks=0;
    for(unsigned i=0;i<2;i++){ rules_tick(&game_state,0); seawatch_frame(); }
    save(dir,"sea-flight1");
    for(unsigned i=0;i<6;i++){ rules_tick(&game_state,0); seawatch_frame(); }
    save(dir,"sea-flight2");
    /* One bird leaves the frame entirely: nothing may stay behind. */
    game_state.flock[0].x=940*16;
    for(unsigned i=0;i<4;i++){ rules_tick(&game_state,0); seawatch_frame(); }
    save(dir,"sea-flight3");
    return 0;
}
