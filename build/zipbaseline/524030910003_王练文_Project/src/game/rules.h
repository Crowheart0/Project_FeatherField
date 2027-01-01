#ifndef FEATHER_RULES_H
#define FEATHER_RULES_H
#include <stdint.h>
enum { KEY_A=1, KEY_B=2, KEY_SELECT=4, KEY_START=8, KEY_RIGHT=16,
       KEY_LEFT=32, KEY_UP=64, KEY_DOWN=128 };
enum { TITLE, PLAY, RESULTS, JOURNAL, FOCUS, HAPPY, FRAMING, OVERWORLD, NPC_DIALOG, ACHIEVEMENTS, ROUTES };
enum { MSG_READY, MSG_NEW, MSG_SEEN, MSG_TIRED, MSG_HIDDEN, MSG_DAY, MSG_DONE,
       MSG_FOCUS, MSG_MISS, MSG_FLED, MSG_CANCEL, MSG_TRACK, MSG_ESCAPE, MSG_STAMP, MSG_COVERED };
enum { DAY_ENERGY=9, FOCUS_MAX=60, FOCUS_PERIOD=4, HAPPY_TICKS=72, FOLLOW_STEPS=84 };
typedef struct {
    uint32_t magic, phase, habitat, selection, energy, day, time;
    uint32_t score, seen, observations, message, redraws, input_count;
    uint32_t location, alert, focus_ticks, focus_pos, focus_dir, focus_misses;
    uint32_t focus_stage, follow_left, stamps;
    uint32_t random_state, airborne, flight_ticks;
    int32_t bird_x, bird_y, camera_x, camera_y, flight_dx, flight_dy;
    uint32_t region, unlocked, map_x, map_y, facing, atlas_seen, atlas_page;
    uint32_t region_seen[12], cleared_mask, journal_return, trip_region, map_book;
    uint32_t route_cursor, badge_page, badges, boss_mask, cheat_step, assist;
    uint32_t tide_pass, time_chain, flight_guard, clean_count, flight_count, earned_badges;
} GameState;
typedef struct {
    const char *name, *scientific, *note;
    uint32_t cost, points, preferred;
} Bird;
enum { REGION_COUNT=12, SPECIES_COUNT=30 };
extern const Bird birds[SPECIES_COUNT];
unsigned region_species(unsigned region,unsigned slot);
unsigned species_rarity(unsigned id);
uint32_t species_galliform_mask(void);
int world_walkable(unsigned map,unsigned x,unsigned y);
unsigned world_guide_x(unsigned map);
unsigned world_guide_y(unsigned map);
unsigned world_post_x(unsigned map);
unsigned world_post_y(unsigned map);
unsigned campaign_goal(unsigned map);
unsigned campaign_boss_slot(unsigned map);
int campaign_boss_target(const volatile GameState *g);
unsigned campaign_cost(const volatile GameState *g,unsigned base);
unsigned campaign_focus_width(const volatile GameState *g,unsigned width);
unsigned campaign_follow_time(const volatile GameState *g);
int campaign_penalty(volatile GameState *g);
const char *campaign_badge_name(unsigned id);
const char *campaign_badge_goal(unsigned id);
void rules_init(volatile GameState *g);
int rules_input(volatile GameState *g, uint32_t keys);
uint32_t rules_count(uint32_t bits);
uint32_t rules_cost(const volatile GameState *g);
uint32_t rules_focus_start(const volatile GameState *g);
uint32_t rules_focus_width(const volatile GameState *g);
uint32_t rules_focus_blur(const volatile GameState *g);
uint32_t rules_subject(const volatile GameState *g);
uint32_t rules_gold_start(const volatile GameState *g);
enum { FRAME_HALF_W=14, FRAME_HALF_H=10 };
int rules_framed(const volatile GameState *g);
int rules_tick(volatile GameState *g, unsigned held);
#endif
