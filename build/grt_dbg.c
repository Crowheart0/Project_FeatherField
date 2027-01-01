#include "../src/game/rules.h"
#ifndef GAME_RULES_KERNEL
#include <stdio.h>
#endif
#define CHECK(x) do { if (!(x)) return __LINE__; } while(0)
#include "gift_test.h"
static int same(const char *a,const char *b) {while(*a&&*a==*b){a++;b++;}return *a==*b;}
static void begin_walk(GameState *g) {
    rules_input(g,KEY_START);
    rules_input(g,KEY_START);
    rules_input(g,KEY_START);
}
/* Isolate the stationary branch for the original focus and route tests.
   A watch now runs through the glass: the first A rolls the bird's spot,
   the glasses centre on it, and the second A opens the shutter. */
static void perched_input(GameState *g,unsigned keys) {
    if(g->phase==TITLE && (keys==KEY_START || keys==KEY_A)) {
        begin_walk(g);rules_input(g,KEY_A);rules_input(g,KEY_START);
        return;
    }
    if(g->phase==PLAY && keys==KEY_A) {
        g->random_state=0;
        g->flock_ticks=0;              /* no bonus flock in the harness */
        rules_input(g,KEY_A);          /* PLAY -> PAN, the spot rolls */
        g->camera_x=g->bird_x;         /* centre the glasses */
        g->camera_y=g->bird_y;
        rules_input(g,KEY_A);          /* PAN -> watch */
        return;
    }
    if(g->phase==PAN && keys==KEY_A) {
        g->camera_x=g->bird_x;
        g->camera_y=g->bird_y;
        rules_input(g,KEY_A);
        return;
    }
    rules_input(g,keys);
}
static void focus_hit(GameState *g) {
    for(unsigned shot=0;shot<2 && g->phase==FOCUS;shot++) {
        unsigned pos=rules_gold_start(g), limit=FOCUS_PERIOD*FOCUS_MAX*2;
        while(g->phase==FOCUS && g->focus_pos!=pos && limit--) rules_tick(g,0);
        if(g->phase==FOCUS) perched_input(g,KEY_A);
    }
    if(g->phase==HAPPY) for(unsigned tick=0;tick<HAPPY_TICKS;tick++) rules_tick(g,0);
}
static void observe(GameState *g,unsigned id) {
    g->habitat=id/3;g->selection=id%3;perched_input(g,KEY_A);focus_hit(g);
}
static void press_at(GameState *g,unsigned pos) {
    g->focus_pos=pos;
    perched_input(g,KEY_A);
}
#include "campaign_test.h"
static int tracking_failures(void) {
    GameState g;
    rules_init(&g);perched_input(&g,KEY_START);
    g.habitat=1;g.selection=1;
    perched_input(&g,KEY_A);press_at(&g,0);
    press_at(&g,rules_focus_start(&g));
    CHECK(g.message==MSG_TRACK && g.focus_stage==1 && g.follow_left==84 && g.focus_misses==1);
    CHECK(g.energy==9 && g.score==0 && g.location==0 && g.alert==0 && !g.seen);
    press_at(&g,0);press_at(&g,0);
    CHECK(g.phase==PLAY && g.message==MSG_FLED && g.energy==8 && g.focus_misses==3);
    CHECK(g.follow_left==0 && g.focus_stage==0 && !g.observations && !g.stamps);

    perched_input(&g,KEY_A);press_at(&g,rules_focus_start(&g));
    perched_input(&g,KEY_B);
    CHECK(g.phase==PLAY && g.message==MSG_ESCAPE && g.energy==7);
    CHECK(!g.follow_left && !g.focus_stage && !g.stamps && !g.observations);

    perched_input(&g,KEY_A);press_at(&g,rules_focus_start(&g));
    for(unsigned step=84;step;step--) {
        unsigned old_pos=g.focus_pos;
        for(unsigned frame=1;frame<FOCUS_PERIOD;frame++) {
            CHECK(!rules_tick(&g,0) && g.follow_left==step && g.focus_pos==old_pos);
        }
        CHECK(rules_tick(&g,0) && g.follow_left==step-1);
        if(step>1) CHECK(g.phase==FOCUS && g.focus_stage==1 && g.focus_pos!=old_pos);
    }
    printf("DBG phase=%u msg=%u energy=%u stage=%u follow=%u\n",g.phase,g.message,g.energy,g.focus_stage,g.follow_left); CHECK(g.phase==PLAY && g.message==MSG_ESCAPE && g.energy==6 && !g.focus_stage);
    CHECK(!g.seen && !g.alert && !g.score && !g.location && !g.observations && !g.stamps);
    rules_tick(&g,0);CHECK(g.energy==6);

    perched_input(&g,KEY_A);press_at(&g,rules_focus_start(&g));
    for(unsigned tick=0;tick<83*FOCUS_PERIOD;tick++) rules_tick(&g,0);
    CHECK(g.phase==FOCUS && g.follow_left==1);
    press_at(&g,rules_gold_start(&g)+1);
    CHECK(g.phase==HAPPY && g.message==MSG_STAMP && g.stamps==1 && g.energy==3);
    CHECK(!g.focus_stage && !g.follow_left && g.score==8 && g.observations==1);
    return 0;
}
static int assignment_limits(void) {
    GameState g;
    for(unsigned sample=0;sample<7;sample++) {
        rules_init(&g);perched_input(&g,KEY_START);
        if(sample==6) perched_input(&g,KEY_B); /* Same species on the wrong day. */
        g.habitat=1;g.selection=1;
        perched_input(&g,KEY_A);
        if(sample==4) press_at(&g,0);
        press_at(&g,rules_gold_start(&g));
        if(sample==5) press_at(&g,0);
        unsigned gold=rules_gold_start(&g), positions[]={gold-1,gold,gold+1,gold+2,gold,gold,gold};
        press_at(&g,positions[sample]);
        unsigned stamped=(sample==1 || sample==2);
        CHECK(g.phase==HAPPY && g.energy==6 && g.observations==1 && g.seen==16);
        CHECK(g.stamps==stamped && g.message==(stamped?MSG_STAMP:MSG_NEW));
        CHECK(g.score==(sample==6?7u:8u));
    }
    return 0;
}
static int random_encounters(void) {
    GameState g;
    unsigned flights=0;
    rules_init(&g);
    perched_input(&g,KEY_START);
    for(unsigned i=0;i<256;i++) {
        g.flock_ticks=0;
        rules_input(&g,KEY_A);            /* PLAY -> PAN, the spot rolls */
        g.camera_x=g.bird_x;
        g.camera_y=g.bird_y;
        rules_input(&g,KEY_A);            /* PAN -> watch */
        flights+=g.phase==FRAMING;
        rules_input(&g,KEY_B);
        CHECK(g.phase==PLAY && g.energy==9 && !g.observations);
    }
    CHECK(flights>96 && flights<160);
    while(g.phase!=FRAMING) {
        if(g.phase==FOCUS) rules_input(&g,KEY_B);
        g.flock_ticks=0;
        rules_input(&g,KEY_A);            /* PLAY -> PAN */
        g.camera_x=g.bird_x;
        g.camera_y=g.bird_y;
        rules_input(&g,KEY_A);            /* PAN -> watch */
    }
    g.camera_x=g.bird_x+40;g.camera_y=g.bird_y; /* deliberately off the frame */
    rules_input(&g,KEY_A);CHECK(g.phase==FRAMING && g.focus_misses==1);
    int x=g.camera_x,bx=g.bird_x,by=g.bird_y;
    for(unsigned i=0;i<12;i++) rules_tick(&g,KEY_RIGHT);
    CHECK(g.camera_x>x && (g.bird_x!=bx || g.bird_y!=by)); /* the flyer drifts */
    for(unsigned i=0;i<240 && !rules_framed(&g);i++) {
        unsigned direction=0;
        if(g.bird_x-g.camera_x>4) direction|=KEY_RIGHT;
        if(g.bird_x-g.camera_x< -4) direction|=KEY_LEFT;
        if(g.bird_y-g.camera_y>3) direction|=KEY_DOWN;
        if(g.bird_y-g.camera_y< -3) direction|=KEY_UP;
        rules_tick(&g,direction);
    }
    CHECK(rules_framed(&g) && !rules_focus_blur(&g));rules_input(&g,KEY_A);
    CHECK(g.phase==FOCUS && g.airborne && g.score==0 && g.energy==9);
    int lock_dx=g.bird_x-g.camera_x,lock_dy=g.bird_y-g.camera_y;
    for(unsigned i=0;i<1200;i++) {
        rules_tick(&g,0);
        CHECK(g.bird_x>=48 && g.bird_x<=192 && g.bird_y>=24 && g.bird_y<=82);
        CHECK(g.bird_x-g.camera_x==lock_dx && g.bird_y-g.camera_y==lock_dy);
        if (g.camera_x>g.bird_x+16 || g.camera_x<g.bird_x-16 ||
            g.camera_y>g.bird_y+12 || g.camera_y<g.bird_y-12) {
            return __LINE__;
        }
    }
    press_at(&g,rules_focus_start(&g));
    CHECK(g.phase==HAPPY && !g.airborne && g.energy==8 && g.observations==1);
    return 0;
}
int game_rules_selftest(void) {
    int gift_result=gift_tests(); if(gift_result) return gift_result;
    int map_result=campaign_tests();
    if(map_result) return map_result;
    int random_result=random_encounters();
    if(random_result) return random_result;
    GameState g;
    int failure=tracking_failures();
    if(failure) return failure;
    failure=assignment_limits();
    if(failure) return failure;
    CHECK(same(birds[0].name,"EUROPEAN ROBIN"));
    CHECK(same(birds[1].scientific,"PYCNONOTUS SINENSIS"));
    CHECK(same(birds[5].scientific,"NYCTICORAX NYCTICORAX") && birds[5].preferred==2);
    rules_init(&g);
    CHECK(g.magic==0x46454154 && g.phase==TITLE && g.day==1 && g.energy==9);
    CHECK(g.location==0 && g.alert==0 && !g.stamps && !g.focus_stage && !g.follow_left);
    perched_input(&g,KEY_A);CHECK(g.phase==PLAY);
    perched_input(&g,KEY_LEFT);CHECK(g.habitat==2 && g.energy==9 && g.location==0);
    perched_input(&g,KEY_RIGHT);perched_input(&g,KEY_UP);CHECK(g.selection==2);
    perched_input(&g,KEY_DOWN);CHECK(g.selection==0 && rules_cost(&g)==1);
    perched_input(&g,KEY_A);CHECK(g.phase==FOCUS && g.energy==9 && g.seen==0);
    perched_input(&g,KEY_RIGHT);perched_input(&g,KEY_SELECT);
    CHECK(g.phase==FOCUS && g.habitat==0);
    g.focus_pos=rules_focus_start(&g);perched_input(&g,KEY_A);
    CHECK(g.phase==5 && g.energy==8 && g.seen==1 && g.score==6);
    perched_input(&g,KEY_A|KEY_B|KEY_RIGHT|KEY_SELECT);
    CHECK(g.phase==5 && g.energy==8 && g.day==1 && g.habitat==0 && g.seen==1);
    for(unsigned i=0;i<71;i++) rules_tick(&g,0);
    CHECK(g.phase==5);rules_tick(&g,0);
    CHECK(g.phase==PLAY && g.energy==8 && g.seen==1 && g.score==6 && g.alert==1);
    perched_input(&g,KEY_A);CHECK(g.message==MSG_SEEN && g.energy==8 && g.alert==1 && rules_cost(&g)==0);
    perched_input(&g,KEY_DOWN);CHECK(rules_cost(&g)==3);
    perched_input(&g,KEY_RIGHT);CHECK(rules_cost(&g)==3 && g.energy==8);
    perched_input(&g,KEY_LEFT);CHECK(rules_cost(&g)==3 && g.alert==1);
    perched_input(&g,KEY_A);focus_hit(&g);CHECK(g.energy==5 && g.alert==2);
    g.selection=2;CHECK(rules_cost(&g)==5);
    perched_input(&g,KEY_A);CHECK(g.message==MSG_HIDDEN && g.energy==5 && g.alert==2);
    perched_input(&g,KEY_SELECT);CHECK(g.phase==JOURNAL);
    perched_input(&g,KEY_A);CHECK(g.energy==5 && g.phase==JOURNAL);
    perched_input(&g,KEY_SELECT);
    g.habitat=1;g.selection=0;CHECK(rules_cost(&g)==2);
    perched_input(&g,KEY_A);focus_hit(&g);CHECK(g.location==1 && g.alert==1 && g.energy==3);
    g.habitat=2;g.selection=1;g.energy=2;perched_input(&g,KEY_A);
    CHECK(g.phase==PLAY && g.message==MSG_TIRED && g.energy==2 && g.location==1 && g.alert==1);
    perched_input(&g,KEY_B);CHECK(g.day==2 && g.time==1 && g.energy==9 && g.location==1 && g.alert==0);
    perched_input(&g,KEY_B);CHECK(g.day==3 && g.time==2);
    perched_input(&g,KEY_B);CHECK(g.phase==RESULTS);
    perched_input(&g,KEY_A);CHECK(g.phase==RESULTS);
    perched_input(&g,KEY_START);CHECK(g.phase==PLAY && g.energy==9 && g.location==0 && g.alert==0 && g.score==0);

    /* Three misses or cancelling after a miss cost exactly one; no record/travel. */
    g.habitat=1;g.selection=1;perched_input(&g,KEY_A);
    perched_input(&g,KEY_B);CHECK(g.phase==PLAY && g.energy==9 && g.location==0);
    perched_input(&g,KEY_A);perched_input(&g,KEY_A);
    CHECK(g.phase==FOCUS && g.focus_misses==1 && g.energy==9);
    perched_input(&g,KEY_B);CHECK(g.energy==8 && g.phase==PLAY && g.seen==0 && g.location==0);
    perched_input(&g,KEY_A);perched_input(&g,KEY_A);perched_input(&g,KEY_A);perched_input(&g,KEY_A);
    CHECK(g.phase==PLAY && g.message==MSG_FLED && g.energy==7 && g.seen==0 && g.location==0 && g.alert==0);

    /* Meter stays in bounds, bounces, and right edge is exclusive. */
    perched_input(&g,KEY_A);CHECK(g.phase==FOCUS);
    for(unsigned i=0;i<600;i++) {rules_tick(&g,0);CHECK(g.focus_pos<=60);}
    g.focus_pos=rules_focus_start(&g)+rules_focus_width(&g);perched_input(&g,KEY_A);
    CHECK(g.phase==FOCUS && g.focus_misses==1);
    g.focus_pos=rules_focus_start(&g)+rules_focus_width(&g)-1;perched_input(&g,KEY_A);
    CHECK(g.phase==FOCUS && g.energy==7 && g.observations==0);
    g.focus_pos=rules_focus_start(&g);perched_input(&g,KEY_A);
    CHECK(g.phase==HAPPY);for(unsigned tick=0;tick<HAPPY_TICKS;tick++) rules_tick(&g,0);
    CHECK(g.phase==PLAY && (g.seen&(1u<<4)) && g.energy==4);
    {unsigned t=g.focus_ticks;CHECK(!rules_tick(&g,0) && g.focus_ticks==t);}

    /* Route that balances both travel and alert. Successful focus on every bird. */
    perched_input(&g,KEY_START);
    CHECK(rules_subject(&g)==4);
    observe(&g,0);observe(&g,4);observe(&g,8);CHECK(g.energy==1 && g.stamps==1);
    g.habitat=1;g.selection=1;perched_input(&g,KEY_A);
    CHECK(g.message==MSG_SEEN && g.stamps==1 && g.energy==1 && g.observations==3);
    perched_input(&g,KEY_B);
    CHECK(rules_subject(&g)==3);
    observe(&g,6);observe(&g,1);observe(&g,3);observe(&g,7);CHECK(g.energy==0 && g.stamps==3);
    perched_input(&g,KEY_B);
    CHECK(rules_subject(&g)==2);
    observe(&g,2);observe(&g,5);
    CHECK(g.seen==511 && g.observations==9 && g.energy==1 && g.phase==RESULTS && g.score==76 && g.stamps==7);
    CHECK(rules_count(511)==9 && rules_count(0)==0);
    /* Every species: clear exactly in the green range, symmetric blur outside. */
    for(unsigned id=0;id<9;id++) for(unsigned stage=0;stage<(birds[id].cost==1?1u:2u);stage++) {
        g.habitat=id/3;g.selection=id%3;
        g.focus_stage=stage;
        unsigned lo=rules_focus_start(&g),hi=lo+rules_focus_width(&g)-1;
        unsigned seed=id*7+g.day*3;
        CHECK(lo==(stage?40+seed%9:(birds[id].cost==1?18+seed%19:12+seed%8)));
        CHECK(hi-lo+1==(stage?(birds[id].cost==2?8u:6u):(birds[id].cost==1?18u:(birds[id].cost==2?12u:8u))));
        CHECK(rules_gold_start(&g)==lo+(hi-lo-1)/2);
        for(unsigned pos=lo;pos<=hi;pos++) {g.focus_pos=pos;CHECK(rules_focus_blur(&g)==0);}
        unsigned previous=0;
        for(unsigned distance=1;distance<=12;distance++) {
            g.focus_pos=lo-distance;unsigned blur=rules_focus_blur(&g);
            CHECK(blur>=previous && blur>=1 && blur<=5);previous=blur;
            g.focus_pos=hi+distance;CHECK(rules_focus_blur(&g)==blur);
        }
    }
    perched_input(&g,KEY_START);perched_input(&g,KEY_A);
    g.focus_pos=rules_focus_start(&g);perched_input(&g,KEY_A);
    CHECK(g.phase==HAPPY);perched_input(&g,KEY_START);
    CHECK(g.phase==PLAY && g.focus_ticks==0 && g.score==0 && !g.stamps);
    return 0;
}
#ifndef GAME_RULES_KERNEL
int main(void) {
    int result=game_rules_selftest();
    if(result) {fprintf(stderr,"FAIL game_rules_test.c:%d\n",result);return 1;}
    puts("PASS: navigation, tracking, timeout, misses, cancel, focus boundaries, all nine birds, three stamps, score 76");
    return 0;
}
#endif
