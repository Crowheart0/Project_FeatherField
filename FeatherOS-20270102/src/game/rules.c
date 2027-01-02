#include "rules.h"
#include "species_data.h"
#include "field_activity.h"
#include "sea_geometry.h"
uint32_t rules_count(uint32_t bits) {
    uint32_t n=0;
    while(bits) { n+=bits&1u; bits>>=1; }
    return n;
}
/* Two journal words keep local sightings and global records independent. */
int rules_atlas_has(const volatile GameState *g,unsigned species) {
    if(species>=SPECIES_COUNT)return 0;
    /* Birds 0..31 use the original atlas word; the last seven live in
       atlas_high, a separate word that the kernel save/view knows about.
       Only a completed observation sets a bit - a bare province record
       must not gild an entry. */
    if(species<32)return (g->atlas_seen&(1u<<species))!=0;
    return (g->atlas_high&(1u<<(species-32)))!=0;
}
unsigned rules_atlas_count(const volatile GameState *g) {
    unsigned count=0;
    for(unsigned id=0;id<SPECIES_COUNT;id++)count+=rules_atlas_has(g,id)!=0;
    return count;
}
uint32_t rules_cost(const volatile GameState *g) {
    uint32_t id=g->habitat*3+g->selection;
    if(g->seen&(1u<<id)) return 0;
    unsigned cost=campaign_cost(g,birds[region_species(g->region,id)].cost);
    return cost+((g->focus_stage==2 && !g->assist)?1u:0u);
}
uint32_t rules_focus_start(const volatile GameState *g) {
    unsigned id=g->habitat*3+g->selection, offset=id*7+g->day*3;
    if(birds[region_species(g->region,id)].cost==1) return 18+offset%19;
    if(g->focus_stage) return 40+offset%9;
    return 12+offset%8;
}
static uint32_t base_focus_width(const volatile GameState *g) {
    uint32_t cost=birds[region_species(g->region,g->habitat*3+g->selection)].cost;
    unsigned width=g->focus_stage?(cost==2?8:6):(cost==1?18:(cost==2?12:8));
    unsigned id=region_species(g->region,g->habitat*3+g->selection);
    if(species_rarity(id)>=3) width--;
    width=campaign_focus_width(g,width);
    return g->focus_stage==2 && width>3 ? (width>5?width-2:3):width;
}
uint32_t rules_focus_width(const volatile GameState *g) {
    /* Only widen the far side. Never shift the scoring or stamp target. */
    return base_focus_width(g)+(!g->seen && g->region<REGION_COUNT &&
                               (g->request_done&(1u<<g->region)));
}
uint32_t rules_subject(const volatile GameState *g) {
    static const uint8_t subjects[]={4,3,2};
    static const uint8_t sea_subjects[]={0,4,8};
    if(g->region==SEA_MAP)return sea_subjects[g->day-1];
    static const uint8_t northern[2][3]={{0,3,5},{4,1,2}};
    if(g->region==9 || g->region==10)return northern[g->region-9][g->day-1];
    unsigned slot=subjects[g->day-1];
    const Bird *target=&birds[region_species(g->region,slot)];
    /* A dawn-only local species cannot be a dusk assignment. */
    if(target->cost==3 && target->preferred!=g->day-1)return 5;
    return slot;
}
uint32_t rules_gold_start(const volatile GameState *g) {
    return rules_focus_start(g)+(base_focus_width(g)-2)/2;
}
static void leave_observation(volatile GameState *g,unsigned message,int penalty) {
    if(penalty) {
        if(campaign_penalty(g)) { if(g->energy) g->energy--; }
        else message=MSG_COVERED;
    }
    g->focus_stage=0;
    g->follow_left=0;
    g->airborne=0;
    g->phase=PLAY;
    g->message=message;
    /* A failed watch leaves the bird drooping for a while. */
    if (message==MSG_FLED || message==MSG_ESCAPE) g->sad_ticks=90;
}
static int bounded(int value,int low,int high) {
    return value<low?low:(value>high?high:value);
}
static void move_camera(volatile GameState *g,unsigned keys) {
    int dx=!!(keys&KEY_RIGHT)-!!(keys&KEY_LEFT);
    int dy=!!(keys&KEY_DOWN)-!!(keys&KEY_UP);
    if(g->tracking<5 && (dx*(g->bird_x-g->camera_x)>0 || dy*(g->bird_y-g->camera_y)>0))g->tracking++;
    g->camera_x=bounded(g->camera_x+6*dx,20,220);
    g->camera_y=bounded(g->camera_y+5*dy,20,86);
}
int rules_framed(const volatile GameState *g) {
    int dx=g->bird_x-g->camera_x,dy=g->bird_y-g->camera_y;
    return dx>=-FRAME_HALF_W && dx<=FRAME_HALF_W && dy>=-FRAME_HALF_H && dy<=FRAME_HALF_H;
}
static void fly_step(volatile GameState *g) {
    if((g->bird_x<=48 && g->flight_dx<0) || (g->bird_x>=192 && g->flight_dx>0)) g->flight_dx=-g->flight_dx;
    if((g->bird_y<=24 && g->flight_dy<0) || (g->bird_y>=82 && g->flight_dy>0)) g->flight_dy=-g->flight_dy;
    g->bird_x+=g->flight_dx;
    g->bird_y+=g->flight_dy;
    if(g->phase==FOCUS) {g->camera_x+=g->flight_dx;g->camera_y+=g->flight_dy;}
}
uint32_t rules_focus_blur(const volatile GameState *g) {
    if(g->phase==FRAMING) {
        int dx=g->bird_x-g->camera_x,dy=g->bird_y-g->camera_y;
        if(dx<0) dx=-dx;
        if(dy<0) dy=-dy;
        int outside=dx-FRAME_HALF_W;
        if(dy-FRAME_HALF_H>outside) outside=dy-FRAME_HALF_H;
        return outside<=0?0:(unsigned)bounded(1+outside/6,1,4);
    }
    uint32_t lo=rules_focus_start(g),hi=lo+rules_focus_width(g)-1,pos=g->focus_pos;
    uint32_t distance=pos<lo?lo-pos:(pos>hi?pos-hi:0);
    return distance==0?0:(distance==1?1:(distance<=3?2:(distance<=6?3:(distance<=10?4:5))));
}
enum { PAN_X=96, PAN_Y=40 };
static void sound(volatile GameState *g, unsigned cue) {
    g->sound_event=((g->sound_event+256u)&~255u)|cue;
    /* Queue the cue for the kernel so two cues raised in the same frame are
       both heard instead of the last write winning. */
    for(unsigned i=0;i<4;i++) if(!g->sound_queue[i]) { g->sound_queue[i]=g->sound_event; break; }
}
/* Seawatch: a long stretch with many birds crossing at three sizes and
   speeds. The high bit of a full-period 32-bit LCG splits its states equally,
   so species, size and timing all stay deterministic under one seed. */
static unsigned sea_slot_of(unsigned id) {
    static const uint8_t table[]={2,1,4,5,7,3,8,0,6}; /* species 30..38 in order */
    return table[id-30];
}
static unsigned sea_pick(unsigned seed,unsigned day,unsigned route) {
    static const uint8_t table[16]={37,37,37,38,38,35,35,32,32,31,30,33,34,36,37,38};
    /* A quieter night watch, dominated by nocturnal petrels; a streaked
       shearwater may still pass. These are encounter weights, not population
       estimates or a claim that every shearwater is nocturnal. */
    /* Night stations: fewer birds, and almost all petrels. The storm-petrels
       and Bulwer's petrel are the regular night birds; the shearwater is
       the odd exception, not the rule. */
    static const uint8_t night[16]={36,38,36,38,36,38,36,38,36,38,36,38,36,38,37,37};
    /* OLD FEN's two waters: the inner channel keeps the inshore birds close,
       the open water brings the seabirds in. */
    static const uint8_t inshore[16]={37,37,37,37,37,37,37,37,37,37,33,33,33,38,38,31};
    static const uint8_t offshore[16]={37,37,37,37,36,36,36,38,38,38,33,33,30,31,32,34};
    if(day==3)return night[seed&15u];
    if(route==1)return (seed&63u)==63u?35u:offshore[seed&15u];
    if(route==0)return inshore[seed&15u];
    return table[seed&15u];
}
static void sea_spawn(volatile GameState *g) {
    for (unsigned i=0;i<SEA_FLOCK;i++) {
        if (g->flock[i].state!=SEA_GONE) continue;
        g->random_state=g->random_state*1664525u+1013904223u;
        uint32_t r=g->random_state;
        g->flock[i].species=sea_pick(r>>24,g->sea_day,g->sea_route);
        /* Optional, explicitly selected daylight passage. Never replace
           the ordinary route or the quieter night table by default. */
        if(g->sea_route && g->sea_day==1 && g->seabird_goal && !g->goal_passed) {
            g->flock[i].species=g->seabird_goal;
            g->goal_passed=1;
        }
        g->flock[i].size=(r>>16)&3u;
        if (g->flock[i].size==3) g->flock[i].size=1;
        g->flock[i].y=(int32_t)(44+((r>>8)%52u));
        g->flock[i].state=SEA_MARK;
        /* The generator advances twice per spawn, so bit zero never alternates. */
        if (r&0x8000u) { /* from the left, flying right */
            g->flock[i].x=-30*16;
            g->flock[i].speed=(uint32_t)(20+g->flock[i].size*14);
        } else {
            g->flock[i].x=270*16;
            g->flock[i].speed=(uint32_t)-(int32_t)(20+g->flock[i].size*14);
        }
        return;
    }
}
int campaign_badge_hidden(const volatile GameState *g,unsigned id) {
    return id>=13 && id<=15 && !(g->badges&(1u<<id));
}
static void atlas_badges(volatile GameState *g) {
    unsigned total=rules_atlas_count(g);
    if(total) g->badges|=1u;
    if(total>=10) g->badges|=1u<<1;
    if(total>=20) g->badges|=1u<<2;
    if(total==SPECIES_COUNT) g->badges|=1u<<3;
}
static void badge_banner_set(volatile GameState *g, uint32_t earned) {
    if (!earned) return;
    for (unsigned i=BADGE_COUNT;i--;) if (earned&(1u<<i)) { g->badge_banner_id=i; break; }
    g->badge_banner_ticks=180; /* three seconds, then it drops away on its own */
    sound(g,FX_BADGE);                                      /* a distinct fanfare */
    g->badge_ping++;                                        /* diagnostic counter only */
}
static void shot_resources(volatile GameState *g,unsigned species,int centered);
#include "expedition.h"
static void sea_record(volatile GameState *g, unsigned species) {
    unsigned slot=sea_slot_of(species), bit=1u<<slot;
    int first=!(g->region_seen[g->region]&bit);
    g->seen|=bit;
    g->region_seen[g->region]|=bit;
    if(species<32)g->atlas_seen|=1u<<species;
    else g->atlas_high|=1u<<(species-32);
    g->observations++;
    g->score+=2+(first?6:0)+(g->sea_route==0?1u:0u);   /* calm water, tidy notes */
    sound(g,first?FX_GOLD:FX_SHUTTER);
    unsigned previous=g->badges;
    atlas_badges(g);
    if(g->region_seen[SEA_MAP]==511u) g->badges|=1u<<17;
    badge_banner_set(g,g->badges & ~previous);
}
static void sea_finish_session(volatile GameState *g) {
    g->deck_follow=g->deck_target=g->deck_hold=g->deck_hint=g->deck_last=0;
    if (g->sea_count>g->sea_best) g->sea_best=g->sea_count;
    if(g->sea_count)g->productive_legs++;
    g->sea_day++;
    if (g->productive_legs>=2 && !g->sea_gift) {
        g->sea_gift=1u;
        g->gift_ping++; sound(g,FX_GIFT);
    }
    if (g->sea_day>SEA_SESSIONS) {
        if(g->sea_route && g->productive_legs && g->outer_runs<2)g->outer_runs++;
        if(g->productive_legs==SEA_SESSIONS) g->cleared_mask|=1u<<SEA_MAP;
        if(g->productive_legs==SEA_SESSIONS && !(g->badges&(1u<<16))) {
            g->badges|=1u<<16;
            badge_banner_set(g,1u<<16);
        }
        g->trip_region=REGION_COUNT+1;
        g->phase=RESULTS;
    } else {
        g->sea_clock=0;g->sea_count=0;g->sea_spawn=g->sea_day==3?180u:24u;
        g->sea_event=0;g->sea_event_clock=0;
        g->sea_mark_ticks=0;
        for (unsigned i=0;i<SEA_FLOCK;i++) g->flock[i].state=SEA_GONE;
    }
}
static int reward_tick(volatile GameState *g);
int rules_tick(volatile GameState *g,unsigned held) {
    if(g->phase==RESTART_CONFIRM)return 0;
    g->game_ticks++;
    unsigned old_banner=g->badge_banner_ticks,old_flock=g->flock_ticks;
    if(g->phase==PAUSE) {
        if(g->save_request) return 0; /* the kernel is still answering */
        if(g->menu_screen==5) g->menu_screen=0;
        else if(g->menu_screen==6) g->menu_screen=1;
        else if(g->menu_screen==7) g->menu_screen=2;
        else if(g->menu_screen==3) g->menu_screen=0; /* save finished; quit resets the ROM */
        else if(g->menu_screen==4) g->menu_screen=g->save_result==2 ? MENU_IMPORTED : 2;
        else return 0;
        return 1;
    }
    if(g->phase!=WARDROBE && g->phase!=GIFTS) {
        if (g->badge_banner_ticks) g->badge_banner_ticks--;
        if (g->sad_ticks) g->sad_ticks--;
        if (g->flock_ticks) g->flock_ticks--;
    }
    if(g->phase==SEAWATCH) {
        unsigned old_mark=g->sea_mark_ticks;
        if(!g->sea_clock)photo_sea_tick(g,0);
        g->sea_clock++;
        /* One small thing every crossing: a cut-loose dinghy in the channel,
           dolphins riding the bow out on the open water. */
        if (!g->sea_event && g->sea_clock==SEA_EVENT_AT) {
            g->sea_event = g->sea_route==1 ? 4u : 3u;
            g->sea_event_clock = g->sea_clock+SEA_EVENT_TICKS;
            g->event_points+=g->sea_event==3?2:3;
            g->score += g->sea_event==3u ? 2u : 3u;
            if (g->sea_event==4u && g->sea_spawn>24u) g->sea_spawn-=24u;
            sound(g,FX_SURF);
        }
        if((held&(KEY_LEFT|KEY_RIGHT)) && (g->sea_clock&3u)==0) {
            int dx=!!(held&KEY_RIGHT)-!!(held&KEY_LEFT);
            g->sea_pan=sea_clamp_pan(g,g->sea_pan+dx*SEA_PAN_STEP);
        }
        if (g->sea_mark_ticks) g->sea_mark_ticks--;
        if (g->sea_spawn) g->sea_spawn--;
        else { sea_spawn(g); g->random_state=g->random_state*1664525u+1013904223u;
               /* Night is a quieter watch: about a third of the day rate. */
               g->sea_spawn=g->sea_day==3?240+(g->random_state&127u):55+(g->random_state&63u); }
        for (unsigned i=0;i<SEA_FLOCK;i++) {
            if (g->flock[i].state==SEA_GONE) continue;
            if ((g->sea_clock&1u)) continue; /* the flock steps with the view */
            g->flock[i].x+=(int32_t)g->flock[i].speed;
            if(g->sea_route && !(g->sea_clock&7u)) {
                int y=(int)g->flock[i].y+(((g->sea_clock/8+g->flock[i].species)&15)<8?1:-1);
                g->flock[i].y=bounded(y,44,108);
            }
            int32_t px=g->flock[i].x>>4;
            if (px<-52 || px>292) g->flock[i].state=SEA_GONE;
        }
        deck_track(g);
        if (g->sea_clock>=SEA_SESSION_TICKS) sea_finish_session(g);
        /* Hit testing reads live flock coordinates. Request a presentation
           on every motion step, including the half-step at the lens rim. */
        return (g->sea_clock&1u)==0 || old_mark==1 || g->phase!=SEAWATCH;
    }
    if(g->phase==REWARD_ANIM) return reward_tick(g);
    if(g->phase==FINALE) {
        if (g->finale_ticks) g->finale_ticks--;
        if (!g->finale_ticks) {
            /* Remain at Liaoning. The exit boat offers travel explicitly. */
            g->phase=OVERWORLD;g->notice=MAP_NOTICE_FINISH;
        }
        return (g->finale_ticks&1u)==0 || g->phase==OVERWORLD;
    }
    if(g->phase==PAN) {
        g->idle_ticks++;
        g->encounter_ticks++;
        if(g->trail_mode && !field_search_visible(g)) {
            unsigned beat=g->encounter_ticks&((g->region<12 && g->friends[g->region]==7)?31u:63u);
            if(beat==1 || (beat==15 && g->bird_x>g->camera_x))sound(g,FX_CALL);
        }
        /* The bird keeps hopping about the perch while the player looks for
           it, so the search reads as tracking a live bird, not a still prop. */
        if((g->idle_ticks%6u)==0) {
            g->random_state=g->random_state*1664525u+1013904223u;
            g->bird_x+=(int32_t)((g->random_state>>17)&7u)-3;
            g->bird_y+=(int32_t)((g->random_state>>26)&7u)-3;
            if(g->trail_mode && g->weather==1)g->bird_x+=((g->idle_ticks>>5)&1)?3:-3;
            g->bird_x=bounded(g->bird_x,-PAN_X,PAN_X);
            g->bird_y=bounded(g->bird_y,-PAN_Y,PAN_Y);
        }
        return (g->idle_ticks%4)==0;
    }
    if(g->phase==TITLE) { g->idle_ticks++; return (g->idle_ticks%2)==0; }
    if(g->phase==ABOUT || g->phase==GIFTS) return 0;
    if(g->phase==OVERWORLD) {
        /* A finished province celebration takes over the map before it opens. */
        if (g->finale_ticks) { g->phase=FINALE; return 1; }
        unsigned direction=held&(KEY_LEFT|KEY_RIGHT|KEY_UP|KEY_DOWN);
        if(!direction || direction!=g->walk_held || (direction&(direction-1u)))g->walk_repeat=0;
        g->walk_held=direction;
        if(direction && !(direction&(direction-1u)) && ++g->walk_repeat>=26){
            unsigned map=g->map_book;
            rules_input(g,direction);
            g->walk_repeat=(g->map_book==map)?17:0;
            return 1;
        }
        return world_tick(g);
    }
    if(g->phase==PLAY) {
        ++g->idle_ticks;
        if((g->idle_ticks&511u)==128 || (g->idle_ticks&511u)==192) sound(g,FX_CALL);
        return (g->idle_ticks % 16)==0 || (old_banner && !g->badge_banner_ticks) || (old_flock && !g->flock_ticks);
    }
    if(g->airborne && (g->phase==FRAMING || g->phase==FOCUS)) {
        ++g->flight_ticks;
        if(!(g->flight_ticks%FOCUS_PERIOD)) {
            fly_step(g);
            if(g->phase==FRAMING) {move_camera(g,held);return 1;}
        }
        if(g->phase==FRAMING) return 0;
    }
    if(g->phase==HAPPY) {
        g->focus_ticks++;
        if(g->focus_ticks>=HAPPY_TICKS) {g->phase=g->seen==511?RESULTS:PLAY;return 1;}
        return g->focus_ticks%12==0;
    }
    if(g->phase!=FOCUS) return 0;
    g->focus_ticks++;
    if(g->focus_ticks&(FOCUS_PERIOD-1)) return 0;
    if(g->focus_pos==FOCUS_MAX) g->focus_dir=1;
    else if(g->focus_pos==0) g->focus_dir=0;
    if(g->focus_dir) g->focus_pos--;else g->focus_pos++;
    if(g->focus_stage && g->follow_left && --g->follow_left==0) { leave_observation(g,MSG_ESCAPE,1); sound(g,FX_MISS); }
    return 1;
}
static void reset_trip(volatile GameState *g) {
    g->phase=PLAY; g->habitat=0; g->selection=0;
    g->productive_legs=g->energy_earned=g->flock_ticks=g->sad_ticks=g->badge_banner_ticks=0;
    g->energy=DAY_ENERGY; g->day=1; g->time=0; g->score=0; g->seen=0;
    g->observations=0; g->message=MSG_READY;
    g->location=0;g->alert=0;g->focus_ticks=0;g->focus_pos=0;g->focus_dir=0;g->focus_misses=0;
    g->focus_stage=0;g->follow_left=0;g->stamps=0;
    g->earned_badges=0;g->airborne=0;g->flight_ticks=0;
    g->bird_x=0;g->bird_y=0;g->camera_x=0;g->camera_y=0;g->flight_dx=0;g->flight_dy=0;
}
#include "campaign.h"
void rules_init(volatile GameState *g) {
    volatile uint8_t *state_bytes=(volatile uint8_t *)g;
    for(unsigned i=0;i<sizeof *g;i++) state_bytes[i]=0;
    reset_trip(g);
    campaign_init(g);
    g->magic=0x46454154;g->phase=TITLE;
    g->redraws=0;g->input_count=0;g->random_state=0;
}
static void record_bird(volatile GameState *g) {
    uint32_t id=g->habitat*3+g->selection,bit=1u<<id,mask=7u<<(g->habitat*3);
    const Bird *b=&birds[region_species(g->region,id)];
    if(!(g->seen&mask)) g->score+=3;
    g->energy-=rules_cost(g);g->score+=b->points+(g->time==b->preferred);
    unsigned previous_badges=g->badges;
    unsigned energy_before=g->energy;
    field_record(g,id);
    campaign_record(g,id);
    g->energy_earned=g->energy-energy_before;
    g->earned_badges=g->badges & ~previous_badges;
    badge_banner_set(g,g->earned_badges);
    g->seen|=bit;g->observations++;g->message=MSG_NEW;
    unsigned gold=rules_gold_start(g);
    if(id==rules_subject(g) && !g->focus_misses && g->focus_pos>=gold && g->focus_pos<gold+2) {
        g->stamps|=1u<<(g->day-1);
        g->message=MSG_STAMP;
        if(g->region==9)g->flight_guard=1; /* birch trail shelter */
        if(g->region==10)g->score+=4;     /* mirrored lake bonus */
    }
    if((g->seen&mask)==mask) g->score+=4;
    if(g->seen==511) g->score+=8;
    if(!g->earned_badges) sound(g,!g->focus_misses && g->focus_pos>=gold && g->focus_pos<gold+2?FX_GOLD:FX_SHUTTER);
    if(g->airborne) {
        /* Happy uses the same world-relative position as the perched view. */
        g->bird_x-=120;g->bird_y-=56;g->camera_x=g->camera_y=0;
    }
    g->phase=HAPPY;g->airborne=0;g->focus_ticks=0;g->focus_stage=0;g->follow_left=0;
}
/* Once the glasses centre the bird, the ordinary watch begins: half the
   birds take flight, the rest sit for the focus meter. */
void rules_watch_attempt(volatile GameState *g) {
    g->focus_stage=0;g->follow_left=0;
    g->focus_pos=rules_focus_start(g)-field_focus_lead(g);
    g->focus_ticks=0;g->focus_dir=0;g->focus_misses=0;
    g->random_state=g->random_state*1664525u+1013904223u;
    g->airborne=g->random_state>>31;
    if(g->region==11 && g->trail_mode && g->encounter_ticks>=48)g->airborne=1;
    g->phase=g->airborne?FRAMING:FOCUS;g->message=MSG_FOCUS;
    if(g->airborne) {
        g->bird_x=120+g->bird_x-g->camera_x;
        g->bird_y=56+g->bird_y-g->camera_y;
        g->camera_x=120;g->camera_y=56;
        g->flight_dx=(g->random_state&0x40000000u)?2:-2;
        g->flight_dy=-1;g->flight_ticks=0;
    }
}
static int handle_input(volatile GameState *g, uint32_t keys) {
    uint32_t id;
    if(!(keys&(255u|KEY_R))) return 0;
    g->input_count++;
    /* Any press sweeps the achievement drop away early. */
    if (g->phase==PLAY && !(keys&KEY_START) && g->badge_banner_ticks) g->badge_banner_ticks=0;
    int handled=campaign_input(g,keys);
    if(handled>=0) return handled;
    if(g->phase==HAPPY) {
        if(g->focus_ticks>=12 && (keys&(KEY_A|KEY_B))) {
            g->phase=g->seen==511?RESULTS:PLAY;
            return 1;
        }
        return 0;
    }
    if(g->phase==FRAMING || g->phase==FOCUS) {
        if(keys&KEY_B) {
            if(g->focus_stage) leave_observation(g,MSG_ESCAPE,1);
            else if(g->focus_misses) leave_observation(g,MSG_FLED,1);
            else leave_observation(g,MSG_CANCEL,0);
            return 1;
        }
        if(g->phase==FRAMING) {
            if(keys&(KEY_UP|KEY_DOWN|KEY_LEFT|KEY_RIGHT)) move_camera(g,keys);
            if(keys&KEY_A) {
                if(rules_framed(g)) {
                    g->phase=FOCUS;g->message=MSG_FOCUS;
                    /* Keep the locked frame and bird exactly where the player aimed. */
                    g->flight_ticks &= ~(FOCUS_PERIOD-1u);
                } else {
                    g->message=MSG_MISS;
                    if(++g->focus_misses==3) leave_observation(g,MSG_FLED,1);
                }
            }
            return !!(keys&(KEY_A|KEY_UP|KEY_DOWN|KEY_LEFT|KEY_RIGHT));
        }
        if(!(keys&KEY_A)) return 0;
        uint32_t lo=rules_focus_start(g);
        if(g->focus_pos>=lo && g->focus_pos<lo+rules_focus_width(g)) {
            id=g->habitat*3+g->selection;
            if(birds[region_species(g->region,id)].cost>1 && !g->focus_stage) {
                g->focus_stage=1;
                g->follow_left=campaign_follow_time(g);
                g->message=MSG_TRACK;
            } else record_bird(g);
        }
        else {
            g->focus_misses++;g->message=MSG_MISS;
            if(g->focus_misses==3) leave_observation(g,MSG_FLED,1);
        }
        return 1;
    }
    if(keys&KEY_LEFT) {g->habitat=g->habitat?g->habitat-1:2;g->message=MSG_READY;}
    else if(keys&KEY_RIGHT) {g->habitat=g->habitat==2?0:g->habitat+1;g->message=MSG_READY;}
    else if(keys&KEY_UP) {g->selection=g->selection?g->selection-1:2;g->message=MSG_READY;}
    else if(keys&KEY_DOWN) {g->selection=g->selection==2?0:g->selection+1;g->message=MSG_READY;}
    else if(keys&KEY_B) {
        if(g->day==3) {
            if(g->reminder_map==g->region)g->reminder=0;
            g->phase=RESULTS;g->message=MSG_DONE;
        }
        else {g->day++;g->time++;g->energy=DAY_ENERGY;g->alert=0;g->message=MSG_DAY;expedition_day(g);}
    } else if(keys&KEY_A) {
        id=g->habitat*3+g->selection;
        if (g->flock_ticks) { /* a passing flock: snap it for a bonus */
            g->score+=3;
            g->flock_ticks=0;
            g->message=MSG_FLOCK;
            sound(g,FX_WINGS);
            return 1;
        }
        if(g->seen&(1u<<id)) {g->message=MSG_SEEN;return 1;}
        if(birds[region_species(g->region,id)].cost==3 && birds[region_species(g->region,id)].preferred!=g->time) {g->message=MSG_HIDDEN;return 1;}
        if(rules_cost(g)>g->energy) {g->message=MSG_TIRED;return 1;}
        /* The bird sits somewhere in the glass. Find it before the shutter. */
        g->idle_ticks=0;
        g->random_state=g->random_state*1664525u+1013904223u;
        g->bird_x=(int32_t)(((g->random_state>>16)*(2*PAN_X+1))>>16)-PAN_X;
        g->bird_y=(int32_t)(((g->random_state&65535u)*(2*PAN_Y+1))>>16)-PAN_Y;
        int camera_x,camera_y;
        field_search_camera(g,&camera_x,&camera_y);
        g->encounter_ticks=g->trail_solved=0;
        g->tracking=g->active_pan=0;
        if(g->trail_mode) {
            camera_x=g->bird_x+((g->random_state&1)?108:-108);
            camera_y=g->bird_y+6;
        }
        g->camera_x=camera_x;g->camera_y=camera_y;
        g->phase=PAN;
        g->message=MSG_FOCUS;
    }
    return 1;
}

int rules_input(volatile GameState *g, uint32_t keys) {
    if((keys&KEY_R) && g->phase!=RESTART_CONFIRM && g->phase!=WARDROBE && g->phase!=PAUSE && g->phase!=FOCUS && g->phase!=FRAMING && g->phase!=HAPPY && g->phase!=GIFTS && g->phase!=REWARD_ANIM && g->phase!=WHARF_CONFIRM) {
        g->input_count++;
        g->pause_return=g->phase;
        g->phase=PAUSE;
        g->menu_row=0;
        g->menu_screen=5; /* refresh slot summaries before showing the menu */
        g->save_request=(4u<<8);
        g->save_result=0;
        return 1;
    }
    if(g->phase!=OVERWORLD || !(keys&g->walk_held))g->walk_repeat=0;
    unsigned phase=g->phase, map=g->map_book, x=g->map_x, y=g->map_y;
    unsigned assist=g->assist, stage=g->focus_stage, misses=g->focus_misses;
    unsigned flush=g->flush_ticks,old_event=g->sound_event;
    if(!handle_input(g,keys)) return 0;
    /* Handlers that hand over a keepsake queue their own chime; the generic
       per-input page rustle would replace it in the same tick. */
    if(g->sound_event!=old_event || g->phase==REWARD_ANIM) return 1;
    unsigned cue=FX_PAGE;
    if(g->phase==HAPPY) return 1; /* record_bird chose the shutter sound */
    if(assist!=g->assist) cue=FX_FREE;
    else if(map!=g->map_book) cue=FX_TRAVEL;
    else if(phase==OVERWORLD && g->phase==OVERWORLD) {
        if(g->flush_ticks>flush) cue=FX_WINGS;
        else if(x!=g->map_x || y!=g->map_y) {
            /* Sound follows the path by the wetland pool. The deck is
               timber. Returning from a watch should not change terrain. */
            cue=map<REGION_COUNT && beside(g,world_perch_x(map,1),world_perch_y(map,1))
                ?FX_WATER:FX_STEP;
        }
        else if(g->notice==MAP_NOTICE_LOCKED) cue=FX_MISS;
        else return 1;
    } else if(g->phase==NPC_DIALOG) cue=FX_TALK;
    else if(g->phase==WARDROBE) cue=FX_CLOTH;
    else if(phase==PLAY && g->phase==PAN) cue=FX_PEEK;
    else if((phase==FRAMING && g->phase==FOCUS) || (!stage && g->focus_stage)) cue=FX_LOCK;
    else if(misses<g->focus_misses || (g->phase==PLAY &&
          (g->message==MSG_FLED || g->message==MSG_TIRED || g->message==MSG_HIDDEN))) cue=FX_MISS;
    else if(phase==PLAY && (keys&KEY_B)) cue=FX_REST;
    sound(g,cue);
    return 1;
}
