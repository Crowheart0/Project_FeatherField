#include "rules.h"
#include "species_data.h"
uint32_t rules_count(uint32_t bits) {
    uint32_t n=0;
    while(bits) { n+=bits&1u; bits>>=1; }
    return n;
}
uint32_t rules_cost(const volatile GameState *g) {
    uint32_t id=g->habitat*3+g->selection;
    if(g->seen&(1u<<id)) return 0;
    return campaign_cost(g,birds[region_species(g->region,id)].cost);
}
uint32_t rules_focus_start(const volatile GameState *g) {
    unsigned id=g->habitat*3+g->selection, offset=id*7+g->day*3;
    if(birds[region_species(g->region,id)].cost==1) return 18+offset%19;
    if(g->focus_stage) return 40+offset%9;
    return 12+offset%8;
}
uint32_t rules_focus_width(const volatile GameState *g) {
    uint32_t cost=birds[region_species(g->region,g->habitat*3+g->selection)].cost;
    unsigned width=g->focus_stage?(cost==2?8:6):(cost==1?18:(cost==2?12:8));
    unsigned id=region_species(g->region,g->habitat*3+g->selection);
    if(species_rarity(id)>=3) width--;
    return campaign_focus_width(g,width);
}
uint32_t rules_subject(const volatile GameState *g) {
    static const uint8_t subjects[]={4,3,2};
    return subjects[g->day-1];
}
uint32_t rules_gold_start(const volatile GameState *g) {
    return rules_focus_start(g)+(rules_focus_width(g)-2)/2;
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
}
static int bounded(int value,int low,int high) {
    return value<low?low:(value>high?high:value);
}
static void move_camera(volatile GameState *g,unsigned keys) {
    int dx=!!(keys&KEY_RIGHT)-!!(keys&KEY_LEFT);
    int dy=!!(keys&KEY_DOWN)-!!(keys&KEY_UP);
    g->camera_x=bounded(g->camera_x+6*dx,22,218);
    g->camera_y=bounded(g->camera_y+5*dy,32,84);
}
int rules_framed(const volatile GameState *g) {
    int dx=g->bird_x-g->camera_x,dy=g->bird_y-g->camera_y;
    return dx>=-FRAME_HALF_W && dx<=FRAME_HALF_W && dy>=-FRAME_HALF_H && dy<=FRAME_HALF_H;
}
static void fly_step(volatile GameState *g) {
    if(g->bird_x<=28 || g->bird_x>=212) g->flight_dx=-g->flight_dx;
    if(g->bird_y<=38 || g->bird_y>=78) g->flight_dy=-g->flight_dy;
    g->bird_x+=g->flight_dx;
    g->bird_y+=g->flight_dy;
    if(g->phase==FOCUS) {g->camera_x=g->bird_x;g->camera_y=g->bird_y;}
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
int rules_tick(volatile GameState *g,unsigned held) {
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
    if(g->focus_stage && --g->follow_left==0) leave_observation(g,MSG_ESCAPE,1);
    return 1;
}
static void reset_trip(volatile GameState *g) {
    g->phase=PLAY; g->habitat=0; g->selection=0;
    g->energy=DAY_ENERGY; g->day=1; g->time=0; g->score=0; g->seen=0;
    g->observations=0; g->message=MSG_READY;
    g->location=0;g->alert=0;g->focus_ticks=0;g->focus_pos=0;g->focus_dir=0;g->focus_misses=0;
    g->focus_stage=0;g->follow_left=0;g->stamps=0;
    g->earned_badges=0;g->airborne=0;g->flight_ticks=0;
    g->bird_x=0;g->bird_y=0;g->camera_x=0;g->camera_y=0;g->flight_dx=0;g->flight_dy=0;
}
#include "campaign.h"
void rules_init(volatile GameState *g) {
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
    g->alert=g->habitat==g->location?(g->alert<2?g->alert+1:2):1;
    unsigned previous_badges=g->badges;
    campaign_record(g,id);
    g->earned_badges=g->badges & ~previous_badges;
    g->location=g->habitat;g->seen|=bit;g->observations++;g->message=MSG_NEW;
    unsigned gold=rules_gold_start(g);
    if(id==rules_subject(g) && !g->focus_misses && g->focus_pos>=gold && g->focus_pos<gold+2) {
        g->stamps|=1u<<(g->day-1);
        g->message=MSG_STAMP;
    }
    if((g->seen&mask)==mask) g->score+=4;
    if(g->seen==511) g->score+=8;
    g->phase=HAPPY;g->airborne=0;g->focus_ticks=0;g->focus_stage=0;g->follow_left=0;
}
int rules_input(volatile GameState *g, uint32_t keys) {
    uint32_t id;
    if(!(keys&255u)) return 0;
    g->input_count++;
    int handled=campaign_input(g,keys);
    if(handled>=0) return handled;
    if(g->phase==HAPPY) return 0;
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
                    g->camera_x=g->bird_x;g->camera_y=g->bird_y;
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
        if(g->day==3) {g->phase=RESULTS;g->message=MSG_DONE;}
        else {g->day++;g->time++;g->energy=DAY_ENERGY;g->alert=0;g->message=MSG_DAY;}
    } else if(keys&KEY_A) {
        id=g->habitat*3+g->selection;
        if(g->seen&(1u<<id)) {g->message=MSG_SEEN;return 1;}
        if(birds[region_species(g->region,id)].cost==3 && birds[region_species(g->region,id)].preferred!=g->time) {g->message=MSG_HIDDEN;return 1;}
        if(rules_cost(g)>g->energy) {g->message=MSG_TIRED;return 1;}
        g->focus_pos=0;g->focus_ticks=0;g->focus_dir=0;g->focus_misses=0;
        /* The high bit of this full-period 32-bit LCG splits its states equally. */
        g->random_state=g->random_state*1664525u+1013904223u;
        g->airborne=g->random_state>>31;
        g->phase=g->airborne?FRAMING:FOCUS;g->message=MSG_FOCUS;
        if(g->airborne) {
            g->bird_x=166;g->bird_y=64;g->camera_x=106;g->camera_y=64;
            g->flight_dx=(g->random_state&0x40000000u)?2:-2;
            g->flight_dy=-1;g->flight_ticks=0;
        }
    }
    return 1;
}
