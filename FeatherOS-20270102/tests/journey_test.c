/* A single new game: no assisted travel, injected saves, explicit seeds,
 * field assignments or direct writes to GameState. Drives the same public
 * input and tick functions as the ROM. Device-level scenarios run separately. */
#include "../src/game/rules.h"
#ifdef JOURNEY_NATIVE
#include <stdio.h>
#define NEED(x) do { if(!(x)){printf("line %d: %s map=%u phase=%u slot=%u seen=%x day=%u badges=%x\n",__LINE__,#x,g->region,g->phase,g->habitat*3+g->selection,g->seen,g->day,g->badges);return 0;} } while(0)
#else
#define NEED(x) do { if(!(x))return 0; } while(0)
#endif
static void tap(GameState *g,unsigned key) {
    rules_input(g,key);
    rules_tick(g,0);
    rules_tick(g,0);
}
static void repeat(GameState *g,unsigned key,unsigned n) {
    while(n--)tap(g,key);
}
/* Find a legal walk on the current map. Use the actual movement handler to
 * walk the path so a disconnected station or broken exit fails the journey. */
static int walk(GameState *g,unsigned x,unsigned y) {
    int prev[96],queue[96],path[96];
    const int step[]={-1,1,-16,16};
    const unsigned key[]={KEY_LEFT,KEY_RIGHT,KEY_UP,KEY_DOWN};
    int start=(int)(16*g->map_y+g->map_x),end=(int)(16*y+x);
    NEED(start>=0 && start<96 && end>=0 && end<96);
    for(int i=0;i<96;i++)prev[i]=-1;
    queue[0]=start;prev[start]=4;
    int n=1;
    for(int i=0;i<n;i++)for(int d=0;d<4;d++) {
        int next=queue[i]+step[d];
        if(next<0 || next>=96 || prev[next]!=-1 || !(next%16) ||
           !world_walkable(g->map_book,next%16,next/16))continue;
        prev[next]=d;queue[n++]=next;
    }
    NEED(prev[end]!=-1);
    n=0;
    while(end!=start) {path[n++]=prev[end];end-=step[prev[end]];}
    while(n)tap(g,key[path[--n]]);
    return 1;
}
static int photograph(GameState *g,unsigned slot,int must_fly) {
    NEED(g->phase==PLAY && !g->assist);
    for(unsigned i=0;i<3 && g->habitat!=slot/3;i++)tap(g,KEY_RIGHT);
    for(unsigned i=0;i<3 && g->selection!=slot%3;i++)tap(g,KEY_DOWN);
    NEED(g->habitat*3+g->selection==slot && !(g->seen&(1u<<slot)));
    for(unsigned t=0;t<100 && g->flock_ticks;t++)rules_tick(g,0);
    unsigned prior=g->observations;
    for(unsigned tries=0;tries<32;tries++) {
        tap(g,KEY_A);
        NEED(g->phase==PAN);
        for(unsigned n=0;n<32;n++) {
            int dx=g->bird_x-g->camera_x,dy=g->bird_y-g->camera_y;
            if(dx>6 || dx< -6)tap(g,dx<0?KEY_LEFT:KEY_RIGHT);
            else if(dy>4 || dy< -4)tap(g,dy<0?KEY_UP:KEY_DOWN);
            else break;
        }
        tap(g,KEY_A);
        if(g->phase==FRAMING) {
            NEED(rules_framed(g));tap(g,KEY_A);break;
        }
        NEED(g->phase==FOCUS);
        if(!must_fly)break;
        tap(g,KEY_B);
    }
    NEED(g->phase==FOCUS && (!must_fly || g->airborne));
    for(unsigned n=0;n<560 && g->phase==FOCUS;n++) {
        if(g->focus_pos==rules_gold_start(g))tap(g,KEY_A);
        else rules_tick(g,0);
    }
    NEED(g->phase==HAPPY && g->observations==prior+1 && (g->seen&(1u<<slot)) &&
         !g->focus_misses && g->energy<=DAY_ENERGY);
    for(unsigned n=0;n<HAPPY_TICKS && g->phase==HAPPY;n++)rules_tick(g,0);
    return g->phase==PLAY || g->phase==RESULTS;
}
static int land(GameState *g) {
    rules_init(g);
    repeat(g,KEY_DOWN,2);repeat(g,KEY_A,2);
    NEED(g->phase==ABOUT && g->about_gift);
    tap(g,KEY_B);repeat(g,KEY_UP,2);repeat(g,KEY_START,3);
    NEED(g->phase==OVERWORLD && g->tutorial_seen && !g->assist);
    NEED(walk(g,13,1));tap(g,KEY_A);
    NEED(g->tide_pass);tap(g,KEY_B);tap(g,KEY_A);
    for(unsigned m=0;m<12;m++) {
        NEED(g->phase==OVERWORLD && g->region==m && g->map_book==m && g->unlocked==m && !g->assist);
        tap(g,KEY_A);repeat(g,KEY_A,6);
        NEED(g->phase==PLAY && (g->guide_seen&(1u<<m)));
        if(!m) {
            static const unsigned route[]={0,4,8,6,1,3,7,2,5};
            for(unsigned i=0;i<9;i++) {
                if(i==3 || i==7)tap(g,KEY_B);
                NEED(photograph(g,route[i],0));
            }
            NEED(g->phase==RESULTS && g->stamps==7 && (g->badges&(1u<<15)));
        } else {
            /* Revisit for the remaining local entries, including conflicting
             * dusk-only requests. A restart resets trip resources only. */
            for(unsigned slot=0;slot<9;slot++) {
                if(slot) {tap(g,KEY_START);NEED(g->phase==RESTART_CONFIRM);tap(g,KEY_A);}
                repeat(g,KEY_B,birds[region_species(m,slot)].preferred);
                NEED(photograph(g,slot,m==11 && slot==5));
            }
        }
        NEED(g->region_seen[m]==511 && g->cleared_mask==((2u<<m)-1));
        if(g->phase==PLAY)tap(g,KEY_SELECT);
        tap(g,KEY_B);
        if(m==11) {
            NEED(g->phase==FINALE);
            for(unsigned i=0;i<FINALE_TICKS;i++)rules_tick(g,0);
        }
        NEED(g->phase==OVERWORLD && g->map_book==m);
        repeat(g,KEY_A,9);
        NEED(g->phase==REWARD_ANIM && g->reward_flags==((2u<<m)-1));
        tap(g,KEY_A);repeat(g,KEY_A,8);
        NEED(g->phase==PLAY && g->crew==((2u<<m)-1));
        tap(g,KEY_SELECT);tap(g,KEY_B);
        NEED(walk(g,14,world_exit_y(m)));
    }
    NEED(g->phase==WHARF_CONFIRM && g->boss_mask==0x924 && g->cleared_mask==4095 &&
         g->atlas_seen==0x3fffffffu && !g->atlas_high && !g->assist && g->crew==4095 &&
         g->reward_flags==4095 && g->guide_seen==4095 && g->badges==0xfff7);
    return 1;
}
static int sea(GameState *g) {
    tap(g,KEY_A);NEED(g->phase==SEA_PORT);tap(g,KEY_A);
    NEED(g->phase==OVERWORLD && g->region==SEA_MAP && rules_count(g->squad)==4);
    for(unsigned run=0;run<16;run++) {
        repeat(g,KEY_A,3);
        NEED(g->phase==NPC_DIALOG && g->guide_step==2);
        if(run)tap(g,KEY_RIGHT);
        repeat(g,KEY_A,3);
        if(run>2)tap(g,KEY_SELECT);
        repeat(g,KEY_A,2);
        NEED(g->phase==SEAWATCH && g->sea_route==!!run);
        for(unsigned t=0;t<3*SEA_SESSION_TICKS && g->phase==SEAWATCH;t++) {
            if(t%8==0)tap(g,KEY_A);
            else rules_tick(g,0);
        }
        NEED(g->phase==RESULTS && g->productive_legs==3 && g->sea_gift);
        tap(g,KEY_B);
        if(run>=2 && g->region_seen[SEA_MAP]==511)break;
    }
    NEED(g->badges==0x3ffff && g->cleared_mask==8191 && g->region_seen[12]==511 &&
         g->atlas_seen==0xffffffffu && g->atlas_high==127 && rules_atlas_count(g)==39 &&
         g->about_gift && g->sea_gift && g->reward_flags==4095 && !g->assist);
    for(unsigned i=0;i<39;i++)NEED(g->photo[i] && g->origin[i] && g->behavior[i]);
    return 1;
}
int journey_tests(void (*emit)(const char*,int)) {
    GameState g;
    int a=land(&g),b=a && sea(&g);
    emit("JOURNEY-01",a);emit("JOURNEY-02",b);
    return !a+!b;
}
#ifdef JOURNEY_NATIVE
static void show(const char *id,int ok){printf("%s %d\n",id,ok);}
int main(void){return journey_tests(show);}
#endif
