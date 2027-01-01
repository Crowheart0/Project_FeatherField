/* Host pixel regression. Build with -Isrc/game -Ibuild/game_assets and rules.c. */
#define GAME_PREVIEW
#include "../src/game/game.c"
#include <stdio.h>
#include <string.h>

static int visit(unsigned map,unsigned habitat,unsigned offset) {
    static const unsigned steps[]={KEY_LEFT,KEY_RIGHT,KEY_UP,KEY_DOWN};
    for(unsigned y=1;y<=5;y++)for(unsigned x=1;x<=13;x++) {
        if(!world_walkable(map,x,y))continue;
        for(unsigned k=0;k<4;k++) {
            rules_init(&game_state);
            game_state.phase=OVERWORLD;
            game_state.map_book=game_state.region=map;
            game_state.map_x=x;game_state.map_y=y;game_state.world_ticks=offset;
            game_state.hat=offset%3;
            rules_input(&game_state,steps[k]);
            if(game_state.map_book==map && game_state.encounter==habitat+1 &&
               game_state.flush_ticks==1800) return 1;
        }
    }
    return 0;
}

int main(void) {
    static Color top[240*16],motion[240*160];
    unsigned runs=0,frames=0,damaged=0,stale=0;
    for(unsigned m=0;m<REGION_COUNT;m++) for(unsigned h=0;h<3;h++)
        for(unsigned offset=0;offset<8;offset++) {
            if(!visit(m,h,offset)) {
                fprintf(stderr,"no approach for map %u habitat %u\n",m,h);
                return 1;
            }
            runs++;
            redraw();
            memcpy(top,preview_pixels,sizeof top);
            /* Run uninterrupted incremental frames through departure, the
               empty interval, return and the next idle animation cycle. */
            for(unsigned t=1;t<=1864;t++) {
                if(!rules_tick(&game_state,0))continue;
                overworld_motion();
                frames++;
                if(memcmp(preview_pixels,top,sizeof top))damaged++;
                memcpy(motion,preview_pixels,sizeof motion);
                overworld();
                if(memcmp(preview_pixels,motion,sizeof motion)) {
                    if(stale<6) {
                        unsigned i=0;
                        while(preview_pixels[i]==motion[i])i++;
                        fprintf(stderr,"map %u habitat %u offset %u tick %u at (%u,%u)\n",
                                m,h,offset,t,i%240,i/240);
                    }
                    stale++;
                }
                memcpy(preview_pixels,motion,sizeof motion);
            }
        }
    printf("MAP-RENDER runs=%u frames=%u damaged_headers=%u stale_frames=%u\n",
           runs,frames,damaged,stale);
    return damaged || stale;
}
