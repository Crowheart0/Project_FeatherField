/* Native renderer for inspecting every screen without emulator dependencies.
 * gcc -std=c99 -O2 -Ibuild/game_assets src/game/preview.c src/game/rules.c -o build/game_preview
 * build/game_preview build/game_assets
 * This is a preview only; device acceptance tests run the actual ROM in QEMU.
 */
#define GAME_PREVIEW
#include "game.c"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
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
int main(int argc,char **argv) {
    const char *dir=argc>1?argv[1]:".";
    rules_init(&game_state); redraw(); save(dir,"title");
    rules_input(&game_state,KEY_A);redraw();save(dir,"map-east");
    rules_input(&game_state,KEY_A);redraw();save(dir,"birder-dialogue");
    rules_input(&game_state,KEY_A);
    for(unsigned i=0;i<9;i++) {
        char name[20]; game_state.habitat=i/3; game_state.selection=i%3;
        redraw(); snprintf(name,sizeof(name),"bird-%u",i);save(dir,name);
    }
    game_state.habitat=1;game_state.selection=2;game_state.time=2;
    rules_input(&game_state,KEY_A);game_state.focus_pos=rules_focus_start(&game_state)+3;
    redraw();save(dir,"focus");
    for(unsigned level=0;level<6;level++) {
        static const unsigned distances[6]={0,1,2,4,7,11};char name[24];
        game_state.focus_pos=rules_focus_start(&game_state)-distances[level];
        redraw();snprintf(name,sizeof name,"focus-blur-%u",level);save(dir,name);
    }
    /* Incremental cursor movement must match a fresh full render, including bounces. */
    static Color incremental[240*160];
    for(unsigned tick=0;tick<600;tick++) {
        unsigned previous_pos=game_state.focus_pos;
        if(rules_tick(&game_state,0)) {
            focus_cursor(previous_pos);memcpy(incremental,preview_pixels,sizeof incremental);
            focusing();
            if(memcmp(incremental,preview_pixels,sizeof incremental)) {
                fprintf(stderr,"Focus cursor rendering mismatch at tick %u\n",tick);return 1;
            }
        }
    }
    game_state.focus_pos=rules_focus_start(&game_state);rules_input(&game_state,KEY_A);
    if(game_state.phase!=FOCUS || game_state.focus_stage!=1) return 1;
    draw_input_change(FOCUS);
    memcpy(incremental,preview_pixels,sizeof incremental);
    focusing();
    if(memcmp(incremental,preview_pixels,sizeof incremental)) return 1;
    save(dir,"follow-shutter");
    game_state.focus_pos=rules_focus_start(&game_state);rules_input(&game_state,KEY_A);
    if(game_state.phase!=HAPPY) {fprintf(stderr,"Missing success feedback\n");return 1;}
    for(unsigned frame=0;frame<6;frame++) {
        char name[24];game_state.focus_ticks=frame*12;redraw();
        snprintf(name,sizeof name,"focus-happy-%u",frame);save(dir,name);
    }
    game_state.seen=341;game_state.phase=JOURNAL;redraw();save(dir,"journal");
    game_state.seen=511;game_state.score=76;game_state.stamps=7;game_state.phase=RESULTS;redraw();save(dir,"results");
    game_state.unlocked=REGION_COUNT-1;
    for(unsigned map=0;map<REGION_COUNT;map++) {
        char name[20];
        game_state.region=game_state.map_book=map;game_state.phase=OVERWORLD;
        game_state.map_x=world_guide_x(map)-1;game_state.map_y=world_guide_y(map);
        redraw();snprintf(name,sizeof name,"map-%02u",map);save(dir,name);
    }
    game_state.phase=ROUTES;redraw();save(dir,"routes");
    game_state.phase=ACHIEVEMENTS;game_state.badges=1;redraw();save(dir,"badges");
    game_state.atlas_seen=(1u<<SPECIES_COUNT)-1;game_state.phase=JOURNAL;
    for(unsigned page=0;page<(SPECIES_COUNT+5)/6;page++) {char name[16];game_state.atlas_page=page;redraw();snprintf(name,sizeof name,"atlas-%u",page);save(dir,name);}
    return 0;
}
