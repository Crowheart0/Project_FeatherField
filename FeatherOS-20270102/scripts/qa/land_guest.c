/* Loaded only in a temporary QEMU test kernel by land_checks.py. */
#define extra_tests existing_tests
#include "guest.c"
#undef extra_tests

static void commitments(void) {
    GameState g;
    for(unsigned m=0;m<REGION_COUNT;m++) {
        init(&g,m,2);g.reminder=3;g.reminder_map=m;g.request_on=1u<<m;
        key(&g,KEY_B);
        CHECK(g.phase==RESULTS && !g.reminder && g.request_on==(1u<<m));
        key(&g,KEY_START);
        CHECK(g.phase==PLAY && g.day==1 && !g.reminder && g.request_on==(1u<<m));
        g.reminder=3;g.reminder_map=m;
        key(&g,KEY_START);CHECK(g.phase==RESTART_CONFIRM);
        key(&g,KEY_B);CHECK(g.phase==PLAY && g.reminder==3);
        key(&g,KEY_START);key(&g,KEY_A);
        CHECK(!g.reminder && g.phase==PLAY && g.request_on==(1u<<m));
        g.challenge_slot=4;g.trip_hits=1;g.phase=FIELD_BOOK;g.book_page=3;
        map_arrival(&g,(m+1)%12);
        key(&g,KEY_A);CHECK(g.challenge_slot==4 && g.trip_hits==1);
        map_arrival(&g,m);key(&g,KEY_A);CHECK(!g.challenge_slot && !g.trip_hits);
        observed++;
    }
}
static void archives(void) {
    GameState g;
    for(unsigned m=0;m<REGION_COUNT;m++)for(unsigned choice=0;choice<2;choice++) {
        init(&g,m,0);unsigned bit=1u<<m;
        g.phase=FIELD_BOOK;g.book_page=2;g.book_region=m;
        g.request_done=bit;g.request_alt=choice?bit:0;g.friends[m]=7;
        key(&g,KEY_START);CHECK(g.phase==BOND_FILE && g.bond_page==4);
        key(&g,KEY_LEFT);CHECK(g.phase==BOND_FILE && g.bond_page==3);
        key(&g,KEY_RIGHT);CHECK(g.phase==BOND_FILE && g.bond_page==4);
        key(&g,KEY_RIGHT);key(&g,KEY_A);
        CHECK(g.phase==FIELD_BOOK && g.book_page==2 && !g.request_ready);
        CHECK(g.request_alt==choice*bit && g.request_done==bit && !g.request_on);
        CHECK(g.friends[m]==7 && !g.score && (g.sound_event&255u)!=FX_GIFT);
        observed++;
    }
}
static void charges(void) {
    GameState g;
    for(unsigned m=0;m<REGION_COUNT;m++)for(unsigned i=0;i<9;i++)
    for(unsigned k=0;k<8;k++) {
        init(&g,m,0);g.location=k%3;g.alert=k%3;
        g.assist=k>>2;g.hide_pass=k&1;g.tide_pass=(k>>1)&1;
        unsigned price=campaign_slot_cost(&g,i);
        CHECK(!g.habitat && !g.selection && g.hide_pass==(k&1) && g.tide_pass==((k>>1)&1));
        setslot(&g,i);CHECK(price==rules_cost(&g));observed++;
    }
    init(&g,0,0);g.tide_pass=1;g.hide_pass=1;g.hide_found=1;g.assist=1;
    CHECK(shot(&g,3,1,0));CHECK(g.energy==9 && g.tide_pass && g.hide_pass && !(g.badges&(1u<<15)));
    g.assist=0;CHECK(shot(&g,0,1,0));
    CHECK(!g.tide_pass && g.hide_pass && (g.badges&(1u<<15)));
}
static void land_sound(void) {
    GameState g;
    for(unsigned m=0;m<REGION_COUNT;m++) {
        const unsigned steps[4]={KEY_UP,KEY_DOWN,KEY_LEFT,KEY_RIGHT};
        for(unsigned k=0;k<4;k++) {
            unsigned expected=0;
            for(unsigned prior=0;prior<3;prior++) {
                init(&g,m,0);map_arrival(&g,m);g.phase=OVERWORLD;g.start_habitat=prior;
                key(&g,steps[k]);
                if(!prior)expected=g.sound_event;
                CHECK(expected==g.sound_event);
            }
        }
    }
    unsigned flight=0,rest=0;
    for(unsigned i=0;i<32;i++) {
        init(&g,0,0);g.random_state=i;key(&g,KEY_A);
        CHECK(g.phase==PAN && (g.sound_event&255u)==FX_PEEK);
        g.camera_x=g.bird_x;g.camera_y=g.bird_y;
        key(&g,KEY_A);
        if(g.phase==FRAMING) {
            flight++;CHECK((g.sound_event&255u)==FX_WINGS);
            g.camera_x=g.bird_x;g.camera_y=g.bird_y;key(&g,KEY_A);
        } else rest++;
        CHECK(g.phase==FOCUS && (g.sound_event&255u)==FX_LOCK);
        observed++;
    }
    CHECK(flight && rest);
}
void extra_tests(void) {
    run_extra("LAND-COMMIT",commitments);run_extra("LAND-MAIL",archives);
    run_extra("LAND-COST",charges);run_extra("LAND-CUE",land_sound);
}
