/* Included after start_trip in campaign.h. Choosing a guide's reply points
   the field selector at a real local bird without bypassing its time window. */
#include "reward.h"
unsigned guide_subject(unsigned province, unsigned reply) {
    static const uint8_t subjects[REGION_COUNT+1][2] = {
        {0,4}, {0,4}, {5,4}, {0,4}, {4,5}, {2,0},
        {2,0}, {2,4}, {8,4}, {5,0}, {2,5}, {5,8},
        {0,4}
    };
    return subjects[province][reply];
}

static void finish_briefing(volatile GameState *g, int heard_lead) {
    if (g->trip_region != g->region) start_trip(g);
    else g->phase = PLAY;
    if (heard_lead) {
        /* Subject ids stay below nine; look up both fields so the ROM never
           needs a libgcc idiv helper for the division. */
        static const uint8_t slot_habitat[]={0,0,0,1,1,1,2,2,2};
        static const uint8_t slot_index[]={0,1,2,0,1,2,0,1,2};
        unsigned target = guide_lead(g,guide_subject(g->region,g->branch));
        if(target<9) {
            g->habitat = slot_habitat[target];
            g->selection = slot_index[target];
        }
        g->friends[g->region]|=1;
        g->guide_seen |= 1u<<g->region;
    }
    g->guide_step = g->reply = g->branch = 0;
}

/* Board the boat: the only way onto the deck from OLD FEN's briefing. */
static void sea_board(volatile GameState *g) {
    g->sea_route=g->reply; /* only the displayed choice is committed */
    g->guide_step=g->reply=g->branch=0;
    g->region=SEA_MAP;
    reset_trip(g);
    start_trip(g);
}

static unsigned wardrobe_turn(unsigned old, unsigned count, int backwards) {
    if (backwards) return old ? old-1 : count-1;
    return old+1==count ? 0 : old+1;
}

static void open_gifts(volatile GameState *g, unsigned source) {
    g->menu_screen=source;
    g->menu_row=gift_next(g,REGION_COUNT-1,0);
    g->phase=GIFTS;
}

static int gift_input(volatile GameState *g, unsigned keys) {
    if (g->phase==REWARD_ANIM) {
        if (!(keys&(KEY_A|KEY_B|KEY_START|KEY_R))) return 0;
        g->focus_ticks=0;
        /* The cover hands its bird over from the ABOUT page, so the card
           returns there instead of dropping the walker onto a map. */
        if (g->reward_return==2u) { /* the bell, then straight onto the deck */
            g->reward_return=0;
            sea_board(g);
            return 1;
        }
        g->phase=g->reward_return?ABOUT:OVERWORLD;
        g->reward_return=0;
        return 1;
    }
    if (keys&(KEY_B|KEY_R)) {
        if (g->menu_screen==GIFTS_FROM_ATLAS) g->phase=JOURNAL;
        else if (g->menu_screen==GIFTS_FROM_ROUTES) g->phase=ROUTES;
        else g->phase=PAUSE;
        g->menu_row=g->phase==PAUSE ? 4 : 0;
        g->menu_screen=0;
        return 1;
    }
    if (keys&(KEY_LEFT|KEY_UP|KEY_RIGHT|KEY_DOWN)) {
        unsigned selected=gift_next(g,g->menu_row,(keys&(KEY_LEFT|KEY_UP))!=0);
        if (selected==g->menu_row) return 0;
        g->menu_row=selected;
        return 1;
    }
    return 0;
}

/* Pause menu: resume, save, load and quit, with four persistent slots. The
   kernel answers each request and the tick moves between the menu screens. */
static int pause_input(volatile GameState *g, unsigned keys) {
    unsigned screen=g->menu_screen;
    if(screen==MENU_QUIT) {
        if(keys&(KEY_B|KEY_R)) {
            g->menu_screen=g->menu_row=g->quit_after_save=0;
            g->phase=g->pause_return;
        } else if(keys==KEY_START) {
            g->menu_screen=3;g->save_request=3u<<8;
        } else if(keys==KEY_A && g->pause_return!=TITLE && g->pause_return!=ABOUT) {
            g->quit_after_save=1;g->menu_screen=6;g->menu_row=0;g->save_request=4u<<8;
        } else return 0;
        return 1;
    }
    if(screen==MENU_IMPORTED) {
        if(!(keys&(KEY_A|KEY_B|KEY_R)))return 0;
        g->phase=OVERWORLD;g->menu_screen=g->menu_row=g->save_result=0;
        return 1;
    }
    if(screen==MENU_IMPORT || screen==MENU_REPLACE) {
        if(keys&(KEY_B|KEY_R)) {g->menu_screen=screen==MENU_IMPORT?2:1;return 1;}
        if(keys!=(screen==MENU_IMPORT?KEY_A:KEY_START))return 0;
        if(screen==MENU_REPLACE && (g->pause_return==TITLE || g->pause_return==ABOUT))return 0;
        g->menu_screen=screen==MENU_IMPORT?4:3;
        g->save_request=((screen==MENU_IMPORT?5u:g->quit_after_save?6u:1u)<<8)|g->menu_row;
        g->quit_after_save=0;
        g->menu_row=0;
        return 1;
    }
    if (keys&(KEY_B|KEY_R)) {
        if (screen==2 && g->pause_return==TITLE) {
            g->phase=TITLE;g->menu_screen=0;g->menu_row=1;g->save_result=0;return 1;
        }
        if (screen==0) g->phase=g->pause_return;
        else if (screen<=2) {
            /* An error belongs to the list that produced it. */
            g->menu_screen=g->quit_after_save=g->save_result=0;
        }
        g->menu_row=0;
        return 1;
    }
    if (screen>=3) return 0; /* waiting for the kernel */
    unsigned rows=screen==0?8:SAVE_SLOTS;
    if (keys&KEY_UP) { g->menu_row=g->menu_row?g->menu_row-1:rows-1; return 1; }
    if (keys&KEY_DOWN) { g->menu_row=g->menu_row+1==rows?0:g->menu_row+1; return 1; }
    if (keys&KEY_A) {
        if (screen==0) {
            if (g->menu_row==0) g->phase=g->pause_return;
            else if (g->menu_row==1) {
                if(g->pause_return==TITLE || g->pause_return==ABOUT)return 0;
                g->menu_screen=6; g->save_request=(4u<<8); }
            else if (g->menu_row==2) { g->menu_screen=7; g->save_request=(4u<<8); }
            else if (g->menu_row==3) { g->phase=WARDROBE; g->wardrobe_row=0; g->menu_screen=8; } /* return to pause */
            else if (g->menu_row==4) { open_gifts(g,0); return 1; }
            else if (g->menu_row==5) { g->audio_off^=1u; }        /* music */
            else if (g->menu_row==6) { g->audio_off^=2u; }        /* effects */
            else { g->menu_screen=MENU_QUIT; g->save_result=0; }
        } else if(screen==1 && (g->pause_return==TITLE || g->pause_return==ABOUT)) return 0;
        else if(screen==1 && g->save_slots[g->menu_row]) {
            g->menu_screen=MENU_REPLACE;return 1;
        } else if(screen==2 && (g->save_slots[g->menu_row]==SLOT_V2 || g->save_slots[g->menu_row]==SLOT_PREVIOUS)) {
            g->menu_screen=MENU_IMPORT;return 1;
        } else if (screen==1) { g->menu_screen=3; g->save_request=((g->quit_after_save?6u:1u)<<8)|g->menu_row;g->quit_after_save=0; }
        else if (screen==2) { g->menu_screen=4; g->save_request=(2u<<8)|g->menu_row; }
        /* Toggling MUSIC or SOUND stays on that row so A can be pressed
           again without climbing back down the list. */
        if (!(screen==0 && (g->menu_row==5 || g->menu_row==6))) g->menu_row=0;
        return 1;
    }
    return 0;
}

static int guide_input(volatile GameState *g, unsigned keys) {
    if (g->phase==JOURNAL && (keys&KEY_START)) {
        open_gifts(g,GIFTS_FROM_ATLAS);
        return 1;
    }
    if (g->phase==TITLE && (keys & (KEY_START|KEY_A))) {
        g->cheat_step=0;
        g->wardrobe_row=0;
        g->phase=WARDROBE;
        return 1;
    }
    if (g->phase==ROUTES && (keys & (KEY_START|KEY_SELECT))) {
        g->tutorial_page=0;
        g->wardrobe_row=0;
        g->phase=(keys & KEY_START) ? TUTORIAL : WARDROBE;
        return 1;
    }
    if (g->phase==WARDROBE) {
        if(g->menu_screen==8 && (keys&(KEY_A|KEY_B|KEY_START|KEY_R))) {
            g->menu_screen=0;g->menu_row=3;g->phase=PAUSE;
            return 1;
        }
        unsigned rows=5;
        if (reward_pin_count(g)>1) rows++;
        if (reward_filter_count(g)>1) rows++;
        if (keys & (KEY_A|KEY_START)) {
            g->tutorial_page=0;
            g->phase=g->tutorial_seen ? OVERWORLD : TUTORIAL;
        } else if (keys & KEY_B) { /* skip the fitting and walk out as you are */
            g->tutorial_page=0;
            g->phase=g->tutorial_seen ? OVERWORLD : TUTORIAL;
        } else if (keys & (KEY_UP|KEY_DOWN)) {
            g->wardrobe_row=wardrobe_turn(g->wardrobe_row,rows,keys&KEY_UP);
        } else if (keys & (KEY_LEFT|KEY_RIGHT)) {
            int back=keys&KEY_LEFT;
            switch(g->wardrobe_row) {
            case 0: g->gender=wardrobe_turn(g->gender,2,back); break;
            case 1: g->hair=wardrobe_turn(g->hair,3,back); break;
            case 2: g->hat=wardrobe_turn(g->hat,3,back); break;
            case 3: g->shirt=wardrobe_turn(g->shirt,reward_shirt_unlocked(g)?5:4,back); break;
            case 4: g->pants=wardrobe_turn(g->pants,4,back); break;
            case 5:
                if (reward_pin_count(g)>1) g->pin=reward_cycle_value(g,g->pin,1,back);
                else g->filter=reward_cycle_value(g,g->filter,2,back);
                break;
            case 6: g->filter=reward_cycle_value(g,g->filter,2,back); break;
            }
        } else return 0;
        return 1;
    }
    if (g->phase==TUTORIAL) {
        if ((keys&KEY_START) || (g->tutorial_page==5 && (keys&(KEY_A|KEY_RIGHT)))) {
            g->tutorial_seen=1;
            g->phase=OVERWORLD;
        } else if ((keys&KEY_B) && !g->tutorial_page) {
            /* Leave the primer from page one without paging through it. */
            g->tutorial_seen=1;
            g->phase=OVERWORLD;
        } else if (keys&(KEY_A|KEY_RIGHT)) g->tutorial_page++;
        else if ((keys&(KEY_B|KEY_LEFT)) && g->tutorial_page) g->tutorial_page--;
        else return 0;
        return 1;
    }
    if (g->phase!=NPC_DIALOG) return -1;
    if(!g->guide_step && g->map_book<REGION_COUNT && (keys&KEY_SELECT)) {
        g->bond_choice=(g->request_alt>>g->map_book)&1u;
        g->bond_page=0;
        g->phase=BOND;
        return 1;
    }
    if (reward_due(g)) {
        /* The parting talk: eight steps, gift presented and granted at the end. */
        if (keys&(KEY_B|KEY_START)) {
            g->guide_step=g->reply=g->branch=0;
            g->phase=OVERWORLD;
        } else if (keys&KEY_A) {
            if (g->guide_step==7) {
                reward_grant(g);
                if(g->region<REGION_COUNT)g->friends[g->region]|=2;
                g->guide_step=g->reply=g->branch=0;
                g->focus_ticks=REWARD_TICKS;
                g->phase=REWARD_ANIM;
                sound(g,FX_GIFT);
            } else g->guide_step++;
        } else if ((keys&KEY_LEFT) && g->guide_step) {
            g->guide_step--; /* replay the previous line */
            g->seabird_goal=g->reply=g->branch=0;
        } else return 0;
        return 1;
    }
    if (g->map_book==SEA_MAP) {
        /* OLD FEN gets the seven-page briefing as a station guide: the
           route question picks the water. Only logged watches earn the bell.
           START skips the talk and sets sail at once. */
        if (keys&KEY_B) {
            g->seabird_goal=g->guide_step=g->reply=g->branch=0;
            g->phase=OVERWORLD;
            return 1;
        }
        if(g->guide_step==5 && g->reply && (keys&KEY_SELECT) && g->outer_runs>=2) {
            unsigned next=g->seabird_goal?g->seabird_goal+1:30;
            while(next<39 && rules_atlas_has(g,next))next++;
            g->seabird_goal=next==39?0:next;
            return 1;
        }
        if (keys&KEY_START) { sea_board(g); return 1; }
        if (keys&KEY_A) {
            if (g->guide_step<6) { g->guide_step++; return 1; }
            sea_board(g);
            return 1;
        }
        if (g->guide_step==2 && (keys&(KEY_LEFT|KEY_RIGHT|KEY_UP|KEY_DOWN))) {
            g->seabird_goal=0;g->reply^=1u;
            g->branch=g->reply;
            return 1;
        }
        if ((keys&KEY_LEFT) && g->guide_step && g->guide_step!=2) {
            g->guide_step--; /* replay leaves the chosen voyage intact */
            return 1;
        }
        return 0;
    }
    if (keys&KEY_B) {
        if (g->guide_step==6) finish_briefing(g,1); /* survey without signing */
        else { g->guide_step=g->reply=g->branch=0; g->phase=OVERWORLD; }
    } else if(g->guide_step==5 && (keys&KEY_SELECT)) {
        unsigned target=guide_subject(g->region,g->branch);
        if(guide_lead(g,target)>=9)return 0;
        finish_briefing(g,0);
        book_lead(g,target);
    } else if (keys&KEY_START) finish_briefing(g,0);
    else if (g->guide_step==2 && (keys&(KEY_LEFT|KEY_RIGHT|KEY_UP|KEY_DOWN))) g->reply^=1;
    else if (keys&KEY_A) {
        if (g->guide_step==2) g->branch=g->reply;
        if (g->guide_step==6) { if (crew_offer_due(g)) g->crew|=1u<<g->region; finish_briefing(g,1); }
        else if (g->guide_step==5) {
            if (crew_offer_due(g)) g->guide_step=6;
            else finish_briefing(g,1);
        } else g->guide_step++;
    } else if ((keys&KEY_LEFT) && g->guide_step && g->guide_step!=2 && g->guide_step!=6) {
        g->guide_step--; /* replay the previous line */
    } else return 0;
    return 1;
}

/* The Nanhui wharf: four signed birders unlock the pelagic run. Test mode
   boards without the roster so the sea level is reachable on its own. */
static int sea_port_input(volatile GameState *g, unsigned keys) {
    unsigned count=rules_count(g->crew);
    unsigned pages=(count+SEA_CREW-1)>>2;if(!pages)pages=1;
    if((keys&KEY_SELECT) && count>=SEA_CREW) {
        g->squad_draft=field_team(g);g->phase=TEAM_PICK;g->crew_cursor=0;
        return 1;
    }
    if(pages>1) {
        unsigned page=g->crew_cursor>>2;if(page>=pages)page=0;
        if(keys&KEY_RIGHT) { page++;if(page>=pages)page=0; g->crew_cursor=page*SEA_CREW; return 1; }
        if(keys&KEY_LEFT) { page=page?page-1:pages-1; g->crew_cursor=page*SEA_CREW; return 1; }
    }
    if (keys&KEY_B) { g->phase=OVERWORLD; return 1; }
    if (keys&KEY_A) {
        if (g->assist || rules_count(g->crew)>=SEA_CREW) {
            g->squad=field_team(g);
            map_arrival(g,SEA_MAP);
            /* The shore trip marker must not leak aboard: the captain always
               opens the run with a fresh survey. */
            g->trip_region=REGION_COUNT+1;
            g->notice=MAP_NOTICE_ARRIVAL;
            g->phase=OVERWORLD;
        }
        return 1;
    }
    return 0;
}
