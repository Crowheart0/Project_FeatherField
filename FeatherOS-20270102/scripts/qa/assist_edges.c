/* Link only through assist_edges.py in a temporary ARM kernel. */
#define extra_tests previous_suite
#include "guest.c"
#undef extra_tests
static const uint16_t combo[]={KEY_UP,KEY_UP,KEY_DOWN,KEY_DOWN,KEY_LEFT,KEY_RIGHT,
   KEY_LEFT,KEY_RIGHT,KEY_A,KEY_A,KEY_B,KEY_B};
static void send_code(GameState *g,unsigned delay,unsigned special,unsigned wrong) {
    for(unsigned i=0;i<12;i++){
        if(i)ticks(g,i==special?delay:1);
        key(g,wrong==i?KEY_DOWN:combo[i]);
    }
}
static void assist_time(void) {
    GameState g;
    for(unsigned d=29;d<=31;d++)for(unsigned x=1;x<12;x++){
        rules_init(&g);g.game_ticks=0xfffffff0u;
        send_code(&g,d,x,99);
        CHECK(g.assist==(d<=30));observed++;
    }
    rules_init(&g);
    for(unsigned n=0;n<6;n++){
        send_code(&g,30,7,99);
        CHECK(g.assist==!(n&1u));CHECK(g.phase==TITLE);CHECK(!g.cheat_step);
    }
    rules_init(&g);send_code(&g,1,5,5);CHECK(!g.assist);
    rules_init(&g);key(&g,KEY_UP);
    for(unsigned t=0;t<24;t++)rules_tick(&g,KEY_UP);
    CHECK(g.cheat_step==1&&!g.assist);
    init(&g,0,0);
    key(&g,KEY_UP);key(&g,KEY_UP);key(&g,KEY_R);
    CHECK(g.phase==PAUSE && g.save_request==(4u<<8) && g.pause_return==PLAY);
    /* Local GameState is not the running VM. Complete the real slot lookup
       through the kernel service before letting the pause menu accept B. */
    for(unsigned i=0;i<SAVE_SLOTS;i++)g.save_slots[i]=save_slot_summary(i);
    g.save_request=0;
    ticks(&g,31);CHECK(g.menu_screen==0);key(&g,KEY_B);
    CHECK(g.phase==PLAY);
    for(unsigned j=2;j<8;j++)key(&g,combo[j]);
    CHECK(!g.cheat_step&&!g.assist);
}
static void assist_rules(void){
    GameState g;init(&g,0,0);g.energy=0;g.assist=1;
    CHECK(!shot(&g,2,1,0));CHECK(!g.record_count);
    CHECK(shot(&g,0,1,0));CHECK(!g.energy && g.record_count==1);
    init(&g,11,2);g.assist=1;g.energy=0;setslot(&g,5);key(&g,KEY_A);
    CHECK(g.phase==PAN);g.camera_x=g.bird_x;g.camera_y=g.bird_y;key(&g,KEY_A);
    if(g.phase==FRAMING){g.camera_x=g.bird_x;g.camera_y=g.bird_y;key(&g,KEY_A);}
    CHECK(g.phase==FOCUS);
    g.airborne=0;
    for(unsigned j=0;j<2&&g.phase==FOCUS;j++){g.focus_pos=rules_gold_start(&g);key(&g,KEY_A);}
    CHECK(g.phase==HAPPY && !(g.boss_mask&(1u<<11)) && !g.energy);
}
void extra_tests(void){run_extra("CODE-TIME",assist_time);run_extra("CODE-RULES",assist_rules);}
