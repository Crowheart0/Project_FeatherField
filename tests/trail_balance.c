/* Supplemental deterministic policy comparison, not a human play study.
   Both pilots receive the same seeded spawns and use only ordinary inputs. */
#include <stdio.h>
#include <assert.h>
#include "../src/game/field_activity.h"

static unsigned voyage(unsigned seed,int moving, unsigned *stamps, unsigned *marks) {
    GameState g;
    rules_init(&g);g.region=g.map_book=SEA_MAP;g.phase=NPC_DIALOG;
    g.reply=1;g.random_state=seed;
    rules_input(&g,KEY_START);
    unsigned fingerprint=1;
    for(unsigned tick=0;tick<2700;tick++){
        if(!moving) {
            if(!(tick%12))rules_input(&g,KEY_A);
        } else if(deck_ready(&g))rules_input(&g,KEY_A);
        else if(!(tick%6) && g.deck_hint) {
            unsigned i=g.deck_hint-1;
            int dx=(g.flock[i].x>>4)-SEA_CENTER_X-g.sea_pan;
            if(dx< -3 || dx>3)rules_input(&g,dx<0?KEY_LEFT:KEY_RIGHT);
        }
        rules_tick(&g,0);
        if(!(tick%8))for(unsigned i=0;i<SEA_FLOCK;i++)
            if(g.flock[i].state!=SEA_GONE)fingerprint=fingerprint*31u+g.flock[i].species+g.flock[i].x;
    }
    assert(g.phase==RESULTS && g.deck_stamps<=g.observations);
    assert(g.deck_bonus==6*g.deck_stamps);
    *stamps+=g.deck_stamps;*marks+=g.observations;
    return fingerprint;
}
int main(void) {
    unsigned fixed=0,follow=0,n1=0,n2=0,any=0;
    for(unsigned seed=0;seed<4096;seed++) {
        unsigned before=follow;
        unsigned a=voyage(seed,0,&fixed,&n1),b=voyage(seed,1,&follow,&n2);
        assert(a==b);any+=follow!=before;
    }
    printf("4096 paired voyages: fixed marks=%u stamps=%u; moving marks=%u stamps=%u rewarded runs=%u\n",n1,fixed,n2,follow,any);
    assert(!fixed && n1 && follow && any);
    unsigned max_steps=0;
    for(unsigned seed=0;seed<65536;seed++)for(unsigned old=0;old<=1;old++) {
        GameState g;
        rules_init(&g);g.phase=PLAY;g.habitat=1;g.random_state=seed;g.trail_mode=1;
        g.audio_off=3;g.region_seen[0]=old?8:0;
        rules_input(&g,KEY_A);
        assert(g.phase==PAN && !field_search_visible(&g));
        unsigned steps=0;
        while(steps<15 && !field_search_visible(&g)) {
            rules_input(&g,field_search_direction(&g));steps++;
        }
        assert(field_search_visible(&g));
        rules_input(&g,KEY_A);
        assert(g.phase==FOCUS || g.phase==FRAMING);
        if(steps>max_steps)max_steps=steps;
    }
    printf("131072 muted duck searches at initial positions: no instant locks, max steps=%u\n",max_steps);
    return 0;
}
