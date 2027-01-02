#include "../src/game/rules.h"
#include "walk_upgrade.h"

int state_edges(void (*emit)(const char*,int)) {
    int failures=walk_upgrade_cases(emit);
#define VERIFY(id,cond) do { int pass=!!(cond);emit(id,pass);failures+=!pass; }while(0)
    GameState g;
    /* Tracking and focusing ignore Start; the trip confirmation is tested below. */
    unsigned phases[]={FRAMING,FOCUS};
    int ok=1;
    for(unsigned i=0;i<2;i++) {
        rules_init(&g);g.phase=phases[i];g.score=19;g.day=2;g.seen=17;g.energy=3;
        rules_input(&g,KEY_START);
        ok &= g.phase==phases[i] && g.score==19 && g.day==2 && g.seen==17 && g.energy==3;
    }
    VERIFY("STATE-01",ok);
    rules_init(&g);g.phase=PLAY;g.flock_ticks=15;g.badge_banner_ticks=90;g.sad_ticks=31;
    rules_input(&g,KEY_R);g.save_request=0;
    for(unsigned t=0;t<120;t++) rules_tick(&g,0);
    rules_input(&g,KEY_B);
    VERIFY("STATE-02",g.phase==PLAY && g.flock_ticks==15 && g.badge_banner_ticks==90 && g.sad_ticks==31);
    rules_init(&g);g.phase=SEAWATCH;g.region=g.map_book=g.trip_region=SEA_MAP;g.sea_clock=501;
    g.sea_day=2;g.sea_count=7;g.score=62;
    rules_input(&g,KEY_R);g.save_request=0;rules_tick(&g,0);
    for(unsigned i=0;i<3;i++)rules_input(&g,KEY_DOWN);
    rules_input(&g,KEY_A);
    ok=g.phase==WARDROBE;
    rules_input(&g,KEY_A);
    ok &= g.phase==PAUSE;
    rules_input(&g,KEY_B);
    VERIFY("STATE-03",ok && g.phase==SEAWATCH && g.sea_clock==501 && g.sea_day==2 && g.sea_count==7 && g.score==62);
    unsigned distinct=0;
    for(unsigned seed=0;seed<32;seed++){
        rules_init(&g);g.phase=SEAWATCH;g.region=SEA_MAP;g.sea_day=1;g.random_state=seed;
        for(unsigned i=0;i<SEA_FLOCK;i++)g.flock[i].state=SEA_GONE;
        unsigned sides=0;
        for(unsigned i=0;i<899;i++) {
            rules_tick(&g,0);
            for(unsigned j=0;j<SEA_FLOCK;j++) if(g.flock[j].state==SEA_MARK)
                sides|=(int32_t)g.flock[j].speed>0?1u:2u;
        }
        distinct+=(sides==3);
    }
    VERIFY("STATE-04",distinct>=28);
    rules_init(&g);g.phase=PLAY;g.assist=1;g.region=g.map_book=g.trip_region=9;
    g.score=15;g.seen=7;g.region_seen[9]=7;
    unsigned code[]={64,64,128,128,32,32,16,16,1,1,2,2};
    for(unsigned i=0;i<12;i++)rules_input(&g,code[i]);
    VERIFY("STATE-05",!g.assist && g.map_book==0 && g.region==0 && g.seen==0 &&
           g.score==0 && g.region_seen[9]==7 && g.region_seen[0]==0);
    /* No jump from an out-of-map spawn into the smaller movement box. */
    ok=1;
    unsigned outside=0;
    for(unsigned seed=0;seed<512;seed++) {
        rules_init(&g);g.phase=PLAY;g.random_state=seed*7919u;
        rules_input(&g,KEY_A);
        int x=g.bird_x,y=g.bird_y;
        ok &= g.phase==PAN && x>=-96 && x<=96 && y>=-40 && y<=40;
        outside+=x>80 || x< -80;
        for(unsigned i=0;i<6;i++) rules_tick(&g,0);
        ok &= g.bird_x-x>=-3 && g.bird_x-x<=4 && g.bird_y-y>=-3 && g.bird_y-y<=4;
    }
    VERIFY("STATE-06",ok && outside>0);
    rules_init(&g);g.phase=FOCUS;g.focus_pos=rules_focus_start(&g);
    rules_input(&g,KEY_A);
    VERIFY("STATE-07",g.phase==HAPPY && g.badge_ping==1 && g.earned_badges &&
        (g.sound_queue[0]&255u)==FX_BADGE && !g.sound_queue[1] && !g.sound_queue[2] && !g.sound_queue[3]);
    rules_init(&g);g.region=g.map_book=SEA_MAP;g.phase=NPC_DIALOG;g.guide_step=2;
    rules_input(&g,KEY_RIGHT);rules_input(&g,KEY_A);rules_input(&g,KEY_LEFT);
    ok=g.guide_step==2 && g.reply==1 && g.branch==1;
    rules_input(&g,KEY_START);
    ok &= g.phase==SEAWATCH && g.sea_route==1;
    rules_init(&g);g.region=g.map_book=SEA_MAP;g.phase=NPC_DIALOG;g.guide_step=2;
    rules_input(&g,KEY_RIGHT);rules_input(&g,KEY_B);
    ok &= g.phase==OVERWORLD && !g.reply && !g.sea_route;
    g.phase=NPC_DIALOG;g.guide_step=2;rules_input(&g,KEY_RIGHT);rules_input(&g,KEY_START);
    VERIFY("STATE-08",ok && g.phase==SEAWATCH && g.sea_route==1);
    unsigned restart_phases[]={PLAY,HAPPY,SEAWATCH};
    ok=1;
    for(unsigned i=0;i<3;i++) {
        rules_init(&g);g.phase=restart_phases[i];g.score=24;g.energy=3;
        if(i==2)g.region=g.map_book=SEA_MAP;
        g.day=2;g.time=1;g.seen=5;g.region_seen[g.region]=17;g.stamps=1;
        g.sea_clock=320;g.sea_day=2;g.sea_count=4;g.focus_ticks=21;g.badge_banner_ticks=7;
        rules_input(&g,KEY_START);
        ok &= g.phase==RESTART_CONFIRM;
        for(unsigned n=0;n<90;n++)rules_tick(&g,0);
        rules_input(&g,KEY_START);ok &= g.phase==RESTART_CONFIRM;
        rules_input(&g,KEY_B);
        ok &= g.phase==restart_phases[i] && g.score==24 && g.energy==3 && g.seen==5 &&
              g.sea_clock==320 && g.sea_count==4 && g.focus_ticks==21 && g.stamps==1 && g.badge_banner_ticks==7;
        rules_input(&g,KEY_START);rules_input(&g,KEY_A);
        ok &= g.phase==(i==2?SEAWATCH:PLAY) && !g.score && !g.seen && g.energy==9 && !g.stamps &&
              g.region_seen[g.region]==17 && (i!=2 || (!g.sea_clock && g.sea_day==1 && !g.sea_count));
    }
    VERIFY("UPGRADE-01",ok);
    ok=1;
    for(unsigned n=0;n<8;n++) {
        rules_init(&g);g.region=g.map_book=SEA_MAP;g.phase=SEAWATCH;g.sea_day=1;
        for(unsigned j=0;j<3;j++) {
            g.sea_count=(n>>j)&1u ? 3u:0u;
            if(j==1){g.sea_clock=899;rules_tick(&g,0);}else rules_input(&g,KEY_B);
        }
        ok &= g.phase==RESULTS && !!g.sea_gift==(rules_count(n)>=2) && !!(g.badges&(1u<<16))==(n==7)
              && !!(g.cleared_mask&(1u<<SEA_MAP))==(n==7);
        rules_input(&g,KEY_B);g.map_x=world_spawn_x(SEA_MAP);g.map_y=world_spawn_y(SEA_MAP);
        rules_input(&g,KEY_A);for(unsigned t=0;t<7;t++)rules_input(&g,KEY_A);
        ok &= g.phase==SEAWATCH && !!g.sea_gift==(rules_count(n)>=2);
    }
    VERIFY("UPGRADE-02",ok);
    static const unsigned north[2][3]={{0,3,5},{4,1,2}};
    ok=1;
    for(unsigned i=0;i<2;i++) {
        rules_init(&g);g.region=g.map_book=9+i;
        for(unsigned day=1;day<=3;day++) {
            g.day=day; g.time=day-1;
            ok &= rules_subject(&g)==north[i][day-1];
        }
        g.day=1;g.time=0;g.phase=FOCUS;g.focus_stage=1;
        g.habitat=i;g.selection=i;g.focus_pos=rules_gold_start(&g);
        rules_input(&g,KEY_A);
        ok &= g.stamps==1 && g.flight_guard==!i && g.score==(i?12u:6u);
    }
    VERIFY("UPGRADE-03",ok);
    rules_init(&g);g.phase=PAUSE;g.menu_screen=2;g.save_slots[0]=1;
    rules_input(&g,KEY_A);
    ok=g.menu_screen==MENU_IMPORT && !g.save_request;
    rules_input(&g,KEY_B);ok &= g.menu_screen==2 && !g.save_request;
    rules_input(&g,KEY_A);rules_input(&g,KEY_A);
    VERIFY("UPGRADE-04",ok && g.save_request==(5u<<8));
    return failures;
}
