/* Included after observe(), which takes a specimen through the field camera. */
#include "../src/game/reward.h"
#include "../src/game/sea_geometry.h"
static void campaign_press(GameState *g, unsigned key, unsigned count) {
    while (count--) rules_input(g, key);
}

static void map_from_field(GameState *g) {
    rules_input(g, KEY_SELECT);
    rules_input(g, KEY_B);
}

static void visit_route(GameState *g, unsigned map) {
    rules_input(g, KEY_B);
    for (unsigned i=0; i<REGION_COUNT && g->route_cursor!=map; i++)
        rules_input(g, KEY_DOWN);
    rules_input(g, KEY_A);
}

static int route_geometry(void) {
    for (unsigned map = 0; map < REGION_COUNT; map++) {
        uint16_t explored[6] = {0};
        unsigned start_x = world_guide_x(map)-1, start_y = world_guide_y(map);
        CHECK(world_walkable(map, start_x, start_y));
        explored[start_y] = 1u << start_x;
        unsigned changed;
        do {
            changed = 0;
            for (unsigned y=1; y<=5; y++) for (unsigned x=1; x<=14; x++) {
                unsigned bit=1u<<x;
                if (!world_walkable(map,x,y) || (explored[y]&bit)) continue;
                if ((explored[y]&((bit<<1)|(bit>>1))) || (explored[y-1]&bit) ||
                    (y<5 && (explored[y+1]&bit))) {
                    explored[y] |= bit; changed++;
                }
            }
        } while(changed);
        for (unsigned y=1; y<=5; y++) for (unsigned x=1; x<=14; x++)
            CHECK(world_walkable(map,x,y) == !!(explored[y]&(1u<<x)));
        CHECK(world_walkable(map,world_post_x(map),world_post_y(map)));
        for (unsigned other=0; other<map; other++) {
            unsigned differences=0;
            for (unsigned y=1; y<=5; y++) for (unsigned x=1; x<=14; x++)
                differences += world_walkable(map,x,y) != world_walkable(other,x,y);
            CHECK(differences);
        }
    }
    return 0;
}

static int province_buffs(void) {
    GameState g;
    rules_init(&g);
    begin_walk(&g);
    campaign_press(&g,KEY_RIGHT,3);
    campaign_press(&g,KEY_UP,2);
    campaign_press(&g,KEY_RIGHT,4);
    rules_input(&g,KEY_UP);
    campaign_press(&g,KEY_RIGHT,3);
    rules_input(&g,KEY_A);
    CHECK(g.tide_pass && g.phase==OVERWORLD && !g.badges);
    visit_route(&g,0);
    rules_input(&g,KEY_A);
    rules_input(&g,KEY_START);
    observe(&g,4);
    CHECK(g.energy==7 && !g.tide_pass && (g.badges&(1u<<15)));
    rules_input(&g,KEY_B);
    observe(&g,3);
    rules_input(&g,KEY_B);
    observe(&g,2);
    CHECK(g.stamps==7 && (g.badges&(1u<<13)));

    /* The gate test below earns all unlocks in order. Isolate the four
       districts here to exercise their field effects with ordinary inputs. */
    g.unlocked=11;
    map_from_field(&g);
    visit_route(&g,3);
    rules_input(&g,KEY_A);
    rules_input(&g,KEY_START);
    g.habitat=1;
    CHECK(rules_cost(&g)==1);
    observe(&g,3);
    CHECK(g.energy==DAY_ENERGY);
    g.selection=1;
    unsigned cost=rules_cost(&g);
    perched_input(&g,KEY_A);
    perched_input(&g,KEY_A); /* miss */
    focus_hit(&g);
    CHECK(g.energy==DAY_ENERGY-cost);

    map_from_field(&g);
    visit_route(&g,6);
    rules_input(&g,KEY_A);
    rules_input(&g,KEY_START);
    observe(&g,0); /* dawn tit */
    CHECK(g.time_chain==1 && g.energy==8);
    g.selection=1;
    CHECK(rules_cost(&g)==2); /* the local alert surcharge is waived */
    observe(&g,1); /* sparrowhawk at another time */
    CHECK(g.time_chain==0 && g.energy==6);
    observe(&g,3); /* noon species observed at dawn */
    CHECK(!g.time_chain);

    map_from_field(&g);
    visit_route(&g,9);
    rules_input(&g,KEY_A);
    rules_input(&g,KEY_START);
    for (unsigned i=0;i<5;i++) {
        rules_input(&g,KEY_START); CHECK(g.phase==RESTART_CONFIRM);rules_input(&g,KEY_A);
        g.random_state=1000;
        g.flock_ticks=0;
        rules_input(&g,KEY_A);            /* PLAY -> PAN, the spot rolls */
        g.camera_x=g.bird_x;
        g.camera_y=g.bird_y;
        rules_input(&g,KEY_A);            /* PAN -> the flight watch */
        CHECK(g.phase==FRAMING);
        g.camera_x=g.bird_x;g.camera_y=g.bird_y; /* centre on the found spot */
        rules_input(&g,KEY_A);
        focus_hit(&g);
        CHECK(g.flight_guard && g.flight_count==i+1);
        g.selection=1;
        perched_input(&g,KEY_A);
        press_at(&g,rules_focus_start(&g));
        CHECK(g.follow_left==FOLLOW_STEPS+16);
        unsigned energy=g.energy;
        rules_input(&g,KEY_B);
        CHECK(!g.flight_guard && g.energy==energy);
        perched_input(&g,KEY_A);
        press_at(&g,rules_focus_start(&g));
        rules_input(&g,KEY_B);
        CHECK(g.energy==energy-1);
    }
    CHECK(g.badges&(1u<<6));
    return 0;
}

static int reward_flow(void) {
    GameState g;
    rules_init(&g);begin_walk(&g);
    /* The parting talk appears only after the map is fully cleared. */
    rules_input(&g,KEY_A);rules_input(&g,KEY_START);
    observe(&g,0);observe(&g,4);
    map_from_field(&g);
    rules_input(&g,KEY_A);
    CHECK(g.phase==NPC_DIALOG && g.guide_step==0 && !reward_due(&g));
    rules_input(&g,KEY_B);
    CHECK(g.phase==OVERWORLD);
    rules_input(&g,KEY_A);rules_input(&g,KEY_START);
    observe(&g,8);
    CHECK(g.cleared_mask&1);
    map_from_field(&g);
    CHECK(reward_due(&g));
    rules_input(&g,KEY_A);
    CHECK(g.phase==NPC_DIALOG && g.guide_step==0);
    for (unsigned step=0;step<7;step++) {
        rules_input(&g,KEY_A);
        CHECK(g.phase==NPC_DIALOG && g.guide_step==step+1);
    }
    rules_input(&g,KEY_A); /* accept the gift */
    CHECK(g.phase==REWARD_ANIM && (g.reward_flags&1) && g.pin==PRIZE_PIN_TIDE);
    for (unsigned t=0;t<84;t++) rules_tick(&g,0); /* the keepsake settles and waits */
    CHECK(g.phase==REWARD_ANIM && g.focus_ticks==0);
    rules_input(&g,KEY_A); /* only the player closes the card */
    CHECK(g.phase==OVERWORLD && !reward_due(&g));
    CHECK(!g.bonus_track && !g.filter);
    /* Aborting mid-talk forfeits nothing; the gift can still be claimed. */
    g.reward_flags&=~1u;g.pin=0;
    rules_input(&g,KEY_A);
    CHECK(g.phase==NPC_DIALOG && g.guide_step==0);
    rules_input(&g,KEY_A);rules_input(&g,KEY_A);rules_input(&g,KEY_A);
    CHECK(g.phase==NPC_DIALOG && g.guide_step==3);
    rules_input(&g,KEY_B);
    CHECK(g.phase==OVERWORLD && !(g.reward_flags&1) && !g.pin);
    /* Wardrobe rows appear as prizes arrive. */
    rules_input(&g,KEY_B);rules_input(&g,KEY_SELECT);
    CHECK(g.phase==WARDROBE && reward_pin_count(&g)==1 && reward_filter_count(&g)==1);
    CHECK(g.wardrobe_row<5);
    /* Claim Nanhui, then the PIN row appears and cycles. */
    g.reward_flags|=1;g.pin=PRIZE_PIN_TIDE;
    g.wardrobe_row=5;
    rules_input(&g,KEY_RIGHT);
    CHECK(g.pin==0); /* NONE -> TIDE -> NONE wraps with one unlocked pin */
    rules_input(&g,KEY_RIGHT);
    CHECK(g.pin==PRIZE_PIN_TIDE);
    g.reward_flags|=1u<<3;
    rules_input(&g,KEY_RIGHT);
    CHECK(g.pin==PRIZE_PIN_TEA);
    rules_input(&g,KEY_LEFT);
    CHECK(g.pin==PRIZE_PIN_TIDE);
    /* A lens arrives with Jiangsu: the LENS row joins the list. */
    g.reward_flags|=1u<<2;g.filter=0;
    g.wardrobe_row=6;
    rules_input(&g,KEY_RIGHT);
    CHECK(g.filter==FILTER_SEPIA);
    /* The Jiangxi shirt adds a fifth fabric to the SHIRT row. */
    g.reward_flags|=1u<<4;
    g.wardrobe_row=3;g.shirt=4;
    rules_input(&g,KEY_RIGHT);
    CHECK(g.shirt==0);
    rules_input(&g,KEY_LEFT);
    CHECK(g.shirt==4);
    /* Music prizes flag the maps whose theme changes. */
    g.cleared_mask|=1u<<6;g.reward_flags&=~(1u<<6);
    g.region=6;g.map_book=6;g.map_x=world_guide_x(6);g.map_y=world_guide_y(6);
    g.phase=OVERWORLD;g.bonus_track=0;
    rules_input(&g,KEY_A);
    CHECK(g.phase==NPC_DIALOG && reward_due(&g));
    for (unsigned step=0;step<8;step++) rules_input(&g,KEY_A);
    CHECK(g.phase==REWARD_ANIM && (g.bonus_track&(1u<<6)) && (g.reward_flags&(1u<<6)));
    for (unsigned t=0;t<84;t++) rules_tick(&g,0);
    CHECK(g.phase==REWARD_ANIM);      /* the card waits for a key now */
    rules_input(&g,KEY_A);
    CHECK(g.phase==OVERWORLD);
    return 0;
}

static int pause_flow(void) {
    GameState g;
    rules_init(&g);
    /* R opens the pause menu from the title; the kernel answers the refresh. */
    rules_input(&g,KEY_R);
    CHECK(g.phase==PAUSE && g.pause_return==TITLE && g.menu_row==0 && g.menu_screen==5);
    g.save_request=0;rules_tick(&g,0); /* pretend the kernel answered */
    CHECK(g.menu_screen==0);
    rules_input(&g,KEY_R);
    CHECK(g.phase==TITLE && g.menu_screen==0);
    /* In the field, R pauses and every menu row behaves. */
    begin_walk(&g);
    rules_input(&g,KEY_A);rules_input(&g,KEY_START);
    observe(&g,0);
    rules_input(&g,KEY_R);
    CHECK(g.phase==PAUSE && g.pause_return==PLAY);
    g.save_request=0;rules_tick(&g,0);
    rules_input(&g,KEY_DOWN);rules_input(&g,KEY_DOWN);
    CHECK(g.menu_row==2);
    rules_input(&g,KEY_A); /* open the load list */
    CHECK(g.menu_screen==7 && g.save_request==(4u<<8));
    g.save_request=0;rules_tick(&g,0);
    CHECK(g.menu_screen==2 && g.menu_row==0);
    rules_input(&g,KEY_B); /* back to the pause menu */
    CHECK(g.menu_screen==0);
    for(unsigned i=0;i<7;i++) rules_input(&g,KEY_DOWN); /* past OUTFIT, KEEPSAKES, MUSIC, SOUND */
    CHECK(g.menu_row==7);
    rules_input(&g,KEY_A);
    CHECK(g.menu_screen==MENU_QUIT && !g.save_request);
    rules_input(&g,KEY_START); /* explicit discard */
    CHECK(g.menu_screen==3 && g.save_request==(3u<<8));
    /* Save from an active walk, never from the cover. */
    rules_init(&g);g.phase=OVERWORLD;rules_input(&g,KEY_R);
    g.save_request=0;rules_tick(&g,0);
    rules_input(&g,KEY_DOWN);rules_input(&g,KEY_A);
    CHECK(g.menu_screen==6 && g.save_request==(4u<<8));
    g.save_request=0;rules_tick(&g,0);
    CHECK(g.menu_screen==1);
    rules_input(&g,KEY_DOWN);rules_input(&g,KEY_DOWN);
    CHECK(g.menu_row==2);
    rules_input(&g,KEY_A);
    CHECK(g.menu_screen==3 && g.save_request==((1u<<8)|2));
    g.save_result=0;g.save_request=0;rules_tick(&g,0);
    CHECK(g.menu_screen==0);
    /* Loading an empty slot reports back to the list; success replaces state. */
    rules_input(&g,KEY_DOWN);rules_input(&g,KEY_DOWN);
    rules_input(&g,KEY_A);
    g.save_request=0;rules_tick(&g,0);
    CHECK(g.menu_screen==2);
    rules_input(&g,KEY_A);
    CHECK(g.menu_screen==4 && g.save_request==(2u<<8));
    g.save_result=1;g.save_request=0;rules_tick(&g,0);
    CHECK(g.menu_screen==2 && g.save_result==1);
    rules_input(&g,KEY_B);
    CHECK(g.menu_screen==0 && !g.save_result && g.phase==PAUSE);
    /* R never interrupts the camera phases. */
    rules_init(&g);begin_walk(&g);
    rules_input(&g,KEY_A);rules_input(&g,KEY_START);
    perched_input(&g,KEY_A);
    CHECK(g.phase==FOCUS || g.phase==FRAMING);
    rules_input(&g,KEY_R);
    CHECK(g.phase==FOCUS || g.phase==FRAMING);
    rules_input(&g,KEY_B);
    CHECK(g.phase==PLAY);
    return 0;
}

static int sea_flow(void) {
    GameState g;
    rules_init(&g);begin_walk(&g);
    rules_input(&g,KEY_A);rules_input(&g,KEY_START);
    observe(&g,0);observe(&g,4);observe(&g,8);
    map_from_field(&g);
    CHECK(g.cleared_mask&1);
    /* The wharf needs four signatures; A stays put with a short crew. */
    g.map_x=world_dock_x(0);g.map_y=world_dock_y(0);
    rules_input(&g,KEY_A);
    CHECK(g.phase==SEA_PORT && rules_count(g.crew)==0);
    rules_input(&g,KEY_A);
    CHECK(g.phase==SEA_PORT);
    rules_input(&g,KEY_B);
    CHECK(g.phase==OVERWORLD);
    /* JIU's gift unlocks her signature; the crew offer rides on the talk. */
    g.map_x=world_guide_x(0);g.map_y=world_guide_y(0);
    rules_input(&g,KEY_A);
    for(unsigned step=0;step<8;step++) rules_input(&g,KEY_A);
    CHECK(g.phase==REWARD_ANIM && (g.reward_flags&1) && !(g.crew&1));
    for (unsigned t=0;t<84;t++) rules_tick(&g,0);
    CHECK(g.phase==REWARD_ANIM);
    rules_input(&g,KEY_A);
    CHECK(g.phase==OVERWORLD);
    rules_input(&g,KEY_A);
    for(unsigned step=0;step<6;step++) rules_input(&g,KEY_A);
    CHECK(g.phase==NPC_DIALOG && g.guide_step==6);
    rules_input(&g,KEY_B); /* survey without signing */
    CHECK(g.phase==PLAY && !(g.crew&1));
    map_from_field(&g);
    rules_input(&g,KEY_A);
    for(unsigned step=0;step<6;step++) rules_input(&g,KEY_A);
    CHECK(g.phase==NPC_DIALOG && g.guide_step==6);
    rules_input(&g,KEY_A); /* sign up */
    CHECK(g.phase==PLAY && (g.crew&1));
    /* Three more gifted guides sign the roster, in frontier order. */
    static const uint8_t recruit[]={1,2,3};
    static const uint8_t slots_of[3][5]={{0,1,2,3,0},{0,1,3,4,5},{0,1,2,0,0}};
    static const uint8_t goal_of[3]={4,5,3};
    for(unsigned index=0;index<3;index++) {
        unsigned region=recruit[index];
        map_from_field(&g);
        visit_route(&g,region);
        rules_input(&g,KEY_A);rules_input(&g,KEY_START);
        for(unsigned n=0;n<goal_of[index];n++) {
            unsigned slot=slots_of[index][n];
            unsigned id=region_species(region,slot);
            g.habitat=slot/3;g.selection=slot%3;
            if(birds[id].cost==3)
                while(g.time!=birds[id].preferred && g.day<3) rules_input(&g,KEY_B);
            if(rules_cost(&g)>g.energy) rules_input(&g,KEY_B); /* a fresh day refills */
            observe(&g,slot);
        }
        map_from_field(&g);
        rules_input(&g,KEY_A);
        for(unsigned step=0;step<8;step++) rules_input(&g,KEY_A);
        CHECK(g.phase==REWARD_ANIM && (g.reward_flags&(1u<<region)));
        for (unsigned t=0;t<84;t++) rules_tick(&g,0);
        CHECK(g.phase==REWARD_ANIM);
        rules_input(&g,KEY_A);
        CHECK(g.phase==OVERWORLD);
        rules_input(&g,KEY_A);
        for(unsigned step=0;step<6;step++) rules_input(&g,KEY_A);
        CHECK(g.phase==NPC_DIALOG && g.guide_step==6);
        rules_input(&g,KEY_A);
        CHECK(g.phase==PLAY && (g.crew&(1u<<region)));
    }
    CHECK(rules_count(g.crew)==4);
    /* Four names weigh anchor; the deck becomes the thirteenth walk. */
    map_from_field(&g);
    visit_route(&g,0);
    g.map_x=world_dock_x(0);g.map_y=world_dock_y(0);
    rules_input(&g,KEY_A);
    CHECK(g.phase==SEA_PORT);
    rules_input(&g,KEY_A);
    CHECK(g.phase==OVERWORLD && g.map_book==SEA_MAP && g.region==SEA_MAP);
    CHECK(g.map_x==world_spawn_x(SEA_MAP) && g.map_y==world_spawn_y(SEA_MAP));
    /* The captain opens a seawatch: many birds, two scopes, one long stretch. */
    rules_input(&g,KEY_A);
    CHECK(g.phase==NPC_DIALOG && g.region==SEA_MAP && !reward_due(&g));
    rules_input(&g,KEY_START);
    CHECK(g.phase==SEAWATCH && g.trip_region==SEA_MAP && g.sea_day==1 && g.sea_count==0 && g.scope==0);
    /* The spawner fills the sky at three sizes with deterministic timing. */
    for (unsigned t=0;t<300;t++) rules_tick(&g,0);
    unsigned alive=0;
    for (unsigned i=0;i<SEA_FLOCK;i++) if (g.flock[i].state==SEA_MARK) alive++;
    CHECK(alive>0 && g.sea_clock==300);
    /* The scope toggle is gone: the wide binocular is the only glass. */
    rules_input(&g,KEY_SELECT);
    CHECK(g.scope==0);
    /* Z marks the nearest bird in the wide window. */
    unsigned marks=0;
    for (unsigned t=0;t<4000 && marks<4;t++) {
        rules_tick(&g,0);
        /* Ask the renderer whether a coloured wing pixel is actually inside
           the glass: same glyph, projection, scale and rim as drawing. */
        int hit=0;
        for (unsigned i=0;i<SEA_FLOCK;i++) {
            if (g.flock[i].state!=SEA_MARK) continue;
            if (sea_bird_visible(&g,i)) hit=1;
        }
        if (hit) { rules_input(&g,KEY_A); marks++; }
    }
    CHECK(marks>=4 && g.sea_count==(unsigned)marks && rules_count(g.region_seen[SEA_MAP])>0);
    /* The monocular window only reaches 20 world pixels from the centre. */
    g.scope=1;
    for (unsigned i=0;i<SEA_FLOCK;i++) g.flock[i].state=SEA_GONE;
    g.flock[0].x=(SEA_CENTER_X+40)*16;g.flock[0].y=SEA_CENTER_Y;
    g.flock[0].size=0;g.flock[0].speed=10;g.flock[0].species=30;g.flock[0].state=SEA_MARK;
    unsigned before=g.sea_count;
    rules_input(&g,KEY_A); /* 40px out: beyond the 20px mono window */
    CHECK(g.sea_count==before && g.flock[0].state==SEA_MARK);
    g.flock[0].x=(SEA_CENTER_X+10)*16;
    rules_input(&g,KEY_A); /* 10px in: tallied, species recorded */
    CHECK(g.sea_count==before+1 && g.flock[0].state==SEA_TALLIED && (g.atlas_seen&(1u<<30)));
    /* X ends a session early; the best run carries over. */
    rules_input(&g,KEY_B);
    CHECK(g.sea_day==2 && g.sea_best>=1 && g.phase==SEAWATCH);
    g.flock[0].state=SEA_MARK;rules_input(&g,KEY_A);CHECK(g.sea_count==1);
    rules_input(&g,KEY_B);
    CHECK(g.sea_day==3);
    g.flock[0].state=SEA_MARK;rules_input(&g,KEY_A);CHECK(g.sea_count==1);
    rules_input(&g,KEY_B);
    CHECK(g.phase==RESULTS && (g.cleared_mask&(1u<<SEA_MAP)) && (g.badges&(1u<<16)));
    CHECK(g.finale_ticks==0);          /* the sea deck is not the twelfth province */
    /* All nine sea birds earn the pelagic club badge on the next record. */
    rules_input(&g,KEY_B); /* leave the results for the deck */
    CHECK(g.phase==OVERWORLD && g.map_book==SEA_MAP);
    rules_input(&g,KEY_A);rules_input(&g,KEY_START);
    CHECK(g.phase==SEAWATCH && g.sea_day==1);
    g.atlas_seen|=SEA_BIRD_MASK;
    /* The list is complete, so marking one more bird must light badge 17. */
    g.region_seen[SEA_MAP]=511u;
    unsigned marked=0;
    for (unsigned t=0;t<4000 && !marked;t++) {
        rules_tick(&g,0);
        int hit=0;
        for (unsigned i=0;i<SEA_FLOCK;i++) {
            if (g.flock[i].state!=SEA_MARK) continue;
            int32_t px=g.flock[i].x>>4, dx=px-SEA_CENTER_X, dy=(int32_t)g.flock[i].y-SEA_CENTER_Y;
            if (dx*dx+dy*dy<=SEA_BINOC_R*SEA_BINOC_R) hit=1;
        }
        if (hit) { rules_input(&g,KEY_A); marked=1; }
    }
    CHECK(marked && (g.badges&(1u<<17)));
    rules_input(&g,KEY_B);rules_input(&g,KEY_B);rules_input(&g,KEY_B);
    rules_input(&g,KEY_B); /* finish the voyage and step ashore */
    CHECK(g.phase==OVERWORLD && g.map_book==SEA_MAP);
    /* The gangplank at the stern brings the boat home. */
    g.map_x=13;g.map_y=world_exit_y(SEA_MAP);
    rules_input(&g,KEY_RIGHT);
    CHECK(g.phase==OVERWORLD && g.map_book==0 && g.region==0);
    /* The west edge walks back to the previous map; the sea has no shore. */
    visit_route(&g,1);
    CHECK(g.map_book==1);
    g.map_x=1;g.map_y=world_west_y(1);
    rules_input(&g,KEY_LEFT);
    CHECK(g.phase==OVERWORLD && g.map_book==0 && g.region==0);
    CHECK(!world_walkable(0,0,1)); /* the first map has no west exit */
    CHECK(!world_walkable(SEA_MAP,0,1)); /* and the deck has no shore to walk to */
    return 0;
}

/* The fourth title row opens a free test walk: every shore and the wharf boat
   are open at once, while NEW WALK still teaches the handbook. */
static int test_mode_entry(void) {
    GameState g;
    rules_init(&g);
    rules_input(&g,KEY_UP);
    CHECK(g.menu_row==3);                 /* UP wraps round from the first row */
    rules_input(&g,KEY_DOWN);
    CHECK(g.menu_row==0);
    for (unsigned i=0;i<3;i++) rules_input(&g,KEY_DOWN);
    CHECK(g.menu_row==3);
    rules_input(&g,KEY_A);
    CHECK(g.phase==ROUTES && g.assist==1);
    CHECK(g.tutorial_seen==0);            /* a test walk leaves the handbook alone */
    for (unsigned map=0;map<REGION_COUNT;map++) {
        unsigned guard=0;
        while (g.route_cursor!=map && guard++<REGION_COUNT) rules_input(&g,KEY_RIGHT);
        CHECK(g.route_cursor==map);
        rules_input(&g,KEY_A);
        CHECK(g.phase==OVERWORLD && g.map_book==map);
        rules_input(&g,KEY_B);
        CHECK(g.phase==ROUTES && g.route_cursor==map);
    }
    /* The wharf opens without four signatures, and the deck runs its seawatch. */
    g.phase=OVERWORLD;g.map_book=g.region=0;
    g.map_x=world_dock_x(0);g.map_y=world_dock_y(0)+1;
    rules_input(&g,KEY_A);
    CHECK(g.phase==SEA_PORT);
    rules_input(&g,KEY_A);
    CHECK(g.phase==OVERWORLD && g.map_book==SEA_MAP);
    g.map_x=world_guide_x(SEA_MAP)-1;g.map_y=world_guide_y(SEA_MAP);
    rules_input(&g,KEY_A);
    CHECK(g.phase==NPC_DIALOG && g.region==SEA_MAP);
    rules_input(&g,KEY_START);            /* skip the captain's briefing */
    CHECK(g.phase==SEAWATCH);
    /* Without the flag the same wharf still demands a crew, and NEW WALK is untouched. */
    rules_init(&g);
    begin_walk(&g);
    CHECK(g.phase==OVERWORLD && !g.assist);
    g.map_x=world_dock_x(0);g.map_y=world_dock_y(0)+1;
    rules_input(&g,KEY_A);
    CHECK(g.phase==SEA_PORT);
    rules_input(&g,KEY_A);
    CHECK(g.phase==SEA_PORT && g.map_book==0);
    rules_init(&g);
    rules_input(&g,KEY_A);
    CHECK(g.phase==WARDROBE);
    rules_input(&g,KEY_A);
    CHECK(g.phase==TUTORIAL);
    return 0;
}

static int finale_playthrough(void) {
    GameState g;
    rules_init(&g);
    g.phase=OVERWORLD;
    g.region=g.map_book=11;g.finale_played=1;
    g.finale_ticks=FINALE_TICKS;
    rules_tick(&g,0);
    CHECK(g.phase==FINALE);
    for (unsigned t=0;t<FINALE_TICKS+4 && g.phase==FINALE;t++) rules_tick(&g,0);
    CHECK(g.phase==OVERWORLD && g.finale_ticks==0 && g.map_book==11 && g.region==11);
    rules_input(&g,KEY_B);
    CHECK(g.phase==ROUTES);
    return 0;
}

static int campaign_tests(void) {
    GameState g;
    unsigned code[] = {KEY_UP,KEY_UP,KEY_DOWN,KEY_DOWN,KEY_LEFT,KEY_RIGHT,
                       KEY_LEFT,KEY_RIGHT,KEY_A,KEY_A,KEY_B,KEY_B};
    int failure = route_geometry();
    if (failure) return failure;
    failure = test_mode_entry();
    if (failure) return failure;
    failure = finale_playthrough();
    if (failure) return failure;
    failure = province_buffs();
    if (failure) return failure;
    failure = reward_flow();
    if (failure) return failure;
    failure = pause_flow();
    if (failure) return failure;
    failure = sea_flow();
    if (failure) return failure;
    rules_init(&g);
    for (unsigned i=0; i<12; i++) {
        rules_input(&g,code[i]);
        CHECK(g.phase == TITLE && g.assist == (i==11));
    }
    CHECK(!g.cleared_mask && !g.atlas_seen && !g.badges && !g.unlocked);
    begin_walk(&g);
    visit_route(&g,11);
    CHECK(g.map_book == 11 && !g.cleared_mask && !g.badges);
    rules_input(&g,KEY_A);
    rules_input(&g,KEY_START);
    CHECK(g.phase == PLAY && rules_cost(&g)==0);
    map_from_field(&g);
    rules_input(&g,KEY_START);
    CHECK(g.phase == ACHIEVEMENTS);
    rules_input(&g,KEY_LEFT);
    CHECK(g.badge_page == 4);
    for (unsigned i=0; i<12; i++) rules_input(&g,code[i]);
    CHECK(!g.assist && g.phase==ACHIEVEMENTS && g.map_book==0 && !g.badges);
    rules_input(&g,KEY_B);
    CHECK(g.phase == OVERWORLD);
    rules_init(&g);
    begin_walk(&g);
    CHECK(g.phase == OVERWORLD && g.map_x == 2 && g.map_y == 4);
    rules_input(&g,KEY_UP);
    CHECK(g.map_x == 2 && g.map_y == 4 && g.facing == 3);
    visit_route(&g,1);
    CHECK(g.phase == ROUTES && g.map_book == 0);
    rules_input(&g,KEY_B);
    rules_input(&g,KEY_SELECT);
    rules_input(&g,KEY_LEFT);
    CHECK(g.atlas_page == (SPECIES_COUNT-1)/6 && g.journal_return == OVERWORLD);
    rules_input(&g,KEY_SELECT);
    for (unsigned region=0; region<REGION_COUNT; region++) {
        visit_route(&g,region);
        CHECK(g.phase == OVERWORLD && g.map_book == region);
        rules_input(&g,KEY_A);
        CHECK(g.phase == NPC_DIALOG && g.region == region);
        rules_input(&g,KEY_B);
        rules_input(&g,KEY_A);
        rules_input(&g,KEY_START);
        CHECK(g.phase == PLAY && g.trip_region == region && !g.seen);
        unsigned boss = campaign_boss_slot(region);
        unsigned count = 0;
        /* Record ordinary species first to prove distinct finds alone cannot
           open a boss gate. Capture every local species to verify atlas coverage. */
        for (unsigned n=0; n<9; n++) {
            unsigned slot = (n+boss+1)%9;
            unsigned id = region_species(region,slot);
            CHECK(id < SPECIES_COUNT);
            rules_input(&g,KEY_START); CHECK(g.phase==RESTART_CONFIRM);rules_input(&g,KEY_A);
            campaign_press(&g,KEY_B,birds[id].preferred);
            if (slot == boss) {
                /* Record an imperfect boss shot. A fresh outing must allow
                   another attempt and its later qualification must persist. */
                g.habitat=slot/3; g.selection=slot%3;
                perched_input(&g,KEY_A);
                perched_input(&g,KEY_A);
                focus_hit(&g);
                CHECK(g.phase==PLAY && !(g.boss_mask&(1u<<region)));
                rules_input(&g,KEY_START); CHECK(g.phase==RESTART_CONFIRM);rules_input(&g,KEY_A);
                campaign_press(&g,KEY_B,birds[id].preferred);
            }
            if (region == 11 && slot == boss) {
                observe(&g,slot);
                CHECK(!(g.boss_mask&(1u<<region)));
                rules_input(&g,KEY_START); CHECK(g.phase==RESTART_CONFIRM);rules_input(&g,KEY_A);
                campaign_press(&g,KEY_B,birds[id].preferred);
                g.habitat=slot/3; g.selection=slot%3;
                /* Seed a flying encounter and align the camera through its
                   ordinary framing input before taking the two shutter shots. */
                g.random_state=1000;
                g.flock_ticks=0;
                rules_input(&g,KEY_A);            /* PLAY -> PAN, the spot rolls */
                g.camera_x=g.bird_x;
                g.camera_y=g.bird_y;
                rules_input(&g,KEY_A);            /* PAN -> the flight watch */
                CHECK(g.phase==FRAMING);
                g.camera_x=g.bird_x;g.camera_y=g.bird_y;
                rules_input(&g,KEY_A);
                CHECK(g.phase==FOCUS && g.airborne);
                focus_hit(&g);
            } else observe(&g,slot);
            ++count;
            CHECK(g.phase==PLAY && g.seen==(1u<<slot));
            CHECK(g.atlas_seen&(1u<<id));
            CHECK(rules_count(g.region_seen[region])==count);
            CHECK(!!(g.cleared_mask&(1u<<region)) ==
                  (count>=campaign_goal(region) && (boss==9 || slot==boss)));
            if (count==1) {
                unsigned day=g.day, score=g.score;
                map_from_field(&g);
                rules_input(&g,KEY_A);
                rules_input(&g,KEY_START);
                CHECK(g.phase==PLAY && g.day==day && g.score==score);
            }
        }
        CHECK(g.unlocked == (region+1<REGION_COUNT ? region+1 : region));
        map_from_field(&g);
    }
    CHECK(g.cleared_mask==(1u<<REGION_COUNT)-1 && g.atlas_seen==(1u<<30)-1); /* the 12-map tour never sails */
    /* Every land badge except the 39-species atlas, which needs the sea. */
    CHECK((g.badges & 0x1fb7)==0x1fb7);
    CHECK(g.badges & (1u<<14));
    return 0;
}
