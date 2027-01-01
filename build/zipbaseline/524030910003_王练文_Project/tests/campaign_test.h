/* Included after observe(), which takes a specimen through the field camera. */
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
            for (unsigned y=1; y<=5; y++) for (unsigned x=1; x<=13; x++) {
                unsigned bit=1u<<x;
                if (!world_walkable(map,x,y) || (explored[y]&bit)) continue;
                if ((explored[y]&((bit<<1)|(bit>>1))) || (explored[y-1]&bit) ||
                    (y<5 && (explored[y+1]&bit))) {
                    explored[y] |= bit; changed++;
                }
            }
        } while(changed);
        for (unsigned y=1; y<=5; y++) for (unsigned x=1; x<=13; x++)
            CHECK(world_walkable(map,x,y) == !!(explored[y]&(1u<<x)));
        CHECK(world_walkable(map,world_post_x(map),world_post_y(map)));
        for (unsigned other=0; other<map; other++) {
            unsigned differences=0;
            for (unsigned y=1; y<=5; y++) for (unsigned x=1; x<=13; x++)
                differences += world_walkable(map,x,y) != world_walkable(other,x,y);
            CHECK(differences);
        }
    }
    return 0;
}

static int province_buffs(void) {
    GameState g;
    rules_init(&g);
    rules_input(&g,KEY_START);
    campaign_press(&g,KEY_RIGHT,3);
    campaign_press(&g,KEY_UP,2);
    campaign_press(&g,KEY_RIGHT,4);
    rules_input(&g,KEY_UP);
    campaign_press(&g,KEY_RIGHT,3);
    rules_input(&g,KEY_A);
    CHECK(g.tide_pass && g.phase==OVERWORLD && !g.badges);
    visit_route(&g,0);
    rules_input(&g,KEY_A);
    rules_input(&g,KEY_A);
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
    rules_input(&g,KEY_A);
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
    rules_input(&g,KEY_A);
    observe(&g,0); /* dawn */
    CHECK(g.time_chain==1 && g.energy==8);
    g.selection=1;
    CHECK(rules_cost(&g)==1); /* the local alert surcharge is waived */
    observe(&g,1); /* also dawn */
    CHECK(g.time_chain==0 && g.energy==9);
    observe(&g,3); /* noon species observed at dawn */
    CHECK(!g.time_chain);

    map_from_field(&g);
    visit_route(&g,9);
    rules_input(&g,KEY_A);
    rules_input(&g,KEY_A);
    for (unsigned i=0;i<5;i++) {
        rules_input(&g,KEY_START);
        g.random_state=1000;
        rules_input(&g,KEY_A);
        CHECK(g.phase==FRAMING);
        campaign_press(&g,KEY_RIGHT,10);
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

static int campaign_tests(void) {
    GameState g;
    unsigned code[] = {KEY_UP,KEY_UP,KEY_DOWN,KEY_DOWN,KEY_LEFT,KEY_RIGHT,
                       KEY_LEFT,KEY_RIGHT,KEY_A,KEY_A,KEY_B,KEY_B};
    int failure = route_geometry();
    if (failure) return failure;
    failure = province_buffs();
    if (failure) return failure;
    rules_init(&g);
    for (unsigned i=0; i<12; i++) {
        rules_input(&g,code[i]);
        CHECK(g.phase == TITLE && g.assist == (i==11));
    }
    CHECK(!g.cleared_mask && !g.atlas_seen && !g.badges && !g.unlocked);
    rules_input(&g,KEY_START);
    visit_route(&g,11);
    CHECK(g.map_book == 11 && !g.cleared_mask && !g.badges);
    rules_input(&g,KEY_A);
    rules_input(&g,KEY_A);
    CHECK(g.phase == PLAY && rules_cost(&g)==0);
    map_from_field(&g);
    rules_input(&g,KEY_START);
    CHECK(g.phase == ACHIEVEMENTS);
    rules_input(&g,KEY_LEFT);
    CHECK(g.badge_page == 3);
    for (unsigned i=0; i<12; i++) rules_input(&g,code[i]);
    CHECK(!g.assist && g.phase==ACHIEVEMENTS && g.map_book==0 && !g.badges);
    rules_input(&g,KEY_B);
    CHECK(g.phase == OVERWORLD);
    rules_init(&g);
    rules_input(&g,KEY_A);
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
        rules_input(&g,KEY_A);
        CHECK(g.phase == PLAY && g.trip_region == region && !g.seen);
        unsigned boss = campaign_boss_slot(region);
        unsigned count = 0;
        /* Record ordinary species first to prove distinct finds alone cannot
           open a boss gate. Capture every local species to verify atlas coverage. */
        for (unsigned n=0; n<9; n++) {
            unsigned slot = (n+boss+1)%9;
            unsigned id = region_species(region,slot);
            CHECK(id < SPECIES_COUNT);
            rules_input(&g,KEY_START);
            campaign_press(&g,KEY_B,birds[id].preferred);
            if (slot == boss) {
                /* Record an imperfect boss shot. A fresh outing must allow
                   another attempt and its later qualification must persist. */
                g.habitat=slot/3; g.selection=slot%3;
                perched_input(&g,KEY_A);
                perched_input(&g,KEY_A);
                focus_hit(&g);
                CHECK(g.phase==PLAY && !(g.boss_mask&(1u<<region)));
                rules_input(&g,KEY_START);
                campaign_press(&g,KEY_B,birds[id].preferred);
            }
            if (region == 11 && slot == boss) {
                observe(&g,slot);
                CHECK(!(g.boss_mask&(1u<<region)));
                rules_input(&g,KEY_START);
                campaign_press(&g,KEY_B,birds[id].preferred);
                g.habitat=slot/3; g.selection=slot%3;
                /* Seed a flying encounter and align the camera through its
                   ordinary framing input before taking the two shutter shots. */
                g.random_state=1000;
                rules_input(&g,KEY_A);
                CHECK(g.phase==FRAMING);
                campaign_press(&g,KEY_RIGHT,10);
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
                rules_input(&g,KEY_A);
                CHECK(g.phase==PLAY && g.day==day && g.score==score);
            }
        }
        CHECK(g.unlocked == (region+1<REGION_COUNT ? region+1 : region));
        map_from_field(&g);
    }
    CHECK(g.cleared_mask==(1u<<REGION_COUNT)-1 && g.atlas_seen==(1u<<SPECIES_COUNT)-1);
    CHECK((g.badges & 0x1fbf)==0x1fbf);
    CHECK(g.badges & (1u<<14));
    return 0;
}
