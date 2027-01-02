#include <stdio.h>
#include "rules.h"
#include "field_activity.h"
int main(void){
    GameState g;
    for(int old=0;old<=1;old++) {
        unsigned ready=0,flew=0,dirs[20]={0},steps=0,nearest=0;
        for(unsigned seed=0;seed<65536;seed++) {
            rules_init(&g);g.phase=PLAY;g.habitat=1;g.selection=0;g.random_state=seed;
            if(old)g.region_seen[0]=8;
            rules_input(&g,KEY_A);if(g.phase!=PAN)return 1;
            ready+=field_search_visible(&g);
            int i=0;while(!field_search_visible(&g)&&i<19){rules_input(&g,field_search_direction(&g));i++;}
            dirs[i]++;steps+=i;
            rules_input(&g,KEY_A);flew+=g.phase==FRAMING;
            if(g.phase==FRAMING)nearest+=rules_framed(&g);
        }
        printf("FIND familiar=%d seeds=65536 ready=%u steps=%u fly=%u framed_on_entry=%u histogram=",old,ready,steps,flew,nearest);
        for(int i=0;i<20;i++)printf("%u,",dirs[i]);puts("");
    }
    for(unsigned m=0;m<12;m++){
        int hits[3]={0},total[3]={0};
        for(int y=1;y<=5;y++)for(int x=1;x<=13;x++){
            if(!world_walkable(m,x,y))continue;
            unsigned dirs[]={KEY_LEFT,KEY_RIGHT,KEY_UP,KEY_DOWN};
            unsigned dest[3]={0};
            for(int d=0;d<4;d++) {
                int dx=(d==1)-(d==0),dy=(d==3)-(d==2);
                if(!world_walkable(m,x-dx,y-dy)||x-dx==0||x-dx==14)continue;
                rules_init(&g);g.phase=OVERWORLD;g.region=g.map_book=m;g.map_x=x-dx;g.map_y=y-dy;
                rules_input(&g,dirs[d]);unsigned h=g.encounter;
                if(h&&g.map_x==x&&g.map_y==y&&!dest[h-1]){
                    dest[h-1]=1;total[h-1]++;
                    rules_input(&g,KEY_A);
                    if(g.phase==PLAY)hits[h-1]++;
                    else printf("collision map=%u x=%d y=%d h=%u phase=%u tide=%u\n",m,x,y,h-1,g.phase,g.tide_pass);
                }
            }
        }
        printf("perches m=%u h0=%d/%d h1=%d/%d h2=%d/%d\n",m,hits[0],total[0],hits[1],total[1],hits[2],total[2]);
    }
    for(int r=0;r<2;r++){
        unsigned seen=0,complete=0,all_spawn=0,rare=0,rare_hit=0,trips=0,caught=0,spawn=0,dir=0,unset=0,all_seen_no_pan=0;
        for(unsigned seed=0;seed<4096;seed++){
            rules_init(&g);g.region=g.map_book=SEA_MAP;g.phase=NPC_DIALOG;g.reply=r;g.random_state=seed;
            rules_input(&g,KEY_START);unsigned pool=0;
            if(g.phase!=SEAWATCH||g.sea_route!=r)return 2;
            for(int t=0;t<2700;t++) {
                int trySpawn=g.sea_spawn==0;
                int empty=0;while(empty<6&&g.flock[empty].state!=SEA_GONE)empty++;
                if(!(t%12))rules_input(&g,KEY_A);
                rules_tick(&g,0);
                if(trySpawn&&empty<6&&g.phase==SEAWATCH&&g.sea_clock>0){
                    unsigned id=g.flock[empty].species;pool|=1u<<(id-30);spawn++;dir+=g.flock[empty].x<0;
                }
            }
            if(g.phase!=RESULTS)return 3;
            if(g.productive_legs==3)trips++;
            caught+=g.observations;
            seen+=rules_count(g.seen);complete+=rules_count(g.seen)==(r?9u:5u);
            all_spawn+=rules_count(pool)==(r?9u:5u);
            rare+=!!(pool&(1u<<5));rare_hit+=rules_atlas_has(&g,35);
            all_seen_no_pan+=rules_count(pool)==rules_count(g.seen);
            unset+=!g.sea_gift;
        }
        printf("SEA r=%d seed=4096 spawn=%u left=%u caught=%u three=%u noGift=%u seen=%u full=%u full_spawn=%u rare_spawn=%u rare_mark=%u all_spawned_species_recorded=%u\n",r,spawn,dir,caught,trips,unset,seen,complete,all_spawn,rare,rare_hit,all_seen_no_pan);
    }
}
