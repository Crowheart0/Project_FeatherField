#include <stdio.h>
#include "../src/game/rules.h"
#include "../src/game/field_activity.h"
#define CHECK(x) do {if(!(x)){fprintf(stderr,"FAIL line %u: %s\n",__LINE__,#x);return 1;}}while(0)
static void setup(GameState *g,unsigned slot) {
    rules_init(g);g->phase=PLAY;g->habitat=slot/3;g->selection=slot%3;g->random_state=0;
}
static void find(GameState *g) {
    rules_input(g,KEY_A);g->camera_x=g->bird_x-20;g->camera_y=g->bird_y+6;
}
int main(void) {
    GameState g;
    setup(&g,4);find(&g);
    CHECK(g.phase==PAN);
    rules_input(&g,KEY_START);
    CHECK(g.phase==FOCUS && g.focus_stage==2 && g.focus_pos<rules_focus_start(&g));
    CHECK(rules_cost(&g)==4 && rules_focus_width(&g)==6 && !g.observations && g.energy==9);
    g.focus_pos=rules_gold_start(&g);rules_input(&g,KEY_A);
    CHECK(g.phase==HAPPY && g.observations==1 && g.energy==5 && g.seen==16);
    CHECK(g.bird_x-g.camera_x==20 && g.bird_y-g.camera_y==-6);
    rules_input(&g,KEY_A);CHECK(g.phase==HAPPY);
    for(unsigned i=0;i<12;i++)rules_tick(&g,0);
    rules_input(&g,KEY_A);CHECK(g.phase==PLAY);
    setup(&g,4);g.energy=3;find(&g);
    rules_input(&g,KEY_START);
    CHECK(g.phase==PAN && g.message==MSG_TIRED && g.energy==3);
    rules_input(&g,KEY_A);
    CHECK(g.phase==FOCUS && !g.focus_stage && rules_cost(&g)==3);
    g.focus_pos=rules_focus_start(&g);rules_input(&g,KEY_A);
    CHECK(g.phase==FOCUS && g.focus_stage==1 && !g.observations);
    setup(&g,4);find(&g);rules_input(&g,KEY_START);
    for(unsigned i=0;i<400 && g.phase==FOCUS;i++)rules_tick(&g,0);
    CHECK(g.phase==PLAY && g.energy==8 && !g.observations);
    setup(&g,4);find(&g);g.random_state=0x80000000u;
    rules_input(&g,KEY_START);
    CHECK(g.phase==FRAMING && g.airborne);
    g.camera_x=g.bird_x-5;g.camera_y=g.bird_y+2;
    int x=g.bird_x,y=g.bird_y;
    rules_input(&g,KEY_A);
    CHECK(g.phase==FOCUS && g.focus_stage==2 && g.bird_x==x && g.bird_y==y);
    for(unsigned i=0;i<12;i++)rules_tick(&g,0);
    CHECK(g.bird_x-g.camera_x==5 && g.bird_y-g.camera_y==-2);
    x=g.bird_x;y=g.bird_y;
    g.focus_pos=rules_focus_start(&g);rules_input(&g,KEY_A);
    CHECK(g.phase==HAPPY);
    CHECK(120+g.bird_x-g.camera_x==x && 56+g.bird_y-g.camera_y==y);
    setup(&g,0);g.phase=PAN;g.bird_x=80;g.bird_y=34;
    rules_input(&g,KEY_A);CHECK(g.phase==PAN); /* dark lens corner */
    setup(&g,4);g.region_seen[0]=16;find(&g); /* new day/local revisit */
    CHECK(field_familiar(&g));
    setup(&g,4);g.region=1;g.region_seen[0]=16;rules_input(&g,KEY_A);
    CHECK(!field_familiar(&g) && !g.camera_x && !g.camera_y);
    setup(&g,0);g.flock_ticks=96;
    rules_input(&g,KEY_A);
    CHECK(g.phase==PLAY && g.score==3 && !g.observations && !g.seen && !g.flock_ticks);
    rules_input(&g,KEY_A);CHECK(g.phase==PAN && g.score==3);
    puts("PASS: burst cost/timing/timeout, normal focus, lens gate, flight continuity and quick continue");
    return 0;
}
