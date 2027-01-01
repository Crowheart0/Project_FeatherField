/* Exercise the actual pause and dialogue controls, including an old
   snapshot taken during the longer reward animation. */
static int gift_tests(void) {
    GameState g;
    rules_init(&g);
    g.phase=SEAWATCH;
    g.sea_clock=471;
    rules_input(&g,KEY_R);
    g.save_request=0; /* kernel has answered the slot summary request */
    rules_tick(&g,0);
    for(unsigned i=0;i<4;i++) rules_input(&g,KEY_DOWN);
    rules_input(&g,KEY_A);
    CHECK(g.phase==GIFTS && g.pause_return==SEAWATCH && g.reward_flags==0);
    rules_input(&g,KEY_RIGHT);
    CHECK(g.phase==GIFTS && !g.reward_flags);
    rules_input(&g,KEY_R);
    CHECK(g.phase==PAUSE && g.menu_row==4 && g.pause_return==SEAWATCH);
    g.reward_flags=(1u<<1)|(1u<<6)|(1u<<11);
    rules_input(&g,KEY_A);
    CHECK(g.phase==GIFTS && g.menu_row==1);
    rules_input(&g,KEY_RIGHT); CHECK(g.menu_row==6);
    rules_input(&g,KEY_DOWN); CHECK(g.menu_row==11);
    rules_input(&g,KEY_RIGHT); CHECK(g.menu_row==1);
    rules_input(&g,KEY_UP); CHECK(g.menu_row==11);
    rules_input(&g,KEY_B);
    CHECK(g.phase==PAUSE && g.menu_row==4);
    rules_input(&g,KEY_R);
    CHECK(g.phase==SEAWATCH && g.sea_clock==471 && g.pause_return==SEAWATCH);
    g.phase=JOURNAL; g.journal_return=PLAY; g.atlas_page=6;
    rules_input(&g,KEY_START);
    CHECK(g.phase==GIFTS && g.menu_row==1);
    rules_input(&g,KEY_R);
    CHECK(g.phase==JOURNAL && g.atlas_page==6 && g.journal_return==PLAY);
    g.phase=ROUTES; g.route_cursor=REGION_COUNT;
    rules_input(&g,KEY_A);
    CHECK(g.phase==GIFTS && g.menu_row==1);
    rules_input(&g,KEY_B);
    CHECK(g.phase==ROUTES && g.route_cursor==REGION_COUNT);

    g.region=0; g.cleared_mask=1; g.phase=NPC_DIALOG; g.guide_step=7;
    rules_input(&g,KEY_A);
    CHECK(g.phase==REWARD_ANIM && (g.reward_flags&1) && g.pin==1);
    unsigned changes=0;
    /* The card settles on its own but waits for the player: no tick closes it. */
    for(unsigned i=0;i<30 && g.phase==REWARD_ANIM;i++) changes+=rules_tick(&g,0)!=0;
    CHECK(g.phase==REWARD_ANIM && changes>1 && changes<=10 && g.focus_ticks==0);
    rules_input(&g,KEY_A);
    CHECK(g.phase==OVERWORLD);
    g.phase=REWARD_ANIM; g.focus_ticks=84;
    for(unsigned i=0;i<30 && g.phase==REWARD_ANIM;i++) rules_tick(&g,0);
    CHECK(g.phase==REWARD_ANIM && g.focus_ticks<=24);
    g.phase=REWARD_ANIM; g.focus_ticks=0;
    CHECK(!rules_tick(&g,0) && g.phase==REWARD_ANIM);
    g.phase=REWARD_ANIM; g.focus_ticks=12;
    rules_input(&g,KEY_A);
    CHECK(g.phase==OVERWORLD && g.focus_ticks==0);
    rules_input(&g,KEY_A);
    CHECK(g.phase==NPC_DIALOG && g.guide_step==0 && (g.reward_flags&1));
    return 0;
}
