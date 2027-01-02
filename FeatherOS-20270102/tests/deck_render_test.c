/* Check the actual plated sprites and shutter against the same composed frame. */
#define GAME_PREVIEW
#include "../src/game/game.c"
#include <stdio.h>
#include <string.h>

static unsigned failures, samples, single, comparisons;
static Color blank[240*160];
static unsigned char masks[9][68*44];

static void deck_test_scene(unsigned scope,unsigned day) {
    rules_init(&game_state);
    game_state.phase=SEAWATCH;
    game_state.region=SEA_MAP;
    game_state.sea_day=day;
    game_state.scope=scope;
    game_state.sea_spawn=600;
    for(unsigned i=0;i<SEA_FLOCK;i++) game_state.flock[i].state=SEA_GONE;
}

static void deck_test_shapes(void) {
    deck_test_scene(0,1);
    for(unsigned size=0;size<3;size++) for(unsigned beat=0;beat<2;beat++) {
        game_state.sea_clock=beat*6;
        for(unsigned i=0;i<9;i++) {
            memset(preview_pixels,0xff,sizeof preview_pixels);
            sea_bird_draw(30+i,size,120,80,0);
            unsigned n=0;
            for(int y=58;y<102;y++) for(int x=86;x<154;x++)
                masks[i][n++]=preview_pixels[240*y+x]!=0xffff;
            for(unsigned j=0;j<i;j++) {
                comparisons++;
                if(!memcmp(masks[i],masks[j],sizeof masks[i])) {
                    if(failures<4) fprintf(stderr,"Same silhouette: %u/%u size %u beat %u\n",30+i,30+j,size,beat);
                    failures++;
                }
            }
        }
    }
}

/* A single real pixel is enough, including the tip of a streamer. Nothing
   painted outside the circle counts. Try both directions in both scopes. */
static void deck_test_rim(void) {
    for(unsigned scope=0;scope<2;scope++) for(unsigned day=1;day<=3;day+=2) {
        deck_test_scene(scope,day);
        game_state.sea_pan=sea_clamp_pan(&game_state,day==1?-999:999);
        seawatch_screen();
        memcpy(blank,preview_pixels,sizeof blank);
        int cx=sea_view_x(),r=sea_view_r();
        for(unsigned i=30;i<39;i++) for(unsigned size=0;size<3;size++)
        for(unsigned beat=0;beat<2;beat++) for(int dir=-1;dir<=1;dir+=2) {
            game_state.sea_clock=beat*6;
            game_state.flock[0].size=size;
            game_state.flock[0].state=SEA_MARK;
            game_state.flock[0].species=i;
            game_state.flock[0].speed=dir*20;
            game_state.flock[0].y=80+(day==1?0:9);
            for(int d=-4;d<=34;d++) {
                int x=cx-dir*(r/(scope?2:1)+d);
                game_state.flock[0].x=x*16;
                seawatch_paint(0);
                unsigned count=0,spill=0;
                for(int y=32;y<=128;y++) for(int sx=0;sx<240;sx++) {
                    if(preview_pixels[y*240+sx]==blank[y*240+sx]) continue;
                    if(sea_in_circle(sx-cx,y-80,r)) count++;
                    else spill++;
                }
                int visible=sea_bird_visible(&game_state,0);
                samples++;
                if(count==1) single++;
                if(spill || !!count!=visible) {
                    if(failures<4) fprintf(stderr,"Rim mismatch: %u at %d, %u drawn, %u spilled, visible %d\n",
                                           i,x,count,spill,visible);
                    failures++;
                }
            }
        }
    }
    if(!single) failures++;
}

/* The last slot draws on top. A camera must not photograph a bird hidden
   entirely behind a previously logged individual. */
static void deck_test_overlap(void) {
    deck_test_scene(0,1);
    for(unsigned i=0;i<2;i++) {
        game_state.flock[i].species=35;
        game_state.flock[i].state=SEA_MARK;
        game_state.flock[i].x=120*16;
        game_state.flock[i].y=80;
        game_state.flock[i].speed=20;
    }
    rules_input(&game_state,KEY_A);
    rules_input(&game_state,KEY_A);
    if(game_state.sea_count!=1 || game_state.flock[1].state!=SEA_TALLIED) failures++;
    game_state.flock[1].x+=16;
    rules_input(&game_state,KEY_A);
    if(game_state.sea_count!=2) failures++;
}

int main(void) {
    deck_test_shapes();
    deck_test_rim();
    deck_test_overlap();
    printf("Deck art: %u silhouettes compared, %u rim samples (%u single pixels), %u failures.\n",
           comparisons,samples,single,failures);
    return failures!=0;
}
