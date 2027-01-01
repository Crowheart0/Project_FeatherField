/* Exercise real button handlers. Kernel requests are only acknowledged in these
 * rule tests. The companion QEMU scenarios use the real persistent backend. */
static int walk_upgrade_cases(void (*emit)(const char*,int)) {
    int failed=0;
#define WALK_CHECK(id,c) do { int good=!!(c);emit(id,good);failed+=!good; }while(0)
    GameState g;
    rules_init(&g);rules_input(&g,KEY_DOWN);rules_input(&g,KEY_A);
    g.save_request=0;rules_tick(&g,0);rules_input(&g,KEY_B);
    int ok=g.phase==TITLE;
    rules_init(&g);rules_input(&g,KEY_R);g.save_request=0;rules_tick(&g,0);
    rules_input(&g,KEY_DOWN);rules_input(&g,KEY_A);
    WALK_CHECK("SAFE-01",ok && !g.save_request && g.menu_screen==0);
    ok=1;
    for(unsigned s=0;s<4;s++) {
        rules_init(&g);g.phase=PAUSE;g.pause_return=OVERWORLD;g.menu_screen=1;g.menu_row=s;
        g.save_slots[s]=0x80010305u;
        rules_input(&g,KEY_A);
        ok &= g.menu_screen==MENU_REPLACE && !g.save_request;
        rules_input(&g,KEY_A);ok &= !g.save_request;
        rules_input(&g,KEY_B);
        ok &= g.menu_screen==1 && g.menu_row==s && !g.save_request;
        rules_input(&g,KEY_A);rules_input(&g,KEY_START);
        ok &= g.save_request==(256u|s);
    }
    WALK_CHECK("SAFE-02",ok);
    rules_init(&g);g.phase=OVERWORLD;g.map_x=6;g.map_y=2;rules_input(&g,KEY_RIGHT);
    unsigned initial=g.wild_slot;g.trip_region=0;g.seen=1u<<initial;
    rules_input(&g,KEY_A);
    ok=g.phase==OVERWORLD && initial==1;
    g.time=2;g.day=3;rules_input(&g,KEY_A);
    WALK_CHECK("PERCH-01",ok && g.phase==PLAY && g.selection==2);
    rules_init(&g);g.phase=OVERWORLD;g.map_x=8;g.map_y=2;rules_input(&g,KEY_RIGHT);
    ok=!g.encounter && !g.flush_ticks;rules_input(&g,KEY_A);
    ok &= g.phase==SEA_PORT;
    g.phase=OVERWORLD;g.map_x=10;g.map_y=2;rules_input(&g,KEY_LEFT);
    ok &= g.encounter==1;rules_input(&g,KEY_A);
    WALK_CHECK("PERCH-02",ok && g.phase==PLAY && g.selection==1);
    rules_init(&g);g.crew=4095;g.phase=SEA_PORT;
    rules_input(&g,KEY_SELECT);ok=g.phase==TEAM_PICK;
    rules_input(&g,KEY_A);rules_input(&g,KEY_START);ok &= g.phase==TEAM_PICK;
    for(unsigned i=0;i<4;i++)rules_input(&g,KEY_DOWN);
    rules_input(&g,KEY_A);rules_input(&g,KEY_START);
    ok &= g.squad==30 && g.phase==SEA_PORT;rules_input(&g,KEY_A);
    WALK_CHECK("CREW-01",ok && g.squad==30 && g.map_book==SEA_MAP);
    rules_init(&g);g.phase=JOURNAL;rules_input(&g,KEY_UP);
    ok=g.phase==FIELD_BOOK;rules_input(&g,KEY_DOWN);rules_input(&g,KEY_A);
    rules_input(&g,KEY_B);
    WALK_CHECK("BOOK-01",ok && g.trail_mode && g.phase==JOURNAL);
    rules_init(&g);g.phase=FOCUS;g.focus_pos=rules_gold_start(&g);
    rules_input(&g,KEY_A);
    ok=g.behavior[0] && g.photo[0] && g.first_photo==1 && g.best_rating==3;
    unsigned shot=g.photo[0];g.phase=FOCUS;g.seen=0;g.focus_misses=1;g.airborne=1;
    g.focus_pos=rules_focus_start(&g);rules_input(&g,KEY_A);
    WALK_CHECK("BOOK-02",ok && shot==g.photo[0] && rules_count(g.behavior[0])==2 && g.record_count==2);
    rules_init(&g);g.phase=NPC_DIALOG;g.region=g.map_book=10;g.guide_step=5;
    rules_input(&g,KEY_SELECT);ok=g.reminder==3 && g.day==1 && g.phase==PLAY;
    rules_input(&g,KEY_B);rules_input(&g,KEY_B);
    WALK_CHECK("GUIDE-03",ok && g.day==3 && g.selection==2 && !g.habitat);
    rules_init(&g);g.phase=PLAY;g.trail_mode=1;rules_input(&g,KEY_A);
    ok=g.phase==PAN;rules_input(&g,KEY_A);
    WALK_CHECK("TRAIL-01",ok && g.phase==PAN && g.camera_x!=0);
    ok=1;
    for(unsigned i=0;i<3;i++){
        rules_init(&g);g.phase=SEAWATCH;g.region=SEA_MAP;g.sea_day=1;g.sea_route=1;
        g.sea_spawn=300;
        for(unsigned k=1;k<SEA_FLOCK;k++)g.flock[k].state=SEA_GONE;
        g.flock[0].species=35;g.flock[0].x=16*111;g.flock[0].y=80;g.flock[0].speed=20;
        if(i==2)g.squad=8;
        for(unsigned t=0;t<(i==2?18:24);t++){
            if(t==8 && i)rules_input(&g,KEY_RIGHT);
            rules_tick(&g,0);
        }
        ok &= !!deck_ready(&g)==!!i;
        rules_input(&g,KEY_A);
        ok &= g.sea_count==1 && g.deck_stamps==!!i && (g.photo[35]&3u)==(i?3:2);
        unsigned score=g.score;
        rules_input(&g,KEY_A);
        ok &= g.sea_count==1 && g.score==score && g.deck_stamps==!!i;
        rules_input(&g,KEY_B);
        ok &= !g.deck_hold && !g.deck_target && g.sea_day==2;
    }
    WALK_CHECK("DECK-01",ok);
    rules_init(&g);g.phase=NPC_DIALOG;g.region=g.map_book=SEA_MAP;
    g.guide_step=5;g.reply=1;g.outer_runs=1;rules_input(&g,KEY_SELECT);
    ok=!g.seabird_goal;
    g.outer_runs=2;g.atlas_seen=1u<<30;rules_input(&g,KEY_SELECT);
    ok &= g.seabird_goal==31;rules_input(&g,KEY_START);
    for(unsigned t=0;t<26;t++)rules_tick(&g,0);
    WALK_CHECK("DECK-02",ok && g.flock[0].species==31 && g.goal_passed &&
               g.sea_count==0 && !rules_atlas_has(&g,31) && !g.deck_stamps);
    rules_init(&g);g.phase=SEAWATCH;g.region=SEA_MAP;g.sea_day=3;g.sea_route=1;
    g.sea_clock=SEA_EVENT_AT-1;g.sea_spawn=100;
    for(unsigned k=0;k<SEA_FLOCK;k++)g.flock[k].state=SEA_GONE;
    rules_tick(&g,0);rules_input(&g,KEY_B);
    WALK_CHECK("DECK-03",g.event_points==3 && g.score==3 && !g.record_count &&
               !g.productive_legs && !g.outer_runs && !g.deck_bonus);
    rules_init(&g);g.phase=FIELD_BOOK;g.book_page=3;g.trip_region=0;g.journal_return=PLAY;
    g.energy=1;rules_input(&g,KEY_A);ok=!plan_options(&g) && !g.challenge_slot;
    g.energy=DAY_ENERGY;g.seen=511;ok &= !plan_options(&g);
    g.seen=0;g.wish=3;rules_input(&g,KEY_A);ok &= g.challenge_slot==4;
    rules_input(&g,KEY_A);ok &= !g.challenge_slot && !g.score;
    rules_input(&g,KEY_A);
    for(unsigned h=0;h<2;h++) {
        g.phase=FOCUS;g.habitat=h;g.focus_pos=rules_focus_start(&g);
        rules_input(&g,KEY_A);ok &= g.challenge_done==h;
    }
    ok &= (g.photo_flags&2u)!=0;
    g.phase=PLAY;rules_input(&g,KEY_B);
    WALK_CHECK("PLAN-01",ok && !g.challenge_slot && !g.challenge_done && !g.trip_hits);
    rules_init(&g);g.trail_mode=1;ok=1;
    for(unsigned m=0;m<REGION_COUNT;m++){
        g.region=m;g.map_book=m;g.phase=RESTART_CONFIRM;rules_input(&g,KEY_A);
        if(m==0){g.phase=PLAY;rules_input(&g,KEY_B);}
        g.phase=FOCUS;g.habitat=m==0 || m==3 || m==4 || m==7 || m==10;
        if(m==4)g.seen=16;
        g.airborne=m==5 || m==7 || m==11;
        g.trail_solved=1;g.encounter_ticks=48;g.focus_pos=rules_gold_start(&g);
        rules_input(&g,KEY_A);
        ok &= g.phase==HAPPY && (g.photo_flags&1u) && g.trip_marks==(1u<<m);
        g.phase=FOCUS;g.encounter_ticks=49;g.trail_solved=1;
        g.focus_pos=rules_gold_start(&g);rules_input(&g,KEY_A);
        ok &= !(g.photo_flags&1u);
    }
    WALK_CHECK("SCENE-01",ok && g.trail_marks==LAND_MASK);
    rules_init(&g);g.region=g.map_book=11;g.trail_mode=1;ok=1;
    for(unsigned j=0;j<4;j++) {
        g.phase=RESTART_CONFIRM;rules_input(&g,KEY_A);
        ok &= g.season==j && g.weather==((11+j)&3);
        g.flock_ticks=0;rules_input(&g,KEY_A);
        for(unsigned t=0;t<48;t++)rules_tick(&g,0);
        g.camera_x=g.bird_x;g.camera_y=g.bird_y;g.random_state=0;
        rules_input(&g,KEY_A);
        ok &= g.airborne && g.phase==FRAMING;
        g.camera_x=g.bird_x;g.camera_y=g.bird_y;rules_input(&g,KEY_A);
        g.focus_pos=rules_gold_start(&g);rules_input(&g,KEY_A);
        ok &= g.seasonal[j]==(1u<<11);
    }
    WALK_CHECK("SEASON-01",ok && g.visits[11]==4 && g.record_count==4);
    g.phase=FINALE;g.finale_ticks=101;unsigned shots=g.record_count;
    rules_input(&g,KEY_START);ok=g.phase==WHARF_CONFIRM;rules_input(&g,KEY_B);
    WALK_CHECK("EXHIBIT-01",ok && g.phase==OVERWORLD && !g.finale_ticks && shots==g.record_count);
    rules_init(&g);g.phase=PAUSE;g.pause_return=PLAY;g.menu_row=7;
    rules_input(&g,KEY_A);rules_input(&g,KEY_START|KEY_A);
    ok=g.menu_screen==MENU_QUIT && !g.save_request;
    rules_input(&g,KEY_A);g.save_request=0;rules_tick(&g,0);
    g.save_slots[0]=SLOT_PREVIOUS;rules_input(&g,KEY_A);rules_input(&g,KEY_B);
    ok &= g.menu_screen==1 && g.quit_after_save && !g.save_request;
    rules_input(&g,KEY_B);ok &= !g.quit_after_save && !g.menu_screen;
    g.menu_row=7;rules_input(&g,KEY_A);rules_input(&g,KEY_A);
    g.save_request=0;rules_tick(&g,0);rules_input(&g,KEY_A);rules_input(&g,KEY_START);
    ok &= g.save_request==(6u<<8) && !g.quit_after_save;
    g.save_result=1;g.save_request=0;rules_tick(&g,0);
    WALK_CHECK("SAFE-04",ok && g.phase==PAUSE && !g.menu_screen && g.save_result==1);
    rules_init(&g);g.phase=NPC_DIALOG;g.trip_region=g.region=0;g.guide_step=5;
    g.seen=511;g.reminder=2;g.reminder_map=1;rules_input(&g,KEY_SELECT);
    ok=g.phase==NPC_DIALOG && g.reminder==2 && g.reminder_map==1;
    g.seen=1;rules_input(&g,KEY_A);
    ok &= g.phase==PLAY && !g.habitat && g.selection==1;
    for(unsigned t=0;t<2;t++) {
        rules_init(&g);g.phase=NPC_DIALOG;g.region=g.trip_region=0;g.guide_step=5;g.seen=1;
        rules_input(&g,KEY_SELECT);ok &= g.reminder==2;
        g.time=t;g.day=t+1;g.phase=FOCUS;g.selection=1;g.focus_stage=1;
        g.focus_pos=rules_gold_start(&g);rules_input(&g,KEY_A);
        ok &= g.phase==HAPPY && !g.reminder && !!(g.friends[0]&4)==t && !!(g.photo_flags&4)!=t;
    }
    WALK_CHECK("GUIDE-04",ok);
    rules_init(&g);g.phase=FIELD_BOOK;g.region=g.trip_region=0;g.journal_return=PLAY;
    g.location=2;g.seen=259;g.energy=2;g.tide_pass=1;g.alert=1;
    ok=!plan_options(&g) && g.tide_pass==1 && g.energy==2 && g.location==2;
    g.energy=3;ok &= !!(plan_options(&g)&8);
    g.region=g.trip_region=3;g.energy=1;g.seen=0;g.location=0;g.alert=0;
    ok &= (plan_gold_only(&g)&8) && (plan_options(&g)&8);
    g.region=g.trip_region=6;g.time_chain=1;g.time=birds[region_species(6,0)].preferred;
    WALK_CHECK("PLAN-02",ok && plan_options(&g) && g.time_chain==1 && g.energy==1);
    ok=1;
    for(unsigned late=0;late<2;late++) {
        rules_init(&g);g.region=g.map_book=SEA_MAP;g.phase=NPC_DIALOG;g.reply=1;
        rules_input(&g,KEY_START);g.sea_spawn=800;
        for(unsigned i=0;i<2;i++){
            g.flock[i].species=35;g.flock[i].state=SEA_MARK;g.flock[i].size=0;
            g.flock[i].x=16*110;g.flock[i].y=80;g.flock[i].speed=20;
        }
        for(unsigned t=0;t<24;t++) {
            if(t==7 && !late)rules_input(&g,KEY_RIGHT);
            rules_tick(&g,0);
        }
        if(late)rules_input(&g,KEY_RIGHT);
        ok &= g.deck_target==2 && !!deck_ready(&g)!=late;
        rules_input(&g,KEY_A);
        ok &= g.flock[1].state==SEA_TALLIED && g.sea_count==1 && g.deck_stamps==1-late;
    }
    WALK_CHECK("DECK-04",ok);
    return failed;
#undef WALK_CHECK
}
