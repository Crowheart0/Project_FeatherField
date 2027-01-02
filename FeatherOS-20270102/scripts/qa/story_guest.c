/* Test-only ARM entry. Link instead of rules.c exactly as in guest.py.
 * The persistent slot belongs to the temporary QEMU disk. */
#define extra_tests original_extra_tests
#include "guest.c"
#undef extra_tests

/* Enter the contact page via the atlas. Never set the archive phase by hand. */
static void contact_archive(GameState *g,unsigned m) {
    key(g,KEY_SELECT);
    CHECK(g->phase==JOURNAL);
    key(g,KEY_UP);key(g,KEY_DOWN);key(g,KEY_DOWN);
    CHECK(g->phase==FIELD_BOOK && g->book_page==2 && g->book_region==m);
}

static void station_map(GameState *g,unsigned m) {
    init(g,m,0);
    map_arrival(g,m);
    g->phase=OVERWORLD;
    CHECK(g->map_x==world_spawn_x(m) && g->map_y==world_spawn_y(m));
}

static void story_checks(void) {
    /* Independent local slots: never accept the same bird for both leads. */
    static const uint8_t expected[12][2]={
        {4,3},{0,6},{4,0},{4,0},{4,3},{0,6},
        {2,0},{2,0},{4,6},{5,0},{2,3},{5,6}
    };
    CHECK(bond_target(SEA_MAP,0)==9 && bond_target(0,2)==9);
    for(unsigned m=0;m<12;m++)for(unsigned alt=0;alt<2;alt++) {
        GameState g;
        unsigned bit=1u<<m,slot=expected[m][alt],other=expected[m][1-alt];
        unsigned id=region_species(m,slot);
        CHECK(bond_target(m,alt)==slot && region_species(m,other)!=id);
        station_map(&g,m);
        /* New acquaintances must hear the actual six-line briefing. */
        key(&g,KEY_A);key(&g,KEY_SELECT);
        CHECK(g.phase==BOND && !g.bond_page && !g.friends[m]);
        key(&g,KEY_A);
        CHECK(g.phase==NPC_DIALOG && !g.request_on && !g.request_done);
        for(unsigned j=0;j<6;j++)key(&g,KEY_A);
        CHECK(g.phase==PLAY && g.friends[m]==1 && g.guide_seen==bit);
        key(&g,KEY_SELECT);key(&g,KEY_B);
        CHECK(g.phase==OVERWORLD);
        key(&g,KEY_A);key(&g,KEY_SELECT);key(&g,KEY_A);
        CHECK(g.phase==BOND && g.bond_page==1 && !g.request_on);
        if(alt)key(&g,KEY_RIGHT);
        CHECK(g.bond_choice==alt && !g.request_alt);
        key(&g,KEY_A);
        CHECK(g.bond_page==2 && g.request_on==bit && g.request_alt==alt*bit);
        CHECK((g.sound_event&255u)==FX_LOCK);
        key(&g,KEY_LEFT);
        CHECK(g.request_alt==(1-alt)*bit && g.bond_choice!=alt);
        key(&g,KEY_RIGHT);key(&g,KEY_B);key(&g,KEY_SELECT);key(&g,KEY_A);
        CHECK(g.bond_page==2 && g.bond_choice==alt && g.request_alt==alt*bit);
        key(&g,KEY_A);
        CHECK(g.phase==PLAY && 3*g.habitat+g.selection==slot);
        CHECK(!g.request_ready && !g.request_done && !g.record_count);
        /* A different lead, an aborted observation, and the same local slot
           elsewhere must not satisfy a request. */
        GameState wrong=g;
        wrong.time=birds[region_species(m,other)].preferred;wrong.day=wrong.time+1;
        CHECK(shot(&wrong,other,1,0));
        CHECK(!wrong.request_ready && wrong.request_on==bit);
        wrong=g;wrong.map_book=wrong.region=(m+1)%12;
        start_trip(&wrong);
        wrong.time=birds[region_species(wrong.region,slot)].preferred;wrong.day=wrong.time+1;
        CHECK(shot(&wrong,slot,1,0));
        CHECK(!wrong.request_ready && wrong.request_on==bit);
        g.flock_ticks=0;
        for(unsigned j=0;j<2 && g.time<birds[id].preferred && g.phase==PLAY;j++)key(&g,KEY_B);
        CHECK(!g.seen && g.time==birds[id].preferred);
        key(&g,KEY_A);CHECK(g.phase==PAN);key(&g,KEY_B);
        CHECK(g.phase==PLAY && !g.request_ready && !g.record_count);
        CHECK(shot(&g,slot,1,0));
        CHECK(g.last_id==id+1 && g.record_count==1 && g.last_print.points);
        CHECK(g.request_ready==bit && g.request_on==bit && !g.request_done);
        CHECK(persist(&g));
        CHECK(g.request_ready==bit && g.request_alt==alt*bit);
        key(&g,KEY_SELECT);key(&g,KEY_B);key(&g,KEY_A);key(&g,KEY_SELECT);key(&g,KEY_A);
        CHECK(g.phase==BOND && g.bond_page==3);
        key(&g,KEY_LEFT);CHECK(g.bond_choice==alt && g.request_alt==alt*bit);
        key(&g,KEY_B);CHECK(g.phase==NPC_DIALOG && g.request_ready==bit && !g.request_done);
        key(&g,KEY_SELECT);key(&g,KEY_A);key(&g,KEY_A);
        CHECK(g.bond_page==4 && g.request_done==bit && !g.request_on && !g.request_ready);
        CHECK((g.sound_event&255u)==FX_GIFT && !g.reward_flags && !g.crew);
        key(&g,KEY_A);key(&g,KEY_SELECT);key(&g,KEY_A);
        CHECK(g.phase==BOND && g.bond_page==4 && (g.sound_event&255u)!=FX_GIFT);
        key(&g,KEY_B);key(&g,KEY_B);CHECK(g.phase==OVERWORLD);
        CHECK(persist(&g));
        contact_archive(&g,m);
        key(&g,KEY_RIGHT);key(&g,KEY_START);
        CHECK(g.phase==FIELD_BOOK && g.book_region!=m);
        key(&g,KEY_LEFT);key(&g,KEY_START);
        CHECK(g.phase==BOND_FILE && g.book_region==m && g.request_alt==alt*bit);
        key(&g,KEY_A);CHECK(g.phase==FIELD_BOOK && g.book_page==2);
        key(&g,KEY_B);key(&g,KEY_B);
        CHECK(g.phase==OVERWORLD && g.record_count==1 && g.request_done==bit);
        /* Claiming the letter doesn't move the gold band or widen an
           in-progress trip. Reset via the confirmation card, then test
           both the extra pixel and expiry on the first shutter. */
        key(&g,KEY_A);key(&g,KEY_START);
        CHECK(g.phase==PLAY && g.seen && rules_focus_width(&g)==base_focus_width(&g));
        key(&g,KEY_START);CHECK(g.phase==RESTART_CONFIRM);key(&g,KEY_A);
        CHECK(g.phase==PLAY && !g.seen && g.request_done==bit);
        g.flock_ticks=0;setslot(&g,0);
        wrong=g;wrong.request_done=0;
        CHECK(rules_focus_width(&g)==rules_focus_width(&wrong)+1);
        CHECK(rules_focus_start(&g)==rules_focus_start(&wrong));
        CHECK(rules_gold_start(&g)==rules_gold_start(&wrong));
        CHECK(shot(&g,0,0,0));
        CHECK(g.record_count==2 && g.seen==1 && rules_focus_width(&g)==base_focus_width(&g));
        CHECK(!g.request_ready && g.request_done==bit && !g.request_on);
        map_arrival(&g,(m+1)%12);start_trip(&g);
        CHECK(!g.seen && rules_focus_width(&g)==base_focus_width(&g));
        observed++;
    }
    CHECK(observed==24);
}

static void hide_checks(void) {
    /* Paths include the last step off the main trail. */
    static const char *const paths[12]={
        "RRRUURU","RDDRRRD","RRUURRRRDR","RRDDRRRRRD","RRDDDL","LL",
        "RRUURRRRD","RRDDDD","RRDR","RRDDL","LU","LDDDDLLLUL"
    };
    CHECK(!hide_here(SEA_MAP,0,0) && !hide_direction(SEA_MAP) && !*hide_hint(SEA_MAP));
    for(unsigned m=0;m<12;m++) {
        GameState g;station_map(&g,m);
        unsigned bit=1u<<m;
        for(const char *s=paths[m];*s;s++) {
            unsigned k=*s=='U'?KEY_UP:*s=='D'?KEY_DOWN:*s=='L'?KEY_LEFT:KEY_RIGHT;
            if(!s[1]) {
                CHECK(hide_near(m,g.map_x,g.map_y) && !g.encounter);
                CHECK(hide_direction(m)==k && *hide_hint(m));
            }
            unsigned x=g.map_x,y=g.map_y;
            key(&g,k);
            CHECK(g.map_book==m && g.phase==OVERWORLD && (g.map_x!=x || g.map_y!=y));
            CHECK(!g.hide_found && !g.hide_pass && !g.assist);
        }
        CHECK(!g.encounter && hide_here(m,g.map_x,g.map_y));
        CHECK(!world_trail(m,g.map_x,g.map_y) && world_walkable(m,g.map_x,g.map_y));
        unsigned exits=world_trail(m,g.map_x+1,g.map_y)+world_trail(m,g.map_x-1,g.map_y)
                      +world_trail(m,g.map_x,g.map_y+1)+world_trail(m,g.map_x,g.map_y-1);
        CHECK(exits==1);
        key(&g,KEY_A);
        CHECK(g.phase==HIDE && g.hide_new && g.hide_found==bit && g.hide_pass==1);
        CHECK((g.sound_event&255u)==FX_BADGE && !g.badges && !g.trail_marks);
        key(&g,KEY_B);
        CHECK(g.phase==OVERWORLD && !g.hide_new && !g.record_count);
        CHECK(persist(&g));
        /* Every target is a one-energy slot. Evergreen ignores the first
           alert surcharge, elsewhere crossing is free once. */
        unsigned quiet=m/3==1,slot=quiet?0:3;
        setslot(&g,slot);
        g.alert=quiet?2:0;
        GameState full=g;full.hide_pass=0;
        CHECK(rules_cost(&full)==(quiet?3u:2u) && rules_cost(&g)==1);
        if(m<3) {
            GameState tide=g;tide.tide_pass=1;
            CHECK(shot(&tide,slot,0,0) && !tide.tide_pass && tide.hide_pass);
        }
        g.phase=PLAY;g.flock_ticks=0;
        key(&g,KEY_A);CHECK(g.phase==PAN);key(&g,KEY_B);
        CHECK(g.hide_pass && g.energy==DAY_ENERGY);
        CHECK(shot(&g,slot,0,0));
        CHECK(!g.hide_pass && g.energy==DAY_ENERGY-1 && g.hide_found==bit);
        setslot(&g,quiet?1:6);
        CHECK(rules_cost(&g)==birds[region_species(m,quiet?1:6)].cost+(quiet?2u:1u));
        key(&g,KEY_SELECT);key(&g,KEY_B);key(&g,KEY_A);
        CHECK(g.phase==HIDE && !g.hide_new && !g.hide_pass && (g.sound_event&255u)!=FX_BADGE);
        key(&g,KEY_A);CHECK(g.phase==OVERWORLD);
        contact_archive(&g,m);
        key(&g,KEY_RIGHT);key(&g,KEY_SELECT);
        CHECK(g.phase==FIELD_BOOK && g.book_region!=m);
        key(&g,KEY_LEFT);key(&g,KEY_SELECT);
        CHECK(g.phase==HIDE_FILE && g.book_region==m && !g.hide_new);
        key(&g,KEY_B);CHECK(g.phase==FIELD_BOOK && g.book_page==2 && !g.hide_pass);
        key(&g,KEY_B);key(&g,KEY_B);
        CHECK(g.phase==OVERWORLD && g.hide_found==bit && g.record_count==1);
        map_arrival(&g,(m+1)%12);start_trip(&g);
        CHECK(!g.hide_pass && g.hide_found==bit);
        map_arrival(&g,m);start_trip(&g);
        CHECK(g.hide_pass && !g.seen && g.hide_found==bit);
        observed++;
    }
    CHECK(observed==12);
}

void extra_tests(void) {
    run_extra("STORY",story_checks);
    run_extra("HIDE",hide_checks);
}
