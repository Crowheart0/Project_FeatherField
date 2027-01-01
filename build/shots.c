/* Scratch renderer: dumps only the screens this change touches, without the
 * gameplay assertions preview.c carries.  Not part of the build.
 */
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
int main(int argc,char **argv) {
    const char *dir=argc>1?argv[1]:".";
    rules_init(&game_state); redraw(); save(dir,"shot-title-row0");
    rules_input(&game_state,KEY_DOWN);rules_input(&game_state,KEY_DOWN);
    redraw();save(dir,"shot-title-row2");
    rules_input(&game_state,KEY_DOWN);redraw();save(dir,"shot-title-row3");
    rules_input(&game_state,KEY_A);redraw();save(dir,"shot-routes-test");
    game_state.phase=SEA_PORT;redraw();save(dir,"shot-sea-port-assist");
    game_state.phase=OVERWORLD;game_state.map_book=game_state.region=0;
    game_state.map_x=world_dock_x(0);game_state.map_y=world_dock_y(0)+1;
    redraw();save(dir,"shot-map-dock-assist");
    game_state.phase=ABOUT;redraw();save(dir,"shot-about");
    game_state.phase=TITLE;game_state.menu_row=0;redraw();save(dir,"shot-title-plain");
    return 0;
}
