/* Independent kernel rule checks. Each case builds a fresh state. Staging a
 * map, seed, shutter position or prior record isolates a boundary; actions,
 * scoring, progression and award decisions always go through the game. */
#include "../src/game/rules.h"
#include "../src/game/field_activity.h"
#include "../src/game/reward.h"

#define REQUIRE(test) do { if (!(test)) return 0; } while (0)
#define BIT(n) (1u << (n))

static int equal_text(const char *a, const char *b) {
    while (*a && *a == *b) { a++; b++; }
    return *a == *b;
}
static void press(GameState *g, unsigned key, unsigned n) {
    while (n--) rules_input(g,key);
}
static void ticks(GameState *g, unsigned n) {
    while (n--) rules_tick(g,0);
}
static void at_guide(GameState *g, unsigned map) {
    rules_init(g);
    g->phase=OVERWORLD;
    g->region=g->map_book=map;
    g->map_x=world_spawn_x(map);
    g->map_y=world_spawn_y(map);
}
static void field(GameState *g, unsigned map) {
    at_guide(g,map);
    rules_input(g,KEY_A);
    rules_input(g,KEY_START);
}
static void select_slot(GameState *g, unsigned slot) {
    g->habitat=slot/3;
    g->selection=slot%3;
}
/* The two seeds choose a perched bird and a flying bird respectively.
 * Align the glasses, then use the usual lock and shutter handlers. */
static int focus(GameState *g, unsigned slot, unsigned fly) {
    REQUIRE(g->phase==PLAY);
    g->flock_ticks=0;
    select_slot(g,slot);
    g->random_state=fly?1000u:0u;
    rules_input(g,KEY_A);
    REQUIRE(g->phase==PAN);
    g->camera_x=g->bird_x;
    g->camera_y=g->bird_y;
    rules_input(g,KEY_A);
    REQUIRE(g->airborne==fly);
    if (fly) {
        REQUIRE(g->phase==FRAMING && rules_framed(g));
        rules_input(g,KEY_A);
    }
    return g->phase==FOCUS && !g->focus_stage && !g->focus_misses;
}
enum { GOLD_HIT, MISSED_ONCE, OFF_GOLD };
static int snap(GameState *g, unsigned slot, unsigned fly, unsigned aim) {
    unsigned before=g->observations;
    REQUIRE(focus(g,slot,fly));
    if (aim==MISSED_ONCE) {
        g->focus_pos=0;
        rules_input(g,KEY_A);
        REQUIRE(g->phase==FOCUS && g->focus_misses==1);
    }
    if (birds[region_species(g->region,slot)].cost>1) {
        g->focus_pos=rules_focus_start(g);
        rules_input(g,KEY_A);
        REQUIRE(g->phase==FOCUS && g->focus_stage==1 && g->observations==before);
    }
    unsigned center=rules_focus_start(g)+(rules_focus_width(g)-2)/2;
    g->focus_pos=aim==OFF_GOLD?center+2:center+1;
    REQUIRE(g->focus_pos<rules_focus_start(g)+rules_focus_width(g));
    rules_input(g,KEY_A);
    REQUIRE(g->phase==HAPPY && g->observations==before+1 && (g->seen&BIT(slot)));
    ticks(g,HAPPY_TICKS);
    return g->phase==PLAY || g->phase==RESULTS;
}
static void leave_field(GameState *g) {
    rules_input(g,KEY_SELECT);
    rules_input(g,KEY_B);
}

/* Independent survey oracle. Repeated species keep the same national ID. */
static const uint8_t expected[13][9]={
    {0,1,2,3,4,5,6,7,8},       {9,22,11,3,10,5,12,7,2},
    {12,1,2,3,13,14,6,4,27},   {15,1,23,3,16,5,18,7,17},
    {21,22,11,3,19,20,18,7,23},{21,22,23,3,10,5,6,7,26},
    {9,22,24,3,10,5,21,7,11},   {21,22,23,3,16,5,9,7,11},
    {9,22,24,3,4,5,21,7,26},   {12,22,28,3,10,27,6,13,25},
    {12,22,28,3,10,27,6,13,25},{12,22,2,3,13,29,6,4,25},
    {37,31,30,35,32,33,38,34,36}
};
static const uint8_t goals[12]={3,4,5,3,4,5,4,5,6,4,5,6};
static const uint8_t bosses[12]={9,9,5,9,9,2,9,9,8,9,9,5};
static int survey(unsigned map) {
    GameState g;
    field(&g,map);
    REQUIRE(campaign_goal(map)==goals[map] && campaign_boss_slot(map)==bosses[map]);
    unsigned national=0, local=0;
    /* Take the boss first so the exact species threshold still matters. */
    for (unsigned n=0;n<9;n++) {
        unsigned slot=(bosses[map]+n)%9, id=expected[map][slot];
        REQUIRE(region_species(map,slot)==id && !(national&BIT(id)));
        rules_input(&g,KEY_START);REQUIRE(g.phase==RESTART_CONFIRM);rules_input(&g,KEY_A);
        press(&g,KEY_B,birds[id].preferred);
        REQUIRE(snap(&g,slot,map==11 && slot==5,GOLD_HIT));
        national|=BIT(id);
        local|=BIT(slot);
        REQUIRE(g.region_seen[map]==local && g.atlas_seen==national);
        REQUIRE(rules_atlas_has(&g,id) && rules_atlas_count(&g)==n+1);
        REQUIRE(g.cleared_mask==(n+1>=goals[map]?BIT(map):0));
        REQUIRE(!!(g.badges&BIT(7))==(n==8));
    }
    return g.unlocked==(map==0?1u:0u);
}
static int difficulty(void) {
    static const uint8_t widths[]={12,11,10,11,10,9,10,9,8,9,8,7};
    GameState g;
    for (unsigned m=0;m<12;m++) {
        field(&g,m);
        REQUIRE(campaign_focus_width(&g,12)==widths[m]);
        REQUIRE(campaign_focus_width(&g,3)==3);
        REQUIRE(campaign_follow_time(&g)==(m<9?84u:100u));
        for (unsigned slot=0;slot<9;slot++) {
            select_slot(&g,slot);
            REQUIRE(campaign_boss_target(&g)==(slot==bosses[m]));
            REQUIRE(campaign_focus_width(&g,12)==widths[m]-(unsigned)(slot==bosses[m]));
            REQUIRE(rules_focus_width(&g)>=3);
        }
    }
    return 1;
}
static int boss(unsigned map, unsigned slot, unsigned steps) {
    GameState g;
    field(&g,map);
    g.region_seen[map]=511u^BIT(slot);
    g.flock_ticks=0;
    select_slot(&g,slot);
    /* Guizhou's boss is a dawn bird, the other three are dusk birds. */
    unsigned time=map==8?0u:2u;
    if (!time) rules_input(&g,KEY_B);
    rules_input(&g,KEY_A);
    REQUIRE(g.phase==PLAY && g.message==MSG_HIDDEN && !g.observations);
    rules_input(&g,KEY_START);REQUIRE(g.phase==RESTART_CONFIRM);rules_input(&g,KEY_A);
    press(&g,KEY_B,time);
    REQUIRE(focus(&g,slot,1));
    g.focus_pos=rules_focus_start(&g);
    rules_input(&g,KEY_A);
    REQUIRE(g.follow_left==steps && g.focus_stage==1);
    ticks(&g,4*steps-1);
    REQUIRE(g.phase==FOCUS && g.follow_left==1);
    rules_tick(&g,0);
    REQUIRE(g.phase==PLAY && g.message==MSG_ESCAPE && g.energy==8 && !g.boss_mask);
    REQUIRE(snap(&g,slot,1,MISSED_ONCE));
    REQUIRE(g.region_seen[map]==511 && !g.boss_mask && !g.cleared_mask);
    REQUIRE(!(g.badges&BIT(8+map/3)));
    rules_input(&g,KEY_START);REQUIRE(g.phase==RESTART_CONFIRM);rules_input(&g,KEY_A);
    press(&g,KEY_B,time);
    REQUIRE(focus(&g,slot,1));
    g.focus_pos=rules_focus_start(&g);
    rules_input(&g,KEY_A);
    /* All four boss follow-up windows are three cells wide. */
    REQUIRE(rules_focus_width(&g)==3);
    g.focus_pos=rules_focus_start(&g)+2;
    rules_input(&g,KEY_A);
    REQUIRE(g.phase==HAPPY && !g.boss_mask && !g.cleared_mask);
    ticks(&g,HAPPY_TICKS);
    if (map==11) {
        rules_input(&g,KEY_START);REQUIRE(g.phase==RESTART_CONFIRM);rules_input(&g,KEY_A);
        press(&g,KEY_B,time);
        REQUIRE(snap(&g,slot,0,GOLD_HIT) && !g.boss_mask && !g.cleared_mask);
    }
    rules_input(&g,KEY_START);REQUIRE(g.phase==RESTART_CONFIRM);rules_input(&g,KEY_A);
    press(&g,KEY_B,time);
    REQUIRE(snap(&g,slot,map==11,GOLD_HIT));
    return g.boss_mask==BIT(map) && g.cleared_mask==BIT(map) &&
           (g.badges&0xf00u)==BIT(8+map/3);
}
static int northern_revisit(void) {
    /* Both trips use normal energy, time restrictions and input transitions. */
    GameState g;field(&g,9);
    REQUIRE(!g.assist && snap(&g,0,0,GOLD_HIT) && g.flight_guard);
    REQUIRE(snap(&g,1,0,GOLD_HIT) && snap(&g,3,0,GOLD_HIT));
    rules_input(&g,KEY_B);
    REQUIRE(snap(&g,4,0,GOLD_HIT) && snap(&g,6,0,GOLD_HIT) && snap(&g,7,0,GOLD_HIT));
    rules_input(&g,KEY_B);
    REQUIRE(snap(&g,2,0,GOLD_HIT) && snap(&g,5,0,GOLD_HIT));
    rules_input(&g,KEY_B);
    REQUIRE(g.phase==RESULTS && g.seen==255 && g.region_seen[9]==255 && !(g.badges&BIT(7)));
    rules_input(&g,KEY_START);
    REQUIRE(g.phase==PLAY && !g.seen && g.region_seen[9]==255 && !g.flight_guard);
    press(&g,KEY_B,2);
    REQUIRE(snap(&g,8,0,GOLD_HIT) && g.region_seen[9]==511 && g.seen==256 && (g.earned_badges&BIT(7)));
    unsigned pings=g.badge_ping;
    rules_input(&g,KEY_B);rules_input(&g,KEY_START);press(&g,KEY_B,2);
    /* The tenth clean photo can earn STEADY HAND, so count LOCAL EXPERT separately. */
    REQUIRE(snap(&g,8,0,GOLD_HIT) && !(g.earned_badges&BIT(7)) && g.badge_ping==pings+1);
    REQUIRE(g.earned_badges==BIT(5));
    rules_input(&g,KEY_B);rules_input(&g,KEY_START);press(&g,KEY_B,2);
    return snap(&g,8,0,GOLD_HIT) && !g.earned_badges && g.badge_ping==pings+1;
}
static int actual_gain(void) {
    GameState g;
    for(unsigned map=3;map<=5;map++) {
        for(unsigned aim=GOLD_HIT;aim<=OFF_GOLD;aim++) {
            field(&g,map);
            REQUIRE(snap(&g,0,0,aim) && g.energy_earned==(aim==GOLD_HIT));
            REQUIRE(g.energy==8u+(aim==GOLD_HIT));
            REQUIRE(snap(&g,3,0,OFF_GOLD) && !g.energy_earned);
        }
    }
    field(&g,3);g.assist=1;
    return snap(&g,0,0,GOLD_HIT) && !g.energy_earned && g.energy==DAY_ENERGY;
}
static int tide(void) {
    GameState g;
    at_guide(&g,0);
    g.map_x=world_post_x(0);g.map_y=world_post_y(0);
    press(&g,KEY_A,2);
    REQUIRE(g.tide_pass==1 && !g.badges);
    g.map_x=world_spawn_x(0);g.map_y=world_spawn_y(0);
    rules_input(&g,KEY_A);rules_input(&g,KEY_START);
    REQUIRE(snap(&g,0,0,GOLD_HIT) && g.tide_pass && !(g.badges&BIT(15)));
    REQUIRE(focus(&g,3,0) && rules_cost(&g)==1);
    rules_input(&g,KEY_B);
    REQUIRE(g.tide_pass && g.energy==8 && !(g.badges&BIT(15)));
    REQUIRE(snap(&g,3,0,GOLD_HIT) && !g.tide_pass && g.energy==7);
    select_slot(&g,6);
    return rules_cost(&g)==2 && (g.badges&BIT(15));
}
static int evergreen(void) {
    GameState g;
    for (unsigned aim=GOLD_HIT;aim<=OFF_GOLD;aim++) {
        field(&g,3);
        select_slot(&g,4);
        REQUIRE(rules_cost(&g)==2 && snap(&g,4,0,aim));
        REQUIRE(g.energy==(aim==GOLD_HIT?8u:7u));
    }
    field(&g,4);
    return snap(&g,3,0,GOLD_HIT) && g.energy==9;
}
static int highlands(void) {
    GameState g;
    field(&g,6);
    REQUIRE(snap(&g,0,0,GOLD_HIT) && g.energy==8 && g.time_chain==1);
    select_slot(&g,1);
    REQUIRE(rules_cost(&g)==2);
    REQUIRE(snap(&g,3,0,GOLD_HIT) && g.energy==6 && !g.time_chain);
    REQUIRE(snap(&g,6,0,GOLD_HIT) && g.energy==4 && g.time_chain==1);
    REQUIRE(snap(&g,4,0,GOLD_HIT) && g.energy==3 && !g.time_chain);
    g.alert=2;
    return campaign_cost(&g,2)==3;
}
static int snow(void) {
    GameState g;
    field(&g,9);
    REQUIRE(snap(&g,0,1,MISSED_ONCE) && !g.flight_guard);
    REQUIRE(snap(&g,3,1,GOLD_HIT) && g.flight_guard);
    unsigned energy=g.energy;
    for (unsigned n=0;n<2;n++) {
        REQUIRE(focus(&g,1,0));
        g.focus_pos=rules_focus_start(&g);
        rules_input(&g,KEY_A);
        REQUIRE(g.follow_left==100);
        rules_input(&g,KEY_B);
        REQUIRE(!g.flight_guard && g.energy==energy-n);
        REQUIRE(g.message==(n?MSG_ESCAPE:MSG_COVERED));
    }
    return 1;
}

static int repeat_photo(void) {
    GameState g;
    field(&g,0);
    REQUIRE(snap(&g,3,0,GOLD_HIT));
    unsigned energy=g.energy, score=g.score, badges=g.badges, ping=g.badge_ping;
    REQUIRE(!rules_cost(&g));
    press(&g,KEY_A,3);
    REQUIRE(g.phase==PLAY && g.message==MSG_SEEN && g.observations==1);
    REQUIRE(g.energy==energy && g.score==score && g.badges==badges && g.badge_ping==ping);
    rules_input(&g,KEY_START);REQUIRE(g.phase==RESTART_CONFIRM);rules_input(&g,KEY_A);
    REQUIRE(!g.score && !g.seen && !g.observations && g.energy==9 && g.day==1);
    REQUIRE(snap(&g,3,0,GOLD_HIT));
    REQUIRE(g.earned_badges==0 && g.score==score && g.energy==energy && g.badge_ping==ping);
    leave_field(&g);
    g.unlocked=1;
    rules_input(&g,KEY_B);rules_input(&g,KEY_RIGHT);rules_input(&g,KEY_A);
    rules_input(&g,KEY_A);rules_input(&g,KEY_START);
    REQUIRE(g.region==1 && snap(&g,3,0,GOLD_HIT));
    return g.region_seen[0]==8 && g.region_seen[1]==8 && rules_atlas_count(&g)==1;
}
static int stamps(void) {
    GameState g;
    field(&g,0);
    REQUIRE(snap(&g,4,0,GOLD_HIT) && g.stamps==1);
    rules_input(&g,KEY_B);
    REQUIRE(snap(&g,3,0,GOLD_HIT) && g.stamps==3 && !(g.badges&BIT(13)));
    rules_input(&g,KEY_B);
    REQUIRE(snap(&g,2,0,MISSED_ONCE) && g.stamps==3 && !(g.badges&BIT(13)));
    rules_input(&g,KEY_START);REQUIRE(g.phase==RESTART_CONFIRM);rules_input(&g,KEY_A);
    REQUIRE(!g.stamps && snap(&g,4,0,GOLD_HIT));
    rules_input(&g,KEY_B);
    REQUIRE(snap(&g,3,0,GOLD_HIT) && !(g.badges&BIT(13)));
    rules_input(&g,KEY_B);
    return snap(&g,2,0,GOLD_HIT) && g.stamps==7 && (g.earned_badges&BIT(13));
}
static int golden_wing(void) {
    GameState g;
    field(&g,0);
    REQUIRE(snap(&g,0,0,GOLD_HIT) && !(g.badges&BIT(14)));
    REQUIRE(snap(&g,3,1,OFF_GOLD) && !(g.badges&BIT(14)));
    REQUIRE(snap(&g,6,1,MISSED_ONCE) && !(g.badges&BIT(14)));
    return snap(&g,1,1,GOLD_HIT) && (g.earned_badges&BIT(14));
}
static int counters(void) {
    GameState g;
    field(&g,0);
    for (unsigned n=1;n<=11;n++) {
        rules_input(&g,KEY_START);REQUIRE(g.phase==RESTART_CONFIRM);rules_input(&g,KEY_A);
        REQUIRE(snap(&g,0,n<=5,n==1?MISSED_ONCE:GOLD_HIT));
        REQUIRE(g.flight_count==(n<=5?n:5) && g.clean_count==n-1);
        REQUIRE(!!(g.badges&BIT(5))==(n==11) && !!(g.badges&BIT(6))==(n>=5));
    }
    return rules_atlas_count(&g)==1 && !(g.badges&BIT(1));
}
static int galliformes(void) {
    GameState g;
    unsigned mask=BIT(23)|BIT(24)|BIT(26)|BIT(28);
    REQUIRE(species_galliform_mask()==mask);
    /* A white-tailed eagle must not replace any of the four galliforms. */
    static const uint8_t stations[]={5,6,8,9},slots[]={2,2,8,2},ids[]={23,24,26,28};
    for (unsigned n=0;n<4;n++) {
        field(&g,stations[n]);
        g.atlas_seen=(mask^BIT(ids[n]))|BIT(25);
        REQUIRE(snap(&g,0,0,GOLD_HIT) && !(g.badges&BIT(4)));
        rules_input(&g,KEY_START);REQUIRE(g.phase==RESTART_CONFIRM);rules_input(&g,KEY_A);
        press(&g,KEY_B,n==2?0:2);
        REQUIRE(snap(&g,slots[n],0,GOLD_HIT) && (g.earned_badges&BIT(4)));
    }
    return 1;
}
static int banner(void) {
    GameState g;
    field(&g,0);
    REQUIRE(snap(&g,0,0,GOLD_HIT));
    REQUIRE(g.badges==1 && g.earned_badges==1 && !g.badge_banner_id && g.badge_ping==1);
    REQUIRE((g.sound_event&255u)==FX_BADGE && g.badge_banner_ticks==180-HAPPY_TICKS);
    ticks(&g,179-HAPPY_TICKS);
    REQUIRE(g.badge_banner_ticks==1 && rules_tick(&g,0) && !g.badge_banner_ticks);
    REQUIRE(snap(&g,3,1,GOLD_HIT) && g.badge_banner_id==14 && g.badge_ping==2);
    rules_input(&g,KEY_RIGHT);
    return !g.badge_banner_ticks && g.badges==(BIT(14)|1u);
}
static int badge_book(void) {
    static const char *const names[]={
        "FIRST FRAME","POCKET GUIDE","WIDE LENS","COMPLETE ATLAS","GALLIFORM CLUB",
        "STEADY HAND","WING TRACKER","LOCAL EXPERT","TIDELAND SEAL","EVERGREEN SEAL",
        "HIGHLAND SEAL","SNOWLAND SEAL","GRAND TOUR","STAMP ALBUM","GOLDEN WING",
        "TIDEWALKER","SEA LEGS","PELAGIC CLUB"
    };
    GameState g;
    at_guide(&g,0);
    rules_input(&g,KEY_START);
    REQUIRE(g.phase==ACHIEVEMENTS);
    for (unsigned i=0;i<18;i++) {
        REQUIRE(equal_text(campaign_badge_name(i),names[i]) && campaign_badge_goal(i)[0]);
        REQUIRE(!!campaign_badge_hidden(&g,i)==(i>=13 && i<=15));
        g.badges|=BIT(i);
        REQUIRE(!campaign_badge_hidden(&g,i));
    }
    for (unsigned i=0;i<5;i++) {
        REQUIRE(g.badge_page==i);
        rules_input(&g,KEY_RIGHT);
    }
    REQUIRE(!g.badge_page);
    rules_input(&g,KEY_LEFT);
    REQUIRE(g.badge_page==4);
    rules_input(&g,KEY_SELECT);
    return g.phase==OVERWORLD;
}
static int grand_tour(void) {
    GameState g;
    field(&g,0);
    g.cleared_mask=0x1ffeu; /* sea and every land map except the first */
    REQUIRE(snap(&g,0,0,GOLD_HIT) && snap(&g,3,0,GOLD_HIT));
    REQUIRE(!(g.badges&BIT(12)) && !g.unlocked);
    REQUIRE(snap(&g,6,0,GOLD_HIT));
    return g.cleared_mask==0x1fffu && g.unlocked==11 && (g.earned_badges&BIT(12));
}
static int atlas_pages(void) {
    GameState g;
    field(&g,0);
    rules_input(&g,KEY_SELECT);
    for (unsigned p=0;p<7;p++) {
        REQUIRE(g.phase==JOURNAL && g.atlas_page==p);
        rules_input(&g,KEY_A);
    }
    REQUIRE(g.atlas_page==0);
    rules_input(&g,KEY_LEFT);
    REQUIRE(g.atlas_page==6);
    rules_input(&g,KEY_SELECT);
    REQUIRE(g.phase==PLAY);
    leave_field(&g);
    REQUIRE(g.phase==OVERWORLD);
    press(&g,KEY_SELECT,2);
    return g.phase==OVERWORLD && !rules_atlas_has(&g,39) && !rules_atlas_has(&g,~0u);
}
static int atlas_words(void) {
    GameState g;
    for (unsigned n=0;n<9;n++) {
        rules_init(&g);
        unsigned id=expected[12][n];
        /* A bare province record no longer gilds an atlas entry. */
        g.region_seen[SEA_MAP]=BIT(n);
        REQUIRE(rules_atlas_count(&g)==0);
        if (id<32) g.atlas_seen=BIT(id); else g.atlas_high=BIT(id-32);
        for (unsigned i=0;i<39;i++) REQUIRE(!!rules_atlas_has(&g,i)==(i==id));
        REQUIRE(rules_atlas_count(&g)==1);
    }
    rules_init(&g);
    g.region_seen[0]=511;
    return !rules_atlas_count(&g);
}
static int code_toggle(void) {
    static const unsigned pages[]={TITLE,OVERWORLD,PLAY,ACHIEVEMENTS};
    static const uint8_t seq[]={KEY_UP,KEY_UP,KEY_DOWN,KEY_DOWN,KEY_LEFT,KEY_RIGHT,
                                KEY_LEFT,KEY_RIGHT,KEY_A,KEY_A,KEY_B,KEY_B};
    GameState g;
    for (unsigned p=0;p<4;p++) {
        at_guide(&g,0);g.phase=pages[p];
        g.cleared_mask=g.unlocked=g.badges=g.atlas_seen=g.region_seen[0]=1;
        for (unsigned pass=0;pass<2;pass++) {
            for (unsigned i=0;i<12;i++) {
                rules_tick(&g,0);
                rules_input(&g,seq[i]);
                REQUIRE(g.phase==pages[p] && g.assist==(pass^(i==11)));
                REQUIRE(g.cleared_mask==1 && g.unlocked==1 && g.badges==1 && g.atlas_seen==1);
                REQUIRE(!g.observations && g.energy==9 && g.day==1 && !g.boss_mask);
            }
            REQUIRE(!g.cheat_step && (g.sound_event&255u)==FX_FREE);
        }
    }
    return 1;
}
static int code_timeout(void) {
    GameState g;
    rules_init(&g);
    press(&g,KEY_UP,2);press(&g,KEY_DOWN,2);
    REQUIRE(g.cheat_step==4);
    ticks(&g,31);
    rules_input(&g,KEY_LEFT);
    REQUIRE(!g.assist && !g.cheat_step);
    rules_input(&g,KEY_UP);rules_input(&g,KEY_DOWN);
    REQUIRE(!g.cheat_step && !g.menu_row);
    rules_input(&g,KEY_A);
    return g.phase==WARDROBE && !g.assist;
}
static int free_play(void) {
    GameState g;
    field(&g,11);
    g.assist=1;g.energy=0;g.flock_ticks=0;
    select_slot(&g,5);
    REQUIRE(!rules_cost(&g));
    rules_input(&g,KEY_A);
    REQUIRE(g.message==MSG_HIDDEN && g.phase==PLAY);
    press(&g,KEY_B,2);
    g.energy=0;
    REQUIRE(focus(&g,5,1));
    g.focus_pos=0;
    press(&g,KEY_A,3);
    REQUIRE(g.phase==PLAY && !g.energy && !g.boss_mask && !g.observations);
    REQUIRE(snap(&g,5,0,GOLD_HIT));
    return !g.energy && !g.boss_mask && !g.cleared_mask && !g.unlocked;
}

static int daily_subjects(void) {
    GameState g;
    for (unsigned m=0;m<12;m++) {
        field(&g,m);
        for (unsigned day=1;day<=3;day++) {
            unsigned slot=rules_subject(&g);
            REQUIRE(slot<9 && g.day==day && g.time==day-1);
            REQUIRE(snap(&g,slot,0,GOLD_HIT));
            REQUIRE(g.stamps==BIT(day)-1 && g.message==MSG_STAMP);
            if (day<3) rules_input(&g,KEY_B);
        }
        REQUIRE(g.badges&BIT(13));
    }
    return 1;
}
static int briefing(void) {
    static const uint8_t leads[12][2]={
        {0,4},{0,4},{5,4},{0,4},{4,5},{2,0},{2,0},{2,4},{8,4},{5,0},{2,5},{5,8}
    };
    GameState g;
    for (unsigned m=0;m<12;m++) for (unsigned b=0;b<2;b++) {
        at_guide(&g,m);
        press(&g,KEY_A,3);
        REQUIRE(g.phase==NPC_DIALOG && g.guide_step==2 && !g.reply);
        if (b) rules_input(&g,KEY_RIGHT);
        REQUIRE(g.reply==b);
        rules_input(&g,KEY_A);
        REQUIRE(g.guide_step==3 && g.branch==b);
        rules_input(&g,KEY_LEFT);
        REQUIRE(g.guide_step==2 && g.reply==b);
        press(&g,KEY_A,4);
        REQUIRE(g.phase==PLAY && g.habitat*3+g.selection==leads[m][b]);
        REQUIRE(!g.guide_step && !g.reply && !g.branch && g.guide_seen==BIT(m));
        REQUIRE(!g.observations && !g.score && !g.seen);
    }
    return 1;
}
static int guide_cancel(void) {
    GameState g;
    at_guide(&g,0);
    press(&g,KEY_A,3);rules_input(&g,KEY_RIGHT);rules_input(&g,KEY_B);
    REQUIRE(g.phase==OVERWORLD && !g.guide_seen && !g.reply && !g.branch && !g.guide_step);
    rules_input(&g,KEY_A);rules_input(&g,KEY_START);
    REQUIRE(!g.guide_seen && snap(&g,0,0,GOLD_HIT));
    leave_field(&g);
    press(&g,KEY_A,3);rules_input(&g,KEY_RIGHT);press(&g,KEY_A,4);
    return g.phase==PLAY && g.habitat==1 && g.selection==1 && g.guide_seen==1 &&
           g.energy==8 && g.score==6 && g.observations==1 && g.seen==1;
}
static int outfit(void) {
    GameState g;
    rules_init(&g);rules_input(&g,KEY_A);
    REQUIRE(g.phase==WARDROBE);
    rules_input(&g,KEY_UP);
    REQUIRE(g.wardrobe_row==4);
    rules_input(&g,KEY_DOWN);
    for (unsigned row=0;row<5;row++) {
        REQUIRE(g.wardrobe_row==row);
        rules_input(&g,KEY_LEFT);
        rules_input(&g,KEY_DOWN);
    }
    REQUIRE(!g.wardrobe_row && g.gender==1 && g.hair==2 && g.hat==2 && g.shirt==3 && g.pants==3);
    rules_input(&g,KEY_B);
    REQUIRE(g.phase==TUTORIAL && !g.tutorial_seen);
    for (unsigned p=0;p<6;p++) {
        REQUIRE(g.phase==TUTORIAL && g.tutorial_page==p);
        rules_input(&g,KEY_A);
    }
    REQUIRE(g.phase==OVERWORLD && g.tutorial_seen);
    rules_input(&g,KEY_B);rules_input(&g,KEY_SELECT);
    REQUIRE(g.phase==WARDROBE && g.hair==2 && g.hat==2 && g.shirt==3 && g.pants==3);
    rules_input(&g,KEY_START);
    REQUIRE(g.phase==OVERWORLD);
    rules_input(&g,KEY_B);rules_input(&g,KEY_START);
    REQUIRE(g.phase==TUTORIAL && !g.tutorial_page);
    rules_input(&g,KEY_B);
    return g.phase==OVERWORLD;
}
static int unlocked_outfit(void) {
    GameState g;
    rules_init(&g);
    g.reward_flags=BIT(5)|BIT(10)|BIT(4);
    rules_input(&g,KEY_START);rules_input(&g,KEY_UP);
    REQUIRE(g.wardrobe_row==5);
    rules_input(&g,KEY_LEFT);
    REQUIRE(g.filter==FILTER_INK && !g.pin);
    rules_input(&g,KEY_LEFT);
    REQUIRE(g.filter==FILTER_MOON);
    g.reward_flags|=BIT(3)|BIT(9);
    rules_input(&g,KEY_RIGHT);
    REQUIRE(g.pin==PRIZE_PIN_TEA && g.filter==FILTER_MOON);
    rules_input(&g,KEY_RIGHT);
    REQUIRE(g.pin==PRIZE_PIN_SNOW);
    rules_input(&g,KEY_DOWN);rules_input(&g,KEY_RIGHT);
    REQUIRE(g.wardrobe_row==6 && g.filter==FILTER_INK);
    press(&g,KEY_UP,3);rules_input(&g,KEY_LEFT);
    return g.wardrobe_row==3 && g.shirt==4;
}
static int prize(unsigned m) {
    static const uint8_t pins[]={1,0,0,2,0,0,0,3,0,4,0,0};
    static const uint8_t filters[]={0,0,1,0,0,2,0,0,3,0,4,0};
    GameState g;
    at_guide(&g,m);
    g.cleared_mask=BIT(m);
    press(&g,KEY_A,8);
    REQUIRE(g.phase==NPC_DIALOG && g.guide_step==7 && !g.reward_flags);
    rules_input(&g,KEY_LEFT);
    REQUIRE(g.guide_step==6);
    rules_input(&g,KEY_B);
    REQUIRE(g.phase==OVERWORLD && !g.reward_flags && !g.crew);
    press(&g,KEY_A,9);
    REQUIRE(g.phase==REWARD_ANIM && g.focus_ticks==24 && (g.sound_event&255u)==FX_GIFT);
    REQUIRE(g.reward_flags==BIT(m) && !g.crew && g.pin==pins[m] && g.filter==filters[m]);
    REQUIRE(g.bonus_track==(BIT(m)&(BIT(6)|BIT(11))) && reward_shirt_unlocked(&g)==(m==4));
    REQUIRE(gift_slot_count(&g)==1 && gift_owned(&g,m));
    if (m==1) REQUIRE(equal_text(reward_line(m,4),"AND AT THE VERY END: Z, Z, X, X."));
    ticks(&g,48);
    REQUIRE(!g.focus_ticks && g.phase==REWARD_ANIM);
    rules_input(&g,KEY_B);
    REQUIRE(g.phase==OVERWORLD);
    press(&g,KEY_A,7);
    REQUIRE(g.phase==NPC_DIALOG && g.guide_step==6);
    rules_input(&g,KEY_B);
    REQUIRE(g.phase==PLAY && !g.crew);
    leave_field(&g);
    press(&g,KEY_A,8);
    REQUIRE(g.phase==PLAY && g.crew==BIT(m));
    leave_field(&g);
    press(&g,KEY_A,7);
    return g.phase==PLAY && g.crew==BIT(m) && g.reward_flags==BIT(m);
}
static int keepsakes(void) {
    GameState g;
    rules_init(&g);
    press(&g,KEY_DOWN,2);rules_input(&g,KEY_A);
    REQUIRE(g.phase==REWARD_ANIM && g.about_gift && !g.reward_flags && !g.atlas_seen);
    rules_input(&g,KEY_A);
    REQUIRE(g.phase==ABOUT);
    rules_input(&g,KEY_B);rules_input(&g,KEY_A);
    REQUIRE(g.phase==ABOUT && gift_slot_count(&g)==1);
    rules_input(&g,KEY_B);press(&g,KEY_UP,2);press(&g,KEY_START,3);
    REQUIRE(g.phase==OVERWORLD);
    g.sea_gift=1;g.reward_flags=BIT(2)|BIT(10);
    rules_input(&g,KEY_SELECT);rules_input(&g,KEY_START);
    REQUIRE(g.phase==GIFTS && g.menu_row==12 && gift_slot_count(&g)==4);
    static const uint8_t order[]={13,2,10,12};
    for (unsigned n=0;n<4;n++) {
        rules_input(&g,KEY_RIGHT);
        REQUIRE(g.menu_row==order[n]);
    }
    rules_input(&g,KEY_LEFT);
    REQUIRE(g.menu_row==10);
    rules_input(&g,KEY_R);
    REQUIRE(g.phase==JOURNAL);
    press(&g,KEY_B,2);rules_input(&g,KEY_LEFT);rules_input(&g,KEY_A);
    REQUIRE(g.phase==GIFTS);
    rules_input(&g,KEY_B);
    REQUIRE(g.phase==ROUTES);
    rules_input(&g,KEY_B);rules_input(&g,KEY_R);
    g.save_request=0;rules_tick(&g,0);
    press(&g,KEY_DOWN,4);rules_input(&g,KEY_A);
    REQUIRE(g.phase==GIFTS);
    rules_input(&g,KEY_B);
    return g.phase==PAUSE && g.menu_row==4;
}

static int sail(GameState *g, unsigned route) {
    at_guide(g,SEA_MAP);
    press(g,KEY_A,3);
    REQUIRE(g->phase==NPC_DIALOG && g->guide_step==2);
    if (route) rules_input(g,KEY_RIGHT);
    press(g,KEY_A,5);
    return g->phase==SEAWATCH && g->sea_day==1 && !g->sea_clock && g->sea_route==route;
}
static void bird_at(GameState *g, unsigned n, unsigned species, int x) {
    g->flock[n].species=species;g->flock[n].size=0;g->flock[n].speed=20;
    g->flock[n].x=16*x;g->flock[n].y=80;g->flock[n].state=SEA_MARK;
}
static void tally(GameState *g, unsigned species) {
    bird_at(g,0,species,120);
    rules_input(g,KEY_A);
}
static int embark(void) {
    GameState g;
    at_guide(&g,0);
    g.map_x=world_dock_x(0);g.map_y=world_dock_y(0);
    g.crew=BIT(1)|BIT(5)|BIT(7);
    press(&g,KEY_A,2);
    REQUIRE(g.phase==SEA_PORT && !g.map_book);
    g.crew|=BIT(9);rules_input(&g,KEY_A);
    REQUIRE(g.phase==OVERWORLD && g.region==SEA_MAP && g.map_book==SEA_MAP);
    rules_input(&g,KEY_A);rules_input(&g,KEY_B);
    REQUIRE(g.phase==OVERWORLD);
    g.map_x=13;g.map_y=world_exit_y(SEA_MAP);
    rules_input(&g,KEY_RIGHT);
    return g.phase==OVERWORLD && !g.map_book && !g.region && g.notice==MAP_NOTICE_ARRIVAL;
}
static int deck(void) {
    GameState g;
    static const uint8_t approach_x[]={7,5,9},step[]={KEY_RIGHT,KEY_LEFT,KEY_RIGHT};
    for (unsigned h=0;h<3;h++) {
        at_guide(&g,SEA_MAP);
        g.map_x=approach_x[h];
        g.map_y=world_perch_y(SEA_MAP,h);
        REQUIRE(world_walkable(SEA_MAP,g.map_x,g.map_y));
        rules_input(&g,step[h]);
        REQUIRE(g.map_x==world_perch_x(SEA_MAP,h) && !g.encounter && !g.flush_ticks);
        /* A stale shore encounter in a restored state must also be harmless. */
        g.encounter=h+1;g.wild_slot=h*3;
        rules_input(&g,KEY_A);
        REQUIRE((g.phase==OVERWORLD || g.phase==TUTORIAL || g.phase==NPC_DIALOG ||
                 g.phase==SEAWATCH) && !g.observations && !g.seen);
    }
    return 1;
}
static int sea_time(void) {
    GameState g;
    REQUIRE(sail(&g,1));
    for (unsigned day=1;day<=3;day++) {
        REQUIRE(g.sea_day==day && !g.sea_clock && !g.sea_count && !g.sea_event);
        REQUIRE(g.sea_spawn==(day==3?180u:24u));
        for (unsigned n=0;n<SEA_FLOCK;n++) REQUIRE(g.flock[n].state==SEA_GONE);
        ticks(&g,899);
        REQUIRE(g.sea_clock==899 && g.phase==SEAWATCH && !(g.badges&BIT(16)));
        REQUIRE(g.gift_ping==(day==3) && g.sea_gift==(day==3));
        tally(&g,37);
        rules_tick(&g,0);
    }
    REQUIRE(g.phase==RESULTS && g.sea_day==4 && g.cleared_mask==BIT(12));
    REQUIRE(g.badges==(BIT(16)|1u) && g.badge_ping==2 && !g.finale_ticks && g.gift_ping==1);
    rules_input(&g,KEY_START);
    press(&g,KEY_B,3);
    return g.phase==RESULTS && g.badge_ping==2 && g.gift_ping==1;
}
static int sea_best(void) {
    GameState g;
    REQUIRE(sail(&g,1));
    tally(&g,37);tally(&g,37);
    rules_input(&g,KEY_B);
    REQUIRE(g.sea_best==2 && !g.sea_count && !g.sea_gift && !g.sea_mark_ticks);
    tally(&g,37);tally(&g,37);tally(&g,37);
    rules_input(&g,KEY_B);
    REQUIRE(g.sea_best==3 && !g.sea_count && g.sea_gift && g.gift_ping==1);
    tally(&g,37);rules_input(&g,KEY_B);
    REQUIRE(g.phase==RESULTS && g.sea_best==3 && g.observations==6 && g.score==18);
    rules_input(&g,KEY_START);
    return g.phase==SEAWATCH && !g.sea_best && !g.score && !g.seen &&
           g.sea_gift && rules_atlas_has(&g,37);
}
static int sea_event(unsigned route) {
    GameState g;
    REQUIRE(sail(&g,route));
    ticks(&g,419);
    REQUIRE(!g.sea_event && !g.score);
    g.sea_spawn=60;
    rules_tick(&g,0);
    REQUIRE(g.sea_event==(route?4u:3u) && g.sea_event_clock==600);
    REQUIRE((g.sound_event&255u)==FX_SURF && g.sea_spawn==(route?35u:59u));
    ticks(&g,479);
    REQUIRE(g.score==(route?3u:2u) && !g.observations);
    rules_tick(&g,0);
    return !g.sea_event && !g.sea_event_clock && g.sea_day==2;
}
static int sea_night(void) {
    unsigned total[2]={0,0},rare=0,night_birds=0;
    GameState g;
    for (unsigned night=0;night<=1;night++) for (unsigned seed=1;seed<=16;seed++) {
        REQUIRE(sail(&g,seed&1));
        if (night) press(&g,KEY_B,2);
        g.random_state=seed;
        for (unsigned t=1;t<900;t++) {
            rules_tick(&g,0);
            for (unsigned i=0;i<SEA_FLOCK;i++) if (g.flock[i].state==SEA_MARK) {
                unsigned id=g.flock[i].species;
                REQUIRE(id>=30 && id<=38);
                if (night) {
                    REQUIRE(id==36 || id==37 || id==38);
                    night_birds|=BIT(id-36);
                    rare+=id==37;
                    REQUIRE(t>=181 && g.sea_spawn>=240 && g.sea_spawn<=367);
                } else REQUIRE(g.sea_spawn>=55 && g.sea_spawn<=118);
                total[night]++;
                g.flock[i].state=SEA_GONE;
            }
        }
    }
    return total[1]*2<total[0] && night_birds==7 && rare*4<total[1];
}
static int sea_routes(void) {
    GameState g;
    for (unsigned route=0;route<2;route++) {
        REQUIRE(sail(&g,route));
        unsigned species=0,sizes=0,directions=0;
        for (unsigned n=0;n<512;n++) {
            g.sea_spawn=0;
            rules_tick(&g,0);
            unsigned id=g.flock[0].species,size=g.flock[0].size;
            REQUIRE(g.flock[0].state==SEA_MARK && id>=30 && id<=38 && size<=2);
            int speed=(int32_t)g.flock[0].speed;
            REQUIRE((unsigned)(speed<0?-speed:speed)==20+14*size);
            species|=BIT(id-30);sizes|=BIT(size);directions|=BIT(speed>0);
            g.flock[0].state=SEA_GONE;
        }
        REQUIRE(directions==3 && sizes==7);
        REQUIRE(species==(route?511u:BIT(1)|BIT(3)|BIT(7)|BIT(8)));
    }
    return 1;
}
static int sea_mark(void) {
    GameState g;
    REQUIRE(sail(&g,0));
    bird_at(&g,0,31,151);bird_at(&g,1,37,121);bird_at(&g,2,33,190);
    rules_input(&g,KEY_A);
    REQUIRE(g.flock[1].state==SEA_TALLIED && g.flock[0].state==SEA_MARK);
    REQUIRE(g.sea_count==1 && g.score==9 && g.sea_mark_id==37 && g.sea_mark_ticks==150);
    press(&g,KEY_A,3);
    REQUIRE(g.sea_count==2 && g.score==18 && g.flock[2].state==SEA_MARK);
    press(&g,KEY_RIGHT,20);
    REQUIRE(g.sea_pan==70);
    rules_input(&g,KEY_A);
    REQUIRE(g.sea_count==3 && g.sea_mark_id==33 && g.score==27);
    press(&g,KEY_LEFT,20);
    REQUIRE(g.sea_pan==-22);
    ticks(&g,149);
    REQUIRE(g.sea_mark_ticks==1);
    rules_tick(&g,0);
    return !g.sea_mark_ticks && g.observations==3;
}
static int sea_atlas(void) {
    GameState g;
    REQUIRE(sail(&g,1));
    g.atlas_seen=0x3fffffffu;
    for (unsigned slot=0;slot<9;slot++) {
        unsigned id=expected[12][slot];
        REQUIRE(!rules_atlas_has(&g,id));
        tally(&g,id);
        REQUIRE(g.region_seen[12]==BIT(slot+1)-1 && g.seen==g.region_seen[12]);
        REQUIRE(rules_atlas_count(&g)==31+slot && rules_atlas_has(&g,id));
        REQUIRE(g.atlas_seen==(slot==0?0x3fffffffu:(slot==1?0xbfffffffu:0xffffffffu)));
        REQUIRE(!!(g.badges&BIT(17))==(slot==8) && !!(g.badges&BIT(3))==(slot==8));
        REQUIRE(g.score==8*(slot+1));
    }
    unsigned ping=g.badge_ping;
    tally(&g,36);
    return g.score==74 && rules_atlas_count(&g)==39 && g.badge_ping==ping;
}
static int sea_thresholds(void) {
    GameState g;
    for (unsigned n=1;n<=2;n++) {
        REQUIRE(sail(&g,1));
        g.atlas_seen=BIT(n*10-2)-1;
        tally(&g,37);
        REQUIRE(!(g.badges&BIT(n)));
        tally(&g,38);
        REQUIRE((g.badges&BIT(n)) && rules_atlas_count(&g)==10*n);
    }
    return 1;
}

static int finale(void) {
    GameState g;
    field(&g,11);
    g.region_seen[11]=31;
    press(&g,KEY_B,2);
    REQUIRE(snap(&g,5,1,GOLD_HIT));
    REQUIRE(g.finale_ticks==260 && g.finale_played && g.phase==PLAY);
    leave_field(&g);rules_tick(&g,0);
    REQUIRE(g.phase==FINALE && g.finale_ticks==260);
    ticks(&g,259);
    REQUIRE(g.phase==FINALE && g.finale_ticks==1);
    rules_tick(&g,0);
    REQUIRE(g.phase==OVERWORLD && g.map_book==11 && g.notice==MAP_NOTICE_FINISH);
    ticks(&g,260);
    REQUIRE(g.phase==OVERWORLD && !g.finale_ticks);
    g.map_x=13;g.map_y=world_exit_y(11);
    rules_input(&g,KEY_RIGHT);
    REQUIRE(g.phase==WHARF_CONFIRM);
    rules_input(&g,KEY_B);
    REQUIRE(g.phase==OVERWORLD && g.region==11);
    rules_input(&g,KEY_A);
    REQUIRE(g.phase==WHARF_CONFIRM);
    rules_input(&g,KEY_A);
    return g.phase==SEA_PORT && !g.map_book && g.map_x==world_dock_x(0) && g.map_y==world_dock_y(0);
}
static int skip_finale(void) {
    GameState g;
    at_guide(&g,11);
    g.cleared_mask=BIT(11);
    rules_tick(&g,0);
    REQUIRE(g.phase==FINALE && g.finale_played);
    rules_input(&g,KEY_B);
    ticks(&g,2);
    REQUIRE(g.phase==OVERWORLD && g.region==11 && !g.finale_ticks);
    g.map_x=13;g.map_y=world_exit_y(11);
    rules_input(&g,KEY_RIGHT);rules_input(&g,KEY_R);
    return g.phase==OVERWORLD && g.map_book==11 && !g.save_request;
}
static int guest(void) {
    GameState g;
    for (unsigned id=0;id<39;id++) REQUIRE(!!species_is_guest(id)==(id==0));
    for (unsigned t=0;t<3;t++) for (unsigned seed=0;seed<3;seed++) {
        at_guide(&g,0);
        g.time=t;g.trip_region=0;g.world_ticks=seed*512;
        for (unsigned mask=0;mask<8;mask++) {
            g.seen=mask;
            unsigned slot=world_perch_slot(&g,0);
            REQUIRE(slot==1 || (slot==2 && t==2));
        }
        g.seen=0;g.encounter=1;g.wild_slot=0;g.map_x=8;g.map_y=2;
        rules_input(&g,KEY_A);
        REQUIRE(g.phase==PLAY && g.selection!=0 && !g.habitat);
    }
    field(&g,0);
    return snap(&g,0,0,GOLD_HIT) && rules_atlas_has(&g,0);
}
static int flush(void) {
    GameState g;
    at_guide(&g,0);
    g.map_x=6;g.map_y=2;
    rules_input(&g,KEY_RIGHT);
    REQUIRE(g.encounter==1 && g.flush_ticks==1800 && (g.sound_event&255u)==FX_WINGS);
    unsigned slot=g.wild_slot;
    rules_input(&g,KEY_LEFT);
    REQUIRE(!g.encounter && g.flush_ticks==1800);
    ticks(&g,1799);
    REQUIRE(g.flush_ticks==1 && world_perch_slot(&g,0)==slot);
    REQUIRE(rules_tick(&g,0) && !g.flush_ticks);
    rules_input(&g,KEY_RIGHT);
    REQUIRE(g.flush_ticks==1800);
    rules_input(&g,KEY_A);
    return g.phase==PLAY && g.habitat*3+g.selection==g.wild_slot;
}
static int ecology(void) {
    extern unsigned species_status(unsigned id);
    /* Keep the ce09760 fixture and enumerate every accepted difference. */
    static const uint8_t historical[39]={
        0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,0,0,0,0,4,0,0,0,0,0,2,2,0,3,0,0,0,0,0,0,2,1,0
    };
    static const uint8_t status[39]={
        0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,4,0,0,0,0,0,2,2,0,2,0,0,0,1,0,0,0,1,0
    };
    static const uint8_t difficulty[39]={
        1,1,2,1,2,2,1,1,2,2,3,3,2,3,4,2,3,3,1,3,4,2,3,4,3,4,4,4,3,4,4,3,2,4,4,2,3,1,2
    };
    REQUIRE(SPECIES_COUNT==39);
    REQUIRE(equal_text(birds[14].scientific,"PARADOXORNIS HEUDEI"));
    REQUIRE(equal_text(birds[29].scientific,"PLATALEA MINOR"));
    REQUIRE(equal_text(birds[33].scientific,"HYDROBATES MONORHIS"));
    REQUIRE(equal_text(birds[36].scientific,"PTERODROMA HYPOLEUCA"));
    REQUIRE(historical[14]==1 && status[14]==0);
    REQUIRE(historical[29]==3 && status[29]==2);
    REQUIRE(historical[33]==0 && status[33]==1);
    REQUIRE(historical[36]==2 && status[36]==0);
    static const char *const labels[]={"LC","NT","VU","EN","CR"};
    unsigned ranks=0;
    for (unsigned id=0;id<39;id++) {
        if(id!=14 && id!=29 && id!=33 && id!=36) REQUIRE(status[id]==historical[id]);
        REQUIRE(status[id]<5 && species_status(id)==status[id]);
        REQUIRE(equal_text(species_rarity_text(id),labels[status[id]]));
        unsigned rank=species_rarity(id);
        REQUIRE(rank==difficulty[id]);
        REQUIRE(rank>=1 && rank<=4);
        ranks|=BIT(rank);
    }
    return ranks==30 && species_rarity(11)==3 && species_rarity(37)==1;
}
static int activity(void) {
    GameState g;
    field(&g,0);
    REQUIRE(field_activity(&g)==FIELD_SING && field_focus_lead(&g)==8);
    rules_input(&g,KEY_B);
    REQUIRE(field_activity(&g)==FIELD_REST && field_focus_lead(&g)==10);
    select_slot(&g,3);
    REQUIRE(field_activity(&g)==FIELD_FORAGE && field_focus_lead(&g)==6);
    field(&g,0);
    select_slot(&g,8);
    REQUIRE(field_activity(&g)==FIELD_FLUTTER && field_focus_lead(&g)==7);
    unsigned seed=g.random_state;
    for (unsigned n=0;n<128;n++) {
        g.idle_ticks=n;
        REQUIRE(field_activity_beat(&g)==n/16 && field_activity_cue(&g)[0]);
    }
    return g.random_state==seed;
}
static int burst(void) {
    GameState g;
    field(&g,0);
    g.flock_ticks=0;g.random_state=0;g.energy=3;
    select_slot(&g,4);rules_input(&g,KEY_A);
    REQUIRE(g.phase==PAN);
    g.camera_x=g.bird_x;g.camera_y=g.bird_y;
    rules_input(&g,KEY_START);
    REQUIRE(g.phase==PAN && g.message==MSG_TIRED && g.energy==3 && !g.observations);
    rules_input(&g,KEY_A);
    REQUIRE(g.phase==FOCUS && !g.focus_stage && rules_cost(&g)==3);
    rules_input(&g,KEY_B);
    g.energy=4;g.random_state=0;
    rules_input(&g,KEY_A);
    g.camera_x=g.bird_x;g.camera_y=g.bird_y;
    rules_input(&g,KEY_START);
    REQUIRE(g.phase==FOCUS && g.focus_stage==2 && rules_cost(&g)==4 && rules_focus_width(&g)==6);
    g.focus_pos=rules_gold_start(&g);
    rules_input(&g,KEY_A);
    return g.phase==HAPPY && !g.energy && g.seen==16 && g.observations==1 && g.stamps==1;
}
static int field_search(void) {
    GameState g;
    field(&g,0);
    g.flock_ticks=96;
    rules_input(&g,KEY_A);
    REQUIRE(!g.flock_ticks && !g.observations && g.score==3 && g.energy==9 && !g.atlas_seen);
    rules_input(&g,KEY_A);
    REQUIRE(g.phase==PAN && g.score==3);
    g.bird_x=80;g.bird_y=34;g.camera_x=g.camera_y=0;
    rules_input(&g,KEY_A);
    REQUIRE(g.phase==PAN && !field_search_visible(&g));
    for (unsigned n=0;n<10 && !field_search_visible(&g);n++)
        rules_input(&g,field_search_direction(&g));
    REQUIRE(field_search_visible(&g));
    rules_input(&g,KEY_B);
    REQUIRE(snap(&g,0,0,GOLD_HIT));
    rules_input(&g,KEY_START);REQUIRE(g.phase==RESTART_CONFIRM);rules_input(&g,KEY_A);g.flock_ticks=0;
    rules_input(&g,KEY_A);
    return g.phase==PAN && field_familiar(&g) && field_search_visible(&g) &&
           g.bird_y-g.camera_y==-6 && g.bird_x-g.camera_x==28;
}

int game_extension_tests(void (*emit)(const char*,int)) {
    int failures=0;
#define RUN(id,expr) do { int ok=!!(expr); emit(id,ok); failures+=!ok; } while (0)
    RUN("LAND-01",survey(0));
    RUN("LAND-02",survey(1));
    RUN("LAND-03",survey(2));
    RUN("LAND-04",survey(3));
    RUN("LAND-05",survey(4));
    RUN("LAND-06",survey(5));
    RUN("LAND-07",survey(6));
    RUN("LAND-08",survey(7));
    RUN("LAND-09",survey(8));
    RUN("LAND-10",survey(9));
    RUN("LAND-11",survey(10));
    RUN("LAND-12",survey(11));
    RUN("LAND-13",difficulty());
    RUN("LAND-14",daily_subjects());
    RUN("BOSS-01",boss(2,5,72));
    RUN("BOSS-02",boss(5,2,68));
    RUN("BOSS-03",boss(8,8,64));
    RUN("BOSS-04",boss(11,5,76));
    RUN("BUFF-01",tide());
    RUN("BUFF-02",evergreen());
    RUN("BUFF-03",highlands());
    RUN("BUFF-04",snow());
    RUN("ATLAS-01",repeat_photo());
    RUN("ATLAS-02",atlas_pages());
    RUN("ATLAS-03",atlas_words());
    RUN("MEDAL-01",badge_book());
    RUN("MEDAL-02",stamps());
    RUN("MEDAL-03",golden_wing());
    RUN("UPGRADE-05",northern_revisit());
    RUN("UPGRADE-06",actual_gain());
    RUN("MEDAL-04",counters());
    RUN("MEDAL-05",galliformes());
    RUN("MEDAL-06",banner());
    RUN("MEDAL-07",grand_tour());
    RUN("CODE-01",code_toggle());
    RUN("CODE-02",code_timeout());
    RUN("CODE-03",free_play());
    RUN("TALK-01",briefing());
    RUN("TALK-02",guide_cancel());
    RUN("WEAR-01",outfit());
    RUN("WEAR-02",unlocked_outfit());
    RUN("GIFT-01",prize(0));
    RUN("GIFT-02",prize(1));
    RUN("GIFT-03",prize(2));
    RUN("GIFT-04",prize(3));
    RUN("GIFT-05",prize(4));
    RUN("GIFT-06",prize(5));
    RUN("GIFT-07",prize(6));
    RUN("GIFT-08",prize(7));
    RUN("GIFT-09",prize(8));
    RUN("GIFT-10",prize(9));
    RUN("GIFT-11",prize(10));
    RUN("GIFT-12",prize(11));
    RUN("GIFT-13",keepsakes());
    RUN("SEA-01",embark());
    RUN("SEA-02",deck());
    RUN("SEA-03",sea_time());
    RUN("SEA-04",sea_best());
    RUN("SEA-05",sea_event(0));
    RUN("SEA-06",sea_event(1));
    RUN("SEA-07",sea_night());
    RUN("SEA-08",sea_routes());
    RUN("SEA-09",sea_mark());
    RUN("SEA-10",sea_atlas());
    RUN("SEA-11",sea_thresholds());
    RUN("END-01",finale());
    RUN("END-02",skip_finale());
    RUN("ECO-01",guest());
    RUN("ECO-02",flush());
    RUN("ECO-03",ecology());
    RUN("ECO-04",activity());
    RUN("FIELD-01",burst());
    RUN("FIELD-02",field_search());
#undef RUN
    return failures;
}
