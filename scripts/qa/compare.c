#define GAME_PREVIEW
#include "../../src/game/game.c"
#include <stdio.h>
#include <string.h>
static Color before[240*160];
#define REQUIRE(x) do{if(!(x)){fprintf(stderr,"line %d: %s (region %u id %u)\n",__LINE__,#x,game_state.region,selected_species());return 1;}}while(0)
int main(void){
    unsigned frames=0,samples=0,exhibits=0;
    for(unsigned m=0;m<12;m++)for(unsigned slot=0;slot<9;slot++)for(unsigned air=0;air<3;air++){
        volatile GameState *g=&game_state;
        rules_init(g);g->region=m;g->phase=FOCUS;g->habitat=slot/3;g->selection=slot%3;
        unsigned id=selected_species();
        g->time=birds[id].preferred;g->day=g->time+1;
        g->filter=(m+slot+air)%5;g->idle_ticks=16*slot;
        g->trail_mode=1;g->weather=(slot+m)%4;g->flight_ticks=16*(slot%2);
        g->airborne=air!=0;g->flight_dx=air==2?-2:2;
        g->bird_x=air?100+slot*5:(int)slot*5-20;
        g->bird_y=air?46+(slot%3)*7:(int)(slot%3)*7-10;
        g->camera_x=air?112:0;g->camera_y=air?53:0;
        g->focus_stage=birds[id].cost>1;g->focus_pos=rules_gold_start(g);
        int cx=air?g->camera_x:watch_bird_x(),cy=air?g->camera_y:watch_bird_y();
        int w=air?FRAME_HALF_W:33,h=air?FRAME_HALF_H:23;
        focusing();memcpy(before,preview_pixels,sizeof before);
        rules_input(g,KEY_A);
        REQUIRE(g->phase==HAPPY && g->last_id==id+1);
        PhotoPrint p=album_view(g,id,0);
        REQUIRE(p.meta && p.points && print_total(p.points)<=100);
        g->filter=0;g->weather=0;g->habitat=(g->habitat+1)%3;
        draw_print(id,p,0,7,32,2);
        for(int y=4;y<96;y++)for(int x=40;x<200;x++){
            int dx=x-cx,dy=y-cy;
            if(dx<0)dx=-dx;
            if(dy<0)dy=-dy;
            if((dx==w && dy<=h && dy>h-6) || (dy==h && dx<=w && dx>w-6))continue;
            if(air && dx+dy==1)continue;
            int half=lens_width(y);
            if(!((x>=86-half && x<=86+half)||(x>=154-half && x<=154+half)))continue;
            REQUIRE(before[y*240+x]==preview_pixels[(y+28)*240+x-33]);samples++;
        }
        frames++;
        /* First print must survive changing the active scene, including in the show. */
        draw_print(id,p,0,10,44,1);memcpy(before,preview_pixels,sizeof before);
        g->finale_ticks=FINALE_TICKS-100;finale_screen();
        for(int y=0;y<46;y++)REQUIRE(!memcmp(before+(y+44)*240+10,preview_pixels+(y+31)*240+80,80*sizeof(Color)));
        exhibits++;
    }
    for(unsigned scope=0;scope<2;scope++)for(unsigned day=1;day<=3;day++){
        volatile GameState *g=&game_state;
        rules_init(g);g->phase=SEAWATCH;g->region=SEA_MAP;g->sea_day=day;g->scope=scope;
        g->sea_pan=18;g->sea_event=4;g->sea_clock=475;g->sea_event_clock=600;
        for(int i=0;i<6;i++)g->flock[i].state=SEA_GONE;
        g->flock[0].state=SEA_MARK;g->flock[0].x=16*138;g->flock[0].y=80;
        g->flock[0].species=37;g->flock[0].size=2;
        seawatch_screen();memcpy(before,preview_pixels,sizeof before);
        rules_input(g,KEY_A);REQUIRE(g->record_count==1);sea_expose=1;seawatch_screen();
        int r=sea_view_r();
        for(int y=1;y<47;y++)for(int x=0;x<48;x++){
            int dx=(2*x+1)*r/48-r,dy=(2*y+1)*r/48-r;
            if(!sea_in_circle(dx,dy,r))continue;
            REQUIRE(sea_prints[7][y*48+x]==before[(80+dy)*240+138+dx]);
            samples++;
        }
        REQUIRE(!memcmp(sea_prints[7],sea_prints[SEA_FIRST],SEA_PIXELS*2));
        REQUIRE(!memcmp(sea_prints[7],sea_prints[SEA_LAST],SEA_PIXELS*2));
        frames++;
    }
    printf("%u frames, %u pixel matches, %u exhibits\n",frames,samples,exhibits);
}
