/* Rule-level diagnostics. Coordinates are constructed, not a playthrough. */
#include <stdio.h>
#include <assert.h>
#include "rules.h"
#include "field_activity.h"

static void walk(void) {
    unsigned moves=0,events=0,overshadow=0,sites=0;
    for(int m=0;m<12;m++){
        unsigned hmask=0;
        for(int y=1;y<=5;y++)for(int x=1;x<=13;x++)for(int d=0;d<4;d++) {
            int dx=(d==0)-(d==1),dy=(d==2)-(d==3);
            if(!world_walkable(m,x,y) || x-dx<=0 || x-dx>=14 || !world_walkable(m,x-dx,y-dy))continue;
            unsigned arrows[]={KEY_RIGHT,KEY_LEFT,KEY_DOWN,KEY_UP};
            GameState g;rules_init(&g);g.map_book=g.region=m;
            g.phase=OVERWORLD;g.map_x=x-dx;g.map_y=y-dy;
            rules_input(&g,arrows[d]);moves++;
            unsigned h=g.encounter;
            if(!h)continue;
            events++;rules_input(&g,KEY_A);
            if(g.phase==PLAY)hmask|=1u<<(h-1);
            else{
                overshadow++;
                printf("overlap m=%d x=%d y=%d key=%u h=%u phase=%u\n",m,x,y,arrows[d],h,g.phase);
            }
        }
        sites+=rules_count(hmask);
    }
    printf("MAP moves=%u encounters=%u overridden=%u sites=%u/36\n",moves,events,overshadow,sites);
}
static void squad(void) {
    unsigned count=0,committed=0;
    for(unsigned team=0;team<4096;team++)if(rules_count(team)==4) {
        GameState g;rules_init(&g);g.phase=SEA_PORT;g.crew=4095;
        rules_input(&g,KEY_SELECT);
        for(int i=0;i<12;i++){
            if(15u&(1u<<i))rules_input(&g,KEY_A);
            rules_input(&g,KEY_DOWN);
        }
        for(int i=0;i<12;i++){
            if(team&(1u<<i))rules_input(&g,KEY_A);
            rules_input(&g,KEY_DOWN);
        }
        count++;rules_input(&g,KEY_START);rules_input(&g,KEY_A);
        if(g.phase==OVERWORLD && g.map_book==SEA_MAP && g.squad==team && field_team(&g)==team)committed++;
    }
    printf("TEAM full roster chosen=%u committed=%u\n",count,committed);
}
static void weight(void) {
    unsigned eligible=0,negative=0,forced=0,centered=0;
    for(unsigned m=0;m<12;m++)for(unsigned t=0;t<3;t++)for(unsigned s=0;s<9;s++) {
        unsigned id=region_species(m,s);
        if(birds[id].cost==3 && t!=birds[id].preferred)continue;
        for(unsigned seed=0;seed<256;seed++){
            GameState g;rules_init(&g);g.region=g.map_book=g.trip_region=m;
            g.phase=PLAY;g.habitat=s/3;g.selection=s%3;g.time=t;g.day=t+1;
            g.random_state=seed;g.trail_mode=1;
            rules_input(&g,KEY_A);
            assert(g.phase==PAN);
            eligible++;
            for(int i=0;i<48;i++) rules_tick(&g,0);
            for(unsigned i=0;i<22 && !field_search_visible(&g);i++)rules_input(&g,field_search_direction(&g));
            if(!field_search_visible(&g))negative++;
            if(g.region==11){
                rules_input(&g,KEY_A);
                if(g.phase==FRAMING)forced++;
            }
            if(field_search_visible(&g) && g.phase==PAN)centered++;
        }
    }
    printf("TRAIL after48 positions=%u search_failed=%u other_visible=%u liaoning_flight=%u\n",eligible,negative,centered,forced);
}
int main(void) {walk();squad();weight();}
