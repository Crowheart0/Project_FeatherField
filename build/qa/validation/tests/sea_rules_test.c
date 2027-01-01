#include "../src/game/rules.h"
#include <stdio.h>
static unsigned failures;
#define EXPECT(ok,why) do { if(!(ok)){fprintf(stderr,"FAIL: %s\n",why);failures++;} } while(0)
static void init_sea(GameState *g,unsigned day,unsigned seed) {
    rules_init(g);g->phase=SEAWATCH;g->region=SEA_MAP;g->sea_day=day;g->random_state=seed;
    for(unsigned i=0;i<SEA_FLOCK;i++)g->flock[i].state=SEA_GONE;
}
static unsigned count_session(unsigned day,unsigned seed,unsigned counts[39]) {
    GameState g;init_sea(&g,day,seed);unsigned total=0;
    for(unsigned t=0;t<SEA_SESSION_TICKS-1;t++) {
        rules_tick(&g,0);
        for(unsigned i=0;i<SEA_FLOCK;i++)if(g.flock[i].state==SEA_MARK) {
            counts[g.flock[i].species]++;total++;g.flock[i].state=SEA_GONE;
        }
    }
    EXPECT(g.sea_clock==SEA_SESSION_TICKS-1,"sea timer counts every logical tick");
    rules_tick(&g,0);
    EXPECT(day==3?g.phase==RESULTS:g.sea_day==day+1,"session ends at exactly SEA_SESSION_TICKS");
    return total;
}
int main(void) {
    unsigned day[39]={0},night[39]={0},nday=0,nnight=0;
    for(unsigned seed=1;seed<=16;seed++) {
        nday+=count_session(1,seed,day);nnight+=count_session(3,seed,night);
    }
    EXPECT(nnight*2<nday,"night has less than half the daytime encounter rate");
    EXPECT((night[36]+night[38])*4>nnight*3,"night is predominantly Bonin and Bulwers petrels");
    EXPECT(night[37]>0 && night[37]*4<nnight,"streaked shearwaters occur less often at night");
    GameState g;init_sea(&g,1,42);
    g.flock[0].species=38;g.flock[0].state=SEA_MARK;g.flock[0].x=SEA_CENTER_X*16;g.flock[0].y=SEA_CENTER_Y;
    rules_input(&g,KEY_A);
    EXPECT(!g.atlas_seen,"recording species above 31 does not alias land atlas bits");
    EXPECT(g.region_seen[SEA_MAP]!=0,"sea record retains true collection bit");
    EXPECT(!(g.badges&(1u<<17)),"one sea bird cannot award the complete pelagic badge");
    g.region_seen[SEA_MAP]=511;g.flock[0].state=SEA_MARK;rules_input(&g,KEY_A);
    EXPECT(g.badges&(1u<<17),"all nine sea collection bits award pelagic badge");
    g.sea_pan=-999;g.scope=0;rules_input(&g,KEY_LEFT);
    EXPECT(SEA_CENTER_X+g.sea_pan-SEA_BINOC_R>=50,"panning preserves portrait gutter");
    printf("Sea rules: day %u, night %u; Bonin %u, Bulwers %u, streaked %u; %u failures.\n",
        nday,nnight,night[36],night[38],night[37],failures);
    return failures?1:0;
}
