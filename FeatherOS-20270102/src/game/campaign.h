/* Included by rules.c after the basic field helpers and reset_trip. */
#include "campaign_rules_data.h"

static void map_arrival(volatile GameState *g, unsigned map) {
    g->region = map;
    g->map_book = map;
    g->map_x = world_spawn_x(map);
    g->map_y = world_spawn_y(map);
    g->facing = 2;
    g->world_ticks = g->flush_ticks = g->encounter = 0;
    g->wild_slot = g->start_habitat = 0;
    g->notice = MAP_NOTICE_NONE;
}

static void campaign_init(volatile GameState *g) {
    g->unlocked = 0;
    g->trip_region = REGION_COUNT+1; /* no trip; 13 sits past the twelve shores and the sea */
    g->atlas_seen = g->atlas_high = g->atlas_page = g->cleared_mask = 0;
    for (unsigned i=0;i<4;i++) g->sound_queue[i]=0;
    g->badges = g->boss_mask = g->badge_page = g->route_cursor = 0;
    g->assist = g->cheat_step = g->tide_pass = 0;
    g->time_chain = g->flight_guard = g->clean_count = g->flight_count = 0;
    g->journal_return = OVERWORLD;
    g->crew = 0;
    for (unsigned i=0; i<=SEA_MAP; i++) g->region_seen[i] = 0;
    map_arrival(g, 0);
}

/* Charge exactly the same price on the map, in the field and in plan previews. */
static int hide_discount(const volatile GameState *g,unsigned habitat) {
    unsigned d=g->region/3;
    if(!g->hide_pass || g->assist || g->region>=REGION_COUNT)return 0;
    if(d==1)return habitat==g->location && g->alert!=0;
    return habitat!=g->location && !(d==0 && g->tide_pass);
}
static unsigned field_price(const volatile GameState *g,unsigned habitat,unsigned base) {
    if(g->assist)return 0;
    unsigned district=g->region/3;
    if(hide_discount(g,habitat))return base;
    if(g->location!=habitat)return base+(district!=1 && !(district==0 && g->tide_pass));
    return base+g->alert-(district==2 && g->alert);
}
unsigned campaign_cost(const volatile GameState *g, unsigned base) {
    return field_price(g,g->habitat,base);
}
/* Quote the request card without moving the live selector or copying a
   whole game state onto the cartridge stack. */
unsigned campaign_slot_cost(const volatile GameState *g,unsigned slot) {
    if(g->region>=REGION_COUNT || slot>=9)return 0;
    return field_price(g,slot/3,birds[region_species(g->region,slot)].cost);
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

/* Shared by a real shutter and the two-photo plan preview. */
static void shot_resources(volatile GameState *g,unsigned species,int centered) {
    if(hide_discount(g,g->habitat))g->hide_pass=0;
    g->alert=g->habitat==g->location?(g->alert<2?g->alert+1:2):1;
    switch (g->region / 3) {
    case 0:
        if (!g->assist && g->tide_pass && g->habitat != g->location) {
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
        break;
    }
    g->location=g->habitat;
}

static void campaign_record(volatile GameState *g, unsigned slot) {
    const unsigned map = g->region, district = map / 3;
    const unsigned species = region_species(map, slot);
    const unsigned gold = rules_gold_start(g);
    int clean = !g->focus_misses;
    int centered = clean && g->focus_pos >= gold && g->focus_pos < gold + 2;
    unsigned map_bit = 1u << map;
    g->region_seen[map] |= 1u << slot;
    if(species<32) g->atlas_seen |= 1u << species;
    else g->atlas_high |= 1u << (species-32);
    if (clean) g->clean_count++;
    if (g->airborne) g->flight_count++;

    shot_resources(g,species,centered);
    if(district==3 && clean && g->airborne)g->flight_guard=1;
    unsigned boss = campaign_boss_slot(map);
    if (slot == boss && centered && (map != 11 || g->airborne)) {
        g->boss_mask |= map_bit;
        g->badges |= 1u << (8 + district);
    }
    if (rules_count(g->region_seen[map]) >= campaign_goal(map) &&
        (boss == 9 || (g->boss_mask & map_bit))) {
        int was_cleared = (g->cleared_mask & map_bit) != 0;
        g->cleared_mask |= map_bit;
        /* The last province ends the walk: a closing celebration plays once
           the field is left, and it hands the walker to the wharf. */
        if (map == REGION_COUNT-1 && !was_cleared) {
            g->finale_ticks = FINALE_TICKS;
            g->finale_played = 1;
        }
        /* Assist allows an out-of-order visit. Only a contiguous run of
           genuine clears advances the route frontier. */
        while (g->unlocked+1 < REGION_COUNT && (g->cleared_mask & (1u<<g->unlocked)))
            g->unlocked++;
    }

    atlas_badges(g);
    unsigned galliformes = species_galliform_mask();
    if ((g->atlas_seen & galliformes) == galliformes) g->badges |= 1u << 4;
    if (g->clean_count >= 10) g->badges |= 1u << 5;
    if (g->flight_count >= 5) g->badges |= 1u << 6;
    if (g->region_seen[map] == 511) g->badges |= 1u << 7;
    if ((g->cleared_mask & LAND_MASK) == LAND_MASK) g->badges |= 1u << 12;
    if (centered && slot == rules_subject(g) && (g->stamps | (1u << (g->day-1))) == 7)
        g->badges |= 1u << 13;
    if (centered && g->airborne) g->badges |= 1u << 14;
    if (g->cleared_mask & (1u << SEA_MAP)) g->badges |= 1u << 16;
    if (g->region_seen[SEA_MAP] == 511u) g->badges |= 1u << 17;
}

static void start_trip(volatile GameState *g) {
    /* A booking lasts one survey. Simply changing maps doesn't start a
       survey. Personal requests survive both travel and restarts. */
    g->reminder=0;
    reset_trip(g);
    g->time_chain = g->flight_guard = 0;
    g->trip_region = g->region;
    g->hide_pass=(g->hide_found>>g->region)&1u;
    expedition_start(g);
    if (g->region==SEA_MAP) {
        /* The boat runs a seawatch instead of the classic field: many birds
           over three sessions, one mark qualifies a session. */
        g->phase=SEAWATCH;
        g->scope=0;g->sea_day=1;g->sea_clock=0;g->sea_count=0;g->sea_best=0;g->sea_spawn=24;
        g->sea_pan=0;g->sea_mark_ticks=0;g->sea_event=0;g->sea_event_clock=0;
        for (unsigned i=0;i<SEA_FLOCK;i++) g->flock[i].state=SEA_GONE;
    } else {
        g->phase = PLAY;
        /* Every so often a flock crosses the field: snap it for a bonus. */
        g->random_state=g->random_state*1664525u+1013904223u;
        if ((g->random_state>>24)<51) g->flock_ticks=96;
    }
}

#include "guide_rules.h"
#include "bond_rules.h"

/* Title and badge pages accept a complete sequence. Consume its A/B suffix
   so the title cannot launch, or the badge screen close, partway through. */
static int assist_code(volatile GameState *g, unsigned keys) {
    static const uint8_t sequence[] = {
        KEY_UP, KEY_UP, KEY_DOWN, KEY_DOWN, KEY_LEFT, KEY_RIGHT,
        KEY_LEFT, KEY_RIGHT, KEY_A, KEY_A, KEY_B, KEY_B
    };
    unsigned step = g->cheat_step;
    /* The whole code must arrive quickly: stray arrows from ordinary play
       must not quietly build the prefix and eat the next Z Z X X. */
    if (step && g->game_ticks - g->cheat_ticks > 30) { g->cheat_step=0; step=0; }
    if (step == 5 && (keys&KEY_LEFT)) { g->cheat_step=12; g->cheat_ticks=g->game_ticks; return 0; }
    if (step == 12 && (keys&KEY_RIGHT)) { g->cheat_step=7; g->cheat_ticks=g->game_ticks; return 0; }
    if (step < sizeof(sequence) && (keys & sequence[step])) {
        /* One step per frame; extra bits from fast entry are forgiven so the
           twelve-key code works while playing, not just on a menu screen. */
        g->cheat_ticks=g->game_ticks;
        if (++step == sizeof(sequence)) {
            g->cheat_step = 0;
            g->assist ^= 1;
            sound(g,FX_FREE);
            if (!g->assist && g->map_book > g->unlocked) {
                map_arrival(g, g->unlocked);
                if(g->phase==PLAY) start_trip(g);
            }
            return 1;
        }
        g->cheat_step = step;
        return step >= 9;
    }
    g->cheat_step = (keys&KEY_UP) ? (step == 2 ? 2 : 1) : 0;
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

/* The bird visible beside a perch is the bird an observer actually gets.
   A flushed bird stays identifiable until the observer leaves its habitat.
   Trip sightings and watch time select from the province's real catalog. */
unsigned world_perch_slot(const volatile GameState *g,unsigned habitat) {
    unsigned map=g->map_book, start=(map+(g->world_ticks>>9))%3;
    unsigned same_trip=g->trip_region==map;
    unsigned time=same_trip?g->time:0,seen=same_trip?g->seen:0;
    if((g->encounter==habitat+1 || g->flush_ticks) && g->wild_slot<9 &&
       g->wild_slot/3==habitat && !(seen&(1u<<g->wild_slot))) {
        unsigned saved=region_species(map,g->wild_slot);
        if(!species_is_guest(saved) && (birds[saved].cost!=3 || birds[saved].preferred==time))
            return g->wild_slot;
    }
    unsigned fallback=habitat*3;
    for(unsigned i=0;i<3;i++) {
        unsigned slot=habitat*3+(start+i)%3;
        unsigned id=region_species(map,slot);
        if(species_is_guest(id))continue;
        const Bird *b=&birds[id];
        if(b->cost==3 && b->preferred!=time) continue;
        if(!(seen&(1u<<slot))) return slot;
        fallback=slot;
    }
    return fallback;
}

int world_tick(volatile GameState *g) {
    if(g->phase!=OVERWORLD) return 0;
    /* The last province is also the last shore. Finishing its survey starts
       the closing celebration even when the province seal was already in
       hand, so a test-mode jump straight to Liaoning still reaches the end. */
    if (!g->finale_played && g->region==REGION_COUNT-1 &&
        (g->cleared_mask&(1u<<(REGION_COUNT-1)))) {
        g->finale_played=1; g->finale_ticks=FINALE_TICKS; g->phase=FINALE;
        return 1;
    }
    g->world_ticks++;
    if((g->world_ticks&511u)==128 || (g->world_ticks&511u)==224) sound(g,FX_CALL);
    if(g->flush_ticks && --g->flush_ticks==0) return 1;
    return (g->world_ticks&7u)==0;
}

/* On shared tiles only a deliberate step towards the perch targets a bird.
 * Returning from the atlas checks the trip again, including time restrictions. */
static int aimed_at_perch(const volatile GameState *g,unsigned h) {
    unsigned m=g->map_book;
    if(!((m==0 && beside(g,world_dock_x(m),world_dock_y(m))) ||
         (m<3 && beside(g,world_post_x(m),world_post_y(m)))))return 1;
    int x=(int)g->map_x+(g->facing==2)-(g->facing==1);
    int y=(int)g->map_y+(g->facing==0)-(g->facing==3);
    return x==(int)world_perch_x(m,h) && y==(int)world_perch_y(m,h);
}
int world_observe_here(const volatile GameState *g) {
    if(!g->encounter || g->encounter>3 || g->map_book>=SEA_MAP)return 0;
    unsigned h=g->encounter-1;
    if(!aimed_at_perch(g,h))return 0;
    unsigned slot=world_perch_slot(g,h);
    if(g->trip_region!=g->map_book)return 1;
    if(g->seen&(1u<<slot))return -1;
    unsigned fee=field_price(g,h,birds[region_species(g->map_book,slot)].cost);
    return !g->assist && fee>g->energy?-2:1;
}
static void approach_perch(volatile GameState *g) {
    if(g->map_book==SEA_MAP) {g->encounter=g->flush_ticks=0;return;}
    unsigned closest=2, habitat=3;
    for(unsigned h=0;h<3;h++) {
        int dx=(int)g->map_x-(int)world_perch_x(g->map_book,h);
        int dy=(int)g->map_y-(int)world_perch_y(g->map_book,h);
        unsigned dist=(unsigned)(dx*dx+dy*dy);
        if(dist<closest){closest=dist;habitat=h;}
    }
    if(habitat==3 || !aimed_at_perch(g,habitat)) {g->encounter=0;return;}
    if(g->encounter==habitat+1) return;
    g->wild_slot=world_perch_slot(g,habitat);
    g->encounter=habitat+1;
    if(world_observe_here(g)<0){g->flush_ticks=0;return;}
    g->flush_ticks=1800; /* away briefly, gone thirty seconds, then home */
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
        if(map==REGION_COUNT-1 && (g->cleared_mask&(1u<<map)) &&
           beside(g,world_exit_x(map),world_exit_y(map))) {
            g->phase=WHARF_CONFIRM;return 1;
        }
        if (beside(g,world_guide_x(map),world_guide_y(map))) {
            g->region = map;
            g->guide_step = g->reply = g->branch = 0;
            if (map==SEA_MAP)g->sea_route=g->seabird_goal=0;
            g->phase = NPC_DIALOG;
            return 1;
        }
        if(map<REGION_COUNT && hide_here(map,g->map_x,g->map_y)) {
            discover_hide(g,map);
            return 1;
        }
        int approach=world_observe_here(g);
        if(approach<0)return 1;
        if (!approach && map < 3 && beside(g,world_post_x(map),world_post_y(map))) {
            g->tide_pass = 1;
            return 1;
        }
        if (!approach && map == 0 && beside(g,world_dock_x(map),world_dock_y(map))) {
            g->phase = SEA_PORT;
            return 1;
        }
        if(map!=SEA_MAP && approach) {
            unsigned slot=world_perch_slot(g,g->encounter-1);
            g->wild_slot=slot;
            g->region=map;
            if(g->trip_region!=map) start_trip(g);
            g->start_habitat=g->habitat=slot/3;
            g->selection=slot%3;
            g->message=MSG_READY;
            g->phase=PLAY;
            /* Re-evaluate the species on returning to this perch after
               another walk: the recorded trip, energy and score persist. */
            return 1;
        }
        /* Nothing in reach: Enter opens the birder's handbook, which has its
           own exit key (B or Enter on the first page). */
        g->tutorial_page = 0;
        g->phase = TUTORIAL;
        return 1;
    }
    unsigned x = g->map_x, y = g->map_y;
    if (keys & KEY_LEFT) { g->facing = 1; x--; }
    else if (keys & KEY_RIGHT) { g->facing = 2; x++; }
    else if (keys & KEY_UP) { g->facing = 3; y--; }
    else if (keys & KEY_DOWN) { g->facing = 0; y++; }
    else return 0;
    if (world_walkable(map,x,y)) {
        g->map_x=x; g->map_y=y;
        g->notice=MAP_NOTICE_NONE;
        if(x==0 && map>=1 && map<SEA_MAP && y==world_west_y(map)) {
            g->encounter=g->flush_ticks=0;
            map_arrival(g,map-1);g->notice=MAP_NOTICE_ARRIVAL;
        }
        else if(x==world_exit_x(map) && y==world_exit_y(map)) {
            g->encounter=g->flush_ticks=0;
            if(map==SEA_MAP) {map_arrival(g,0);g->notice=MAP_NOTICE_ARRIVAL;}
            else if(!g->assist && !(g->cleared_mask&(1u<<map))) g->notice=MAP_NOTICE_LOCKED;
            else if(map+1==REGION_COUNT) {
                if(g->cleared_mask&(1u<<map))g->phase=WHARF_CONFIRM;
                else g->notice=MAP_NOTICE_FINISH;
            }
            else {map_arrival(g,map+1);g->notice=MAP_NOTICE_ARRIVAL;}
        } else approach_perch(g);
    }
    return 1;
}

/* The glasses pan over the field until the bird sits in the centre. */
static int pan_input(volatile GameState *g, unsigned keys) {
    if (keys & KEY_B) { g->phase = PLAY; return 1; }
    if(((keys&KEY_LEFT) && g->bird_x<g->camera_x-6) || ((keys&KEY_RIGHT) && g->bird_x>g->camera_x+6) ||
       ((keys&KEY_UP) && g->bird_y<g->camera_y-4) || ((keys&KEY_DOWN) && g->bird_y>g->camera_y+4))g->active_pan=1;
    /* The pan range follows the bird, so it can be swept to either edge
       of the whole upper screen instead of stalling near the middle. */
    if (keys & KEY_LEFT) { if (g->camera_x > g->bird_x-160) g->camera_x -= 12; return 1; }
    if (keys & KEY_RIGHT) { if (g->camera_x < g->bird_x+120) g->camera_x += 12; return 1; }
    if (keys & KEY_UP) { if (g->camera_y > g->bird_y-40) g->camera_y -= 8; return 1; }
    if (keys & KEY_DOWN) { if (g->camera_y < g->bird_y+42) g->camera_y += 8; return 1; }
    if (keys & (KEY_A|KEY_START)) {
        if(!field_search_visible(g)) return 1;
        unsigned id=region_species(g->region,g->habitat*3+g->selection);
        int burst=(keys&KEY_START) && birds[id].cost>1;
        if(burst && !g->assist && rules_cost(g)+1>g->energy) {
            g->message=MSG_TIRED;
            sound(g,FX_MISS);
            return 1;
        }
        g->trail_solved=g->trail_mode;
        rules_watch_attempt(g);
        if(burst) {
            g->focus_stage=2;
            g->follow_left=campaign_follow_time(g);
            g->focus_pos=rules_focus_start(g)-6;
        }
        sound(g,g->phase==FRAMING?FX_WINGS:FX_LOCK);
        return 1;
    }
    return 0;
}
/* The title is a four-row menu over a flying bird. */
static int title_input(volatile GameState *g, unsigned keys) {
    if (keys & (KEY_UP|KEY_DOWN)) {
        g->menu_row = (keys&KEY_UP) ? (g->menu_row ? g->menu_row-1 : 3)
                                   : (g->menu_row==3 ? 0 : g->menu_row+1);
        return 1;
    }
    if (keys & (KEY_A|KEY_START)) {
        if (g->menu_row==0) { g->phase = WARDROBE; g->wardrobe_row=0; }
        else if (g->menu_row==1) { /* load game: open the pause menu's load page */
            g->pause_return=TITLE; g->menu_row=0; g->menu_screen=7; g->save_request=(4u<<8); g->phase=PAUSE;
        } else if (g->menu_row==3) {
            /* Test mode: the free-travel flag opens every shore and the boat,
               and the route picker lists all twelve at once, so a demo can
               reach any level without walking the whole expedition first. */
            g->assist = 1;
            g->route_cursor = g->map_book;
            g->phase = ROUTES;
        } else {
            /* Opening the note from the cover hands over its only bird: the
               fire-tailed myzornis. The keepsake card plays first, exactly as
               a guide's parting gift does, and files it in the case. */
            if (!g->about_gift) {
                g->about_gift = 1;
                g->focus_ticks = REWARD_TICKS;
                g->reward_return = 1;
                g->phase = REWARD_ANIM;
                sound(g,FX_GIFT);
                return 1;
            }
            g->phase = ABOUT;
        }
        return 1;
    }
    if (keys & KEY_R) {
        g->pause_return=TITLE; g->menu_row=0; g->menu_screen=7; g->save_request=(4u<<8); g->phase=PAUSE;
        return 1;
    }
    return 0;
}
/* Seawatch input: Z marks the nearest bird in the binocular window, the
   arrows slide the glass along the horizon, X ends the session. */
static int seawatch_input(volatile GameState *g, unsigned keys) {
    if (keys & (KEY_LEFT|KEY_RIGHT)) {
        int dx=!!(keys&KEY_RIGHT)-!!(keys&KEY_LEFT);
        g->sea_pan=sea_clamp_pan(g,g->sea_pan+dx*SEA_PAN_STEP);
        return 1;
    }
    if (keys & KEY_B) { sea_finish_session(g); return 1; }
    if (keys & KEY_A) {
        unsigned target=sea_target(g,0,0);
        if(target) {
            unsigned best=target-1;
            deck_mark(g,best);
            g->flock[best].state=SEA_TALLIED;
            g->sea_count++;
            g->sea_mark_ticks=150;
            g->sea_mark_id=g->flock[best].species;
            sea_record(g,g->flock[best].species);
        }
        return 1;
    }
    return 0;
}
/* Return -1 to delegate an ordinary field/camera input to rules_input. */
static int campaign_input(volatile GameState *g, unsigned keys) {
    if(g->phase==BOND_FILE || g->phase==HIDE_FILE) {
        if(g->phase==BOND_FILE && (keys&(KEY_LEFT|KEY_RIGHT))) {
            /* Archived reply and keepsake are both read-only. */
            g->bond_page=g->bond_page==3?4:3;
            return 1;
        }
        if(!(keys&(KEY_A|KEY_B|KEY_SELECT|KEY_START)))return 0;
        if(g->phase==BOND_FILE)g->bond_page=0;
        g->phase=FIELD_BOOK;
        return 1;
    }
    if(g->phase==BOND)return bond_input(g,keys);
    if(g->phase==HIDE) {
        if(!(keys&(KEY_A|KEY_B)))return 0;
        g->hide_new=0;g->phase=OVERWORLD;
        return 1;
    }
    if(g->phase==RESTART_CONFIRM) {
        if(keys&(KEY_B|KEY_R))g->phase=g->restart_return;
        else if(keys==KEY_A)start_trip(g);
        else return 0;
        g->restart_return=0;
        return 1;
    }
    if((keys&KEY_START) && (g->phase==PLAY || g->phase==HAPPY || g->phase==SEAWATCH)) {
        g->restart_return=g->phase;g->phase=RESTART_CONFIRM;return 1;
    }
    if(g->phase==WHARF_CONFIRM) {
        if(keys&(KEY_B|KEY_R)) {g->phase=OVERWORLD;return 1;}
        if(keys&(KEY_A|KEY_START)) {
            map_arrival(g,0);g->map_x=world_dock_x(0);g->map_y=world_dock_y(0);
            g->phase=SEA_PORT;return 1;
        }
        return 0;
    }
    if (g->phase==FINALE) {
        if (keys & (KEY_A|KEY_B|KEY_START)) {
            g->finale_ticks=0;g->phase=(keys&KEY_START)?WHARF_CONFIRM:OVERWORLD;g->notice=MAP_NOTICE_FINISH;
        }
        return 1;
    }
    if (g->phase==PAUSE) return pause_input(g, keys);
    if(g->phase==TEAM_PICK)return team_input(g,keys);
    if(g->phase==FIELD_BOOK)return book_input(g,keys);
    if(g->phase==JOURNAL && (keys&KEY_UP)) {
        g->phase=FIELD_BOOK;g->book_page=g->photo_mode=g->photo_detail=g->catalogue=0;
        g->album_cursor=g->favorite?g->favorite-1:g->first_photo?g->first_photo-1:0;
        g->book_region=g->region<REGION_COUNT?g->region:0;
        unsigned options=plan_options(g);
        g->wish=0;
        while(g->wish<3 && !(options&(1u<<g->wish)))g->wish++;
        return 1;
    }
    if (g->phase==SEA_PORT) return sea_port_input(g, keys);
    if (g->phase==SEAWATCH) return seawatch_input(g, keys);
    if (g->phase==PAN) return pan_input(g, keys);
    if (g->phase==ABOUT) {
        if (keys & (KEY_B|KEY_A|KEY_START|KEY_R)) { g->phase=TITLE; return 1; }
        return 0;
    }
    if (g->phase==GIFTS || g->phase==REWARD_ANIM) return gift_input(g,keys);
    const unsigned page_keys = KEY_LEFT | KEY_RIGHT | KEY_UP | KEY_DOWN;
    if ((g->phase == TITLE || g->phase == ACHIEVEMENTS || g->phase == OVERWORLD || g->phase == PLAY) && assist_code(g, keys))
        return 1;
    if (g->phase==TITLE) return title_input(g, keys);
    int guided = guide_input(g, keys);
    if (guided >= 0) return guided;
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
            else g->badge_page = page_after(g->badge_page,keys,BADGE_PAGES);
        } else return 0;
        return 1;
    }
    if (g->phase == OVERWORLD) return map_input(g, keys);
    if (g->phase == ROUTES) {
        if (keys & KEY_B) g->phase = OVERWORLD;
        else if (keys & KEY_A) {
            if (g->route_cursor == REGION_COUNT) { open_gifts(g,GIFTS_FROM_ROUTES); return 1; } /* keepsakes */
            if (g->route_cursor > g->unlocked && !g->assist) return 0;
            map_arrival(g,g->route_cursor);
            g->phase = OVERWORLD;
        } else if (keys & page_keys) g->route_cursor = page_after(g->route_cursor,keys,REGION_COUNT+1);
        else return 0;
        return 1;
    }
    if ((keys & KEY_START) && g->phase==RESULTS) { start_trip(g); return 1; }
    if (g->phase == RESULTS) {
        if (!(keys & KEY_B)) return 0;
        g->plan_gold=g->challenge_slot=g->challenge_done=g->trip_hits=0;
        g->trip_region = REGION_COUNT+1; /* no trip, so the next talk opens a fresh survey */
        g->phase = OVERWORLD;
        return 1;
    }
    return -1;
}
