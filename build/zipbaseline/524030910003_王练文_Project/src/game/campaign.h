/* Included by rules.c after the basic field helpers and reset_trip. */
#include "campaign_rules_data.h"

static void map_arrival(volatile GameState *g, unsigned map) {
    g->region = map;
    g->map_book = map;
    g->map_x = world_spawn_x(map);
    g->map_y = world_spawn_y(map);
    g->facing = 2;
}

static void campaign_init(volatile GameState *g) {
    g->unlocked = 0;
    g->trip_region = REGION_COUNT;
    g->atlas_seen = g->atlas_page = g->cleared_mask = 0;
    g->badges = g->boss_mask = g->badge_page = g->route_cursor = 0;
    g->assist = g->cheat_step = g->tide_pass = 0;
    g->time_chain = g->flight_guard = g->clean_count = g->flight_count = 0;
    g->journal_return = OVERWORLD;
    for (unsigned i=0; i<REGION_COUNT; i++) g->region_seen[i] = 0;
    map_arrival(g, 0);
}

unsigned campaign_cost(const volatile GameState *g, unsigned base) {
    if (g->assist) return 0;
    unsigned district = g->region / 3;
    if (g->location != g->habitat) {
        if (district == 1 || (district == 0 && g->tide_pass)) return base;
        return base + 1;
    }
    unsigned alert = g->alert;
    if (district == 2 && alert) alert--;
    return base + alert;
}

unsigned campaign_focus_width(const volatile GameState *g, unsigned width) {
    unsigned deduction = g->region / 3 + g->region % 3 + campaign_boss_target(g);
    return width > deduction + 3 ? width - deduction : 3;
}

unsigned campaign_follow_time(const volatile GameState *g) {
    unsigned district = g->region / 3;
    unsigned steps = FOLLOW_STEPS + (district == 3 ? 16 : 0);
    if (campaign_boss_target(g)) steps -= 12 + 4 * district;
    return steps;
}

int campaign_penalty(volatile GameState *g) {
    if (g->assist) return 0;
    if (g->region / 3 == 3 && g->flight_guard) {
        g->flight_guard = 0;
        return 0;
    }
    return 1;
}

static void gain_energy(volatile GameState *g, unsigned amount) {
    g->energy += amount;
    if (g->energy > DAY_ENERGY) g->energy = DAY_ENERGY;
}

static void campaign_record(volatile GameState *g, unsigned slot) {
    const unsigned map = g->region, district = map / 3;
    const unsigned species = region_species(map, slot);
    const unsigned gold = rules_gold_start(g);
    int clean = !g->focus_misses;
    int centered = clean && g->focus_pos >= gold && g->focus_pos < gold + 2;
    unsigned map_bit = 1u << map;
    g->region_seen[map] |= 1u << slot;
    g->atlas_seen |= 1u << species;
    if (clean) g->clean_count++;
    if (g->airborne) g->flight_count++;

    switch (district) {
    case 0:
        if (g->tide_pass && g->habitat != g->location) {
            g->tide_pass = 0;
            g->badges |= 1u << 15;
        }
        break;
    case 1:
        if (centered) gain_energy(g, 1);
        break;
    case 2:
        if (birds[species].preferred == g->time) {
            if (++g->time_chain == 2) {
                gain_energy(g, 2);
                g->time_chain = 0;
            }
        } else g->time_chain = 0;
        break;
    case 3:
        if (clean && g->airborne) g->flight_guard = 1;
        break;
    }
    unsigned boss = campaign_boss_slot(map);
    if (slot == boss && centered && (map != 11 || g->airborne)) {
        g->boss_mask |= map_bit;
        g->badges |= 1u << (8 + district);
    }
    if (rules_count(g->region_seen[map]) >= campaign_goal(map) &&
        (boss == 9 || (g->boss_mask & map_bit))) {
        g->cleared_mask |= map_bit;
        /* Assist allows an out-of-order visit. Only a contiguous run of
           genuine clears advances the route frontier. */
        while (g->unlocked+1 < REGION_COUNT && (g->cleared_mask & (1u<<g->unlocked)))
            g->unlocked++;
    }

    unsigned total = rules_count(g->atlas_seen);
    g->badges |= 1u;
    if (total >= 10) g->badges |= 1u << 1;
    if (total >= 20) g->badges |= 1u << 2;
    if (total == SPECIES_COUNT) g->badges |= 1u << 3;
    unsigned galliformes = species_galliform_mask();
    if ((g->atlas_seen & galliformes) == galliformes) g->badges |= 1u << 4;
    if (g->clean_count >= 10) g->badges |= 1u << 5;
    if (g->flight_count >= 5) g->badges |= 1u << 6;
    if (g->region_seen[map] == 511) g->badges |= 1u << 7;
    if (g->cleared_mask == (1u << REGION_COUNT)-1) g->badges |= 1u << 12;
    if (centered && slot == rules_subject(g) && (g->stamps | (1u << (g->day-1))) == 7)
        g->badges |= 1u << 13;
    if (centered && g->airborne) g->badges |= 1u << 14;
}

static void start_trip(volatile GameState *g) {
    reset_trip(g);
    g->time_chain = g->flight_guard = 0;
    g->trip_region = g->region;
    g->phase = PLAY;
}

/* Title and badge pages accept a complete sequence. Consume its A/B suffix
   so the title cannot launch, or the badge screen close, partway through. */
static int assist_code(volatile GameState *g, unsigned keys) {
    static const uint8_t sequence[] = {
        KEY_UP, KEY_UP, KEY_DOWN, KEY_DOWN, KEY_LEFT, KEY_RIGHT,
        KEY_LEFT, KEY_RIGHT, KEY_A, KEY_A, KEY_B, KEY_B
    };
    unsigned step = g->cheat_step;
    if (keys == sequence[step]) {
        if (++step == sizeof(sequence)) {
            g->cheat_step = 0;
            g->assist ^= 1;
            if (!g->assist && g->map_book > g->unlocked)
                map_arrival(g, g->unlocked);
            return 1;
        }
        g->cheat_step = step;
        return step >= 9;
    }
    g->cheat_step = keys == KEY_UP ? (step == 2 ? 2 : 1) : 0;
    return 0;
}

static int beside(const volatile GameState *g, unsigned x, unsigned y) {
    int dx = (int)g->map_x-(int)x, dy = (int)g->map_y-(int)y;
    return dx*dx+dy*dy <= 1;
}

static unsigned page_after(unsigned index, unsigned keys, unsigned count) {
    if (keys & (KEY_LEFT | KEY_UP)) return index ? index-1 : count-1;
    return index+1 == count ? 0 : index+1;
}

static int map_input(volatile GameState *g, unsigned keys) {
    unsigned map = g->map_book;
    if (keys & KEY_START) {
        g->cheat_step = 0;
        g->phase = ACHIEVEMENTS;
        return 1;
    }
    if (keys & KEY_B) {
        g->route_cursor = map;
        g->phase = ROUTES;
        return 1;
    }
    if (keys & KEY_A) {
        if (beside(g,world_guide_x(map),world_guide_y(map))) {
            g->region = map;
            g->phase = NPC_DIALOG;
            return 1;
        }
        if (map < 3 && beside(g,world_post_x(map),world_post_y(map))) {
            g->tide_pass = 1;
            return 1;
        }
        return 0;
    }
    unsigned x = g->map_x, y = g->map_y;
    if (keys & KEY_LEFT) { g->facing = 1; x--; }
    else if (keys & KEY_RIGHT) { g->facing = 2; x++; }
    else if (keys & KEY_UP) { g->facing = 3; y--; }
    else if (keys & KEY_DOWN) { g->facing = 0; y++; }
    else return 0;
    if (world_walkable(map,x,y)) { g->map_x=x; g->map_y=y; }
    return 1;
}

/* Return -1 to delegate an ordinary field/camera input to rules_input. */
static int campaign_input(volatile GameState *g, unsigned keys) {
    const unsigned page_keys = KEY_LEFT | KEY_RIGHT | KEY_UP | KEY_DOWN;
    if ((g->phase == TITLE || g->phase == ACHIEVEMENTS) && assist_code(g, keys))
        return 1;
    if (g->phase == TITLE) {
        if (!(keys & (KEY_A | KEY_START))) return 0;
        g->cheat_step = 0;
        g->phase = OVERWORLD;
        return 1;
    }
    if ((g->phase == OVERWORLD || g->phase == PLAY) && (keys & KEY_SELECT)) {
        g->journal_return = g->phase;
        g->phase = JOURNAL;
        return 1;
    }
    if (g->phase == JOURNAL || g->phase == ACHIEVEMENTS) {
        if (keys & KEY_B) g->phase = OVERWORLD;
        else if (keys & KEY_SELECT)
            g->phase = g->phase == JOURNAL ? g->journal_return : OVERWORLD;
        else if (keys & (page_keys|KEY_A)) {
            if (g->phase == JOURNAL)
                g->atlas_page = page_after(g->atlas_page,keys,(SPECIES_COUNT+5)/6);
            else g->badge_page = page_after(g->badge_page,keys,4);
        } else return 0;
        return 1;
    }
    if (g->phase == OVERWORLD) return map_input(g, keys);
    if (g->phase == ROUTES) {
        if (keys & KEY_B) g->phase = OVERWORLD;
        else if (keys & KEY_A) {
            if (g->route_cursor > g->unlocked && !g->assist) return 0;
            map_arrival(g,g->route_cursor);
            g->phase = OVERWORLD;
        } else if (keys & page_keys) g->route_cursor = page_after(g->route_cursor,keys,REGION_COUNT);
        else return 0;
        return 1;
    }
    if (g->phase == NPC_DIALOG) {
        if (keys & KEY_B) g->phase = OVERWORLD;
        else if (keys & KEY_A) {
            if (g->trip_region != g->region) start_trip(g);
            else g->phase = PLAY;
        } else return 0;
        return 1;
    }
    if (keys & KEY_START) { start_trip(g); return 1; }
    if (g->phase == RESULTS) {
        if (!(keys & KEY_B)) return 0;
        g->trip_region = REGION_COUNT;
        g->phase = OVERWORLD;
        return 1;
    }
    return -1;
}
