#include "photography.h"
unsigned field_team(const volatile GameState *g) {
    unsigned crew=g->crew&LAND_MASK, team=g->squad&crew;
    if(rules_count(team)==SEA_CREW)return team;
    team=0;
    for(unsigned i=0;i<REGION_COUNT && rules_count(team)<SEA_CREW;i++)team|=crew&(1u<<i);
    return team;
}
static int team_input(volatile GameState *g,unsigned keys) {
    unsigned i=g->crew_cursor;
    if(keys&KEY_B) {g->phase=SEA_PORT;g->crew_cursor=0;}
    else if(keys&KEY_START) {
        if(rules_count(g->squad_draft&g->crew)==SEA_CREW) {
            g->squad=g->squad_draft&g->crew;g->phase=SEA_PORT;g->crew_cursor=0;
        } else sound(g,FX_MISS);
    } else if(keys&KEY_UP) g->crew_cursor=i?i-1:11;
    else if(keys&KEY_DOWN) g->crew_cursor=i<11?i+1:0;
    else if(keys&KEY_A) {
        unsigned bit=1u<<i;
        if((g->crew&bit) && ((g->squad_draft&bit)||rules_count(g->squad_draft)<4))g->squad_draft^=bit;
        else sound(g,FX_MISS);
    } else return 0;
    return 1;
}
/* A slot is one individual until it exits. Loss of the centre, another
   individual or an early shutter breaks the streak. Panning is essential. */
/* One common selector for the overlay, tracking and shutter. Later drawn
   birds take priority on ties. Use offscreen birds for direction only. */
static unsigned sea_target(const volatile GameState *g,int centered,volatile uint32_t *hint) {
    int cx=SEA_CENTER_X+g->sea_pan;
    unsigned radius=sea_track_radius(g);
    unsigned best=centered?radius*radius:0xffffffffu, nearest=0xffffffffu;
    unsigned next=0, near=0;
    for(unsigned i=0;i<SEA_FLOCK;i++) {
        if(g->flock[i].state!=SEA_MARK)continue;
        int x=(g->flock[i].x>>4)-cx, y=(int)g->flock[i].y-SEA_CENTER_Y;
        unsigned d=x*x+y*y;
        if(d<=nearest){nearest=d;near=i+1;}
        if(d<=best && sea_bird_visible(g,i)){best=d;next=i+1;}
    }
    if(hint)*hint=next?next:near;
    return next;
}
static void deck_track(volatile GameState *g) {
    if(g->deck_last)g->deck_last--;
    unsigned next=sea_target(g,1,g->sea_route?&g->deck_hint:0);
    photo_sea_tick(g,next);
    if(!g->sea_route)return;
    if(!next || next!=g->deck_target) {
        g->deck_origin=g->sea_pan;g->deck_hold=g->deck_follow=0;
    }
    g->deck_target=next;
    if(next && g->deck_hold<24)g->deck_hold++;
    int dx=g->sea_pan-g->deck_origin;
    if(next && (dx>=6 || dx<=-6)) {
        if(g->deck_follow<6)g->deck_follow++;
    } else g->deck_follow=0;
}
int deck_ready(const volatile GameState *g) {
    int dx=g->sea_pan-g->deck_origin;
    return g->deck_target && g->deck_hold>=((g->squad&8u)?18u:24u) &&
           g->deck_follow>=6 && (dx>=6 || dx<=-6) && sea_target(g,1,0)==g->deck_target;
}
static void deck_mark(volatile GameState *g,unsigned i) {
    unsigned id=g->flock[i].species;
    int track=g->sea_route && g->deck_target==i+1 && deck_ready(g);
    int x=(g->flock[i].x>>4)-SEA_CENTER_X-g->sea_pan;
    int y=(int)g->flock[i].y-SEA_CENTER_Y;
    int center=x*x+y*y<14*14;
    unsigned bonus=0;
    if(track) {
        g->deck_stamps++;g->deck_last=72;bonus=6;
    }
    if(g->squad) {
        unsigned match=(g->sea_day==1?2:0)|(center?4:0)|(!rules_atlas_has(g,id)?16:0)|
            (g->flock[i].size==2?32:0)|(g->sea_day==3?64:0)|(!g->flock[i].size?128:0)|
            (track?256:0)|(birds[id].cost==3?512:0)|(g->sea_route?2048:1024);
        bonus+=rules_count(match&g->squad);
    }
    g->score+=bonus;g->deck_bonus+=bonus;
    remember_photo(g,id,FIELD_FLUTTER,track?3:center?2:1,sea_exposure(g,i));
    photo_sea_tick(g,0);
    g->deck_follow=g->deck_target=g->deck_hold=g->deck_hint=0;
}
static void expedition_day(volatile GameState *g) {
    g->weather=(g->region+g->time+g->season)&3u;
    g->plan_gold=g->challenge_slot=g->challenge_done=g->trip_hits=0;
    if(g->reminder && g->reminder_map==g->region) {
        unsigned s=g->reminder-1;
        if(birds[region_species(g->region,s)].preferred<g->time)g->reminder=0;
        else if(birds[region_species(g->region,s)].preferred==g->time && !(g->seen&(1u<<s))) {
            g->habitat=s>=6?2:s>=3?1:0;g->selection=s-3*g->habitat;
        }
    }
}
static void expedition_start(volatile GameState *g) {
    /* A direct retry keeps a missed target, not a completed assignment. */
    if(g->region==SEA_MAP && g->seabird_goal &&
       (g->seabird_goal<30 || g->seabird_goal>=39 || rules_atlas_has(g,g->seabird_goal)))
        g->seabird_goal=0;
    g->goal_passed=0;
    g->trip_marks=g->trail_solved=g->event_points=g->deck_stamps=g->deck_bonus=0;
    g->deck_follow=g->deck_target=g->deck_hint=g->deck_hold=g->deck_last=0;
    g->plan_gold=g->challenge_slot=g->challenge_done=g->trip_hits=0;
    if(g->region<REGION_COUNT) {
        g->season=g->visits[g->region]++&3u;
        expedition_day(g);
    } else g->weather=0;
}
/* Pick an available lead without silently consuming a day. */
unsigned guide_lead(const volatile GameState *g,unsigned target) {
    if(g->trip_region!=g->region)return target;
    for(unsigned n=0;n<9;n++) {
        unsigned s=target+n;if(s>=9)s-=9;
        const Bird *b=&birds[region_species(g->region,s)];
        if(!(g->seen&(1u<<s)) && b->preferred>=g->time)return s;
    }
    return 9;
}
static void book_lead(volatile GameState *g,unsigned target) {
    unsigned s=guide_lead(g,target);
    g->friends[g->region]|=1;
    if(s>=9)return;
    g->reminder=s+1;g->reminder_map=g->region;
    if(g->time==birds[region_species(g->region,s)].preferred) {
        g->habitat=s>=6?2:s>=3?1:0;g->selection=s-3*g->habitat;
    }
}
static int local_scene(const volatile GameState *g,unsigned pose,int gold) {
    int wait=g->encounter_ticks>=48,fly=pose==FIELD_FLUTTER;
    switch(g->region) {
    case 0:return g->habitat==1 && g->time==1;
    case 1:return g->habitat==0 && !g->focus_misses;
    case 2:return wait && gold;
    case 3:return g->time==0 && g->habitat==1;
    case 4:return g->habitat==1 && (g->seen&56u);
    case 5:return g->airborne && !g->focus_misses;
    case 6:return !g->habitat && !g->location && wait;
    case 7:return g->habitat!=g->location && fly;
    case 8:return g->time==0 && gold;
    case 9:return !g->airborne && g->habitat==0;
    case 10:return g->habitat==1 && gold;
    default:return g->airborne && wait && gold;
    }
}
static void field_record(volatile GameState *g,unsigned slot) {
    unsigned id=region_species(g->region,slot), bit=1u<<g->region;
    unsigned pose=g->airborne?FIELD_FLUTTER:field_activity(g);
    unsigned lo=rules_gold_start(g);
    int gold=!g->focus_misses && g->focus_pos>=lo && g->focus_pos<lo+2;
    remember_photo(g,id,pose,gold?3:g->focus_misses?1:2,land_exposure(g,id,pose));
    if(g->region>=REGION_COUNT)return;
    g->photo_flags=0;
    if((g->request_on&bit) && !(g->request_ready&bit) &&
       slot==bond_target(g->region,!!(g->request_alt&bit)))g->request_ready|=bit;
    if(g->reminder==slot+1 && g->reminder_map==g->region) {
        if(g->time==birds[id].preferred)g->friends[g->region]|=4;
        else g->photo_flags|=4; /* the bird is now seen, allow a fresh booking */
        g->reminder=0;
    }
    if(pose==FIELD_FLUTTER)g->seasonal[g->season]|=bit;
    if(g->trail_mode && g->trail_solved) {
        g->score+=2;
        if(!(g->trip_marks&bit) && local_scene(g,pose,gold)) {
            g->trip_marks|=bit;g->trail_marks|=bit;g->score+=5;g->photo_flags|=1;
        }
    }
    if(g->challenge_slot && !g->challenge_done) {
        g->trip_hits|=1u<<slot;
        unsigned goal=g->challenge_slot-1;
        if((goal<3 && rules_count(g->trip_hits&(7u<<(goal*3)))>=2 && g->habitat==goal) ||
           (goal==3 && (!!(g->trip_hits&7u)+!!(g->trip_hits&56u)+!!(g->trip_hits&448u))>=2)) {
            g->challenge_done=1;g->score+=4;g->photo_flags|=2;
        }
    }
    g->trail_solved=0;
}
/* Test both orders of the remaining two shots under the live travel,
   alert, time and energy rules. Never mutate the live selector to preview. */
static unsigned plan_pairs(const volatile GameState *g,int centered) {
    if(g->region>=REGION_COUNT || g->region!=g->trip_region || g->journal_return!=PLAY)return 0;
    GameState copy;
    copy.region=g->region;copy.assist=g->assist;copy.time=g->time;copy.badges=0;
    unsigned options=0;
    for(unsigned i=0;i<9;i++)for(unsigned j=0;j<9;j++) {
        if(i==j || (g->seen&((1u<<i)|(1u<<j))))continue;
        unsigned a=i/3,b=j/3;
        const Bird *p=&birds[region_species(g->region,i)],*q=&birds[region_species(g->region,j)];
        if((p->cost==3 && p->preferred!=g->time)||(q->cost==3 && q->preferred!=g->time))continue;
        copy.location=g->location;copy.alert=g->alert;copy.habitat=a;copy.tide_pass=g->tide_pass;
        copy.hide_pass=g->hide_pass;
        unsigned cost=campaign_cost(&copy,p->cost);
        if(cost>g->energy)continue;
        copy.energy=g->energy-cost;copy.time_chain=g->time_chain;
        shot_resources(&copy,region_species(g->region,i),centered);
        copy.habitat=b;
        if(campaign_cost(&copy,q->cost)<=copy.energy)options|=1u<<(a==b?a:3);
    }
    return options;
}
unsigned plan_options(const volatile GameState *g) {return plan_pairs(g,1);}
unsigned plan_gold_only(const volatile GameState *g) {
    return g->region/3==1 ? plan_pairs(g,1)&~plan_pairs(g,0) : 0;
}
static unsigned book_next(unsigned i,unsigned n,int left) {
    return left?(i?i-1:n-1):(i+1<n?i+1:0);
}
static int book_input(volatile GameState *g,unsigned keys) {
    if(g->book_page==2 && g->book_region<REGION_COUNT) {
        unsigned bit=1u<<g->book_region;
        if((keys&KEY_START) && (g->request_done&bit)) {
            g->bond_page=4;
            g->phase=BOND_FILE;
            return 1;
        }
        if((keys&KEY_SELECT) && (g->hide_found&bit)) {
            g->phase=HIDE_FILE;
            return 1;
        }
    }
    if(!g->book_page && (g->photo_detail || (keys&(KEY_START|KEY_A|KEY_SELECT))))return photo_input(g,keys);
    if(keys&KEY_B)g->phase=JOURNAL;
    else if(keys&(KEY_UP|KEY_DOWN))g->book_page=book_next(g->book_page,5,keys&KEY_UP);
    else if(keys&(KEY_LEFT|KEY_RIGHT)) {
        int left=keys&KEY_LEFT;
        if(g->book_page==0) {
            for(unsigned j=0;j<SPECIES_COUNT;j++) {
                g->album_cursor=book_next(g->album_cursor,SPECIES_COUNT,left);
                if(g->catalogue || g->photo[g->album_cursor])break;
            }
        } else if(g->book_page==3) {
            unsigned options=plan_options(g);
            for(unsigned j=0;j<4;j++) {
                g->wish=book_next(g->wish,4,left);
                if(options&(1u<<g->wish))break;
            }
        } else g->book_region=book_next(g->book_region,REGION_COUNT,left);
    } else if(keys&KEY_A) {
        if(g->book_page==1)g->trail_mode^=1;
        if(g->book_page==2 && g->reminder_map==g->book_region)g->reminder=0;
        if(g->book_page==3 && !g->challenge_done && g->region==g->trip_region &&
           g->region<REGION_COUNT) {
            if(g->challenge_slot)g->plan_gold=g->challenge_slot=g->trip_hits=0;
            else if(plan_options(g)&(1u<<g->wish)){
                g->challenge_slot=g->wish+1;
                g->plan_gold=!!(plan_gold_only(g)&(1u<<g->wish));
            }
        }
    } else return 0;
    return 1;
}
