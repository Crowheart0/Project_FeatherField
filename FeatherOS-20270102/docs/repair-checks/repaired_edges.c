/* Supplementary rule checks against the report's reproduced states. */
#include <assert.h>
#include <stdio.h>
#include "rules.h"
unsigned guide_subject(unsigned province,unsigned reply);
int main(void) {
    unsigned checks=0, empty=0, replaced=0;
    for(unsigned m=0;m<12;m++)for(unsigned branch=0;branch<2;branch++)
    for(unsigned t=0;t<3;t++)for(unsigned seen=0;seen<512;seen++){
        GameState g;rules_init(&g);g.phase=NPC_DIALOG;
        g.region=g.trip_region=g.map_book=m;g.time=t;g.day=t+1;g.guide_step=5;
        g.branch=g.reply=branch;g.seen=seen;g.reminder=4;g.reminder_map=(m+1)%12;
        unsigned nominal=guide_subject(m,branch), lead=guide_lead(&g,nominal);
        GameState via_a=g;rules_input(&via_a,KEY_A);rules_input(&g,KEY_SELECT);
        if(lead>=9){
            assert(g.phase==NPC_DIALOG && g.reminder==4 && g.reminder_map==(m+1)%12);
            assert(via_a.phase==PLAY);
            empty++;
        }else{
            assert(lead<9 && !(seen&(1u<<lead)) && birds[region_species(m,lead)].preferred>=t);
            assert(via_a.phase==PLAY && via_a.habitat*3+via_a.selection==lead);
            assert(g.phase==PLAY && g.reminder==lead+1 && g.reminder_map==m);
            while(g.time<birds[region_species(m,lead)].preferred)rules_input(&g,KEY_B);
            assert(g.habitat*3+g.selection==lead);
            replaced+=lead!=nominal;
        }
        checks++;
    }
    printf("GUIDE %u states, %u empty, %u alternatives, zero mismatches\n",checks,empty,replaced);
    unsigned tracking=0;
    for(unsigned lan=0;lan<=1;lan++)for(unsigned ticks=0;ticks<=(lan?18u:24u);ticks++){
        GameState g;rules_init(&g);g.region=g.map_book=SEA_MAP;g.phase=NPC_DIALOG;g.reply=1;
        rules_input(&g,KEY_START);g.sea_spawn=1000;g.squad=lan?8:0;
        for(unsigned i=0;i<2;i++){
            g.flock[i].species=35;g.flock[i].state=SEA_MARK;g.flock[i].size=0;
            g.flock[i].x=16*110;g.flock[i].y=80;g.flock[i].speed=20;
        }
        unsigned length=lan?18:24;
        for(unsigned t=0;t<length;t++){
            if(length-t==ticks)rules_input(&g,KEY_RIGHT);
            rules_tick(&g,0);
        }
        if(!ticks)rules_input(&g,KEY_RIGHT);
        int expected=ticks>=6 && ticks<length;
        assert(deck_ready(&g)==expected);
        rules_input(&g,KEY_A);
        assert(g.sea_count==1 && g.flock[1].state==SEA_TALLIED && g.deck_stamps==(unsigned)expected);
        tracking++;
    }
    printf("DECK %u pan timings (18/24 ticks), zero mismatches\n",tracking);
    return 0;
}
