#ifndef FEATHER_RULES_H
#define FEATHER_RULES_H
#include <stdint.h>
#include "field_sound.h"
enum { KEY_A=1, KEY_B=2, KEY_SELECT=4, KEY_START=8, KEY_RIGHT=16,
       KEY_LEFT=32, KEY_UP=64, KEY_DOWN=128, KEY_R=256 };
enum { TITLE, PLAY, RESULTS, JOURNAL, FOCUS, HAPPY, FRAMING, OVERWORLD, NPC_DIALOG, ACHIEVEMENTS, ROUTES, WARDROBE, TUTORIAL, PAUSE, SEA_PORT, SEAWATCH, PAN, ABOUT, REWARD_ANIM, GIFTS, FINALE, WHARF_CONFIRM, RESTART_CONFIRM, FIELD_BOOK, TEAM_PICK, BOND, HIDE, BOND_FILE, HIDE_FILE };
enum { SAVE_SLOTS=4 };
/* Normal summaries set bit 31. These values describe a non-loadable slot. */
enum { SLOT_EMPTY, SLOT_V2, SLOT_PREVIOUS, SLOT_DAMAGED, SLOT_FOREIGN };
enum { MENU_IMPORT=9, MENU_REPLACE=10, MENU_IMPORTED=11, MENU_QUIT=12 };
enum { SEA_MAP=12, SEA_CREW=4, SEA_BIRD_MASK=0x1FFu<<30 };
enum { SEA_SESSIONS=3, SEA_SESSION_TICKS=900, SEA_FLOCK=6, SEA_CENTER_X=120, SEA_CENTER_Y=80, SEA_BINOC_R=48, SEA_MONOC_R=34, SEA_ZOOM=2, SEA_PAN_STEP=6, SEA_EVENT_AT=420, SEA_EVENT_TICKS=180, FINALE_TICKS=260 };
enum { MAP_NOTICE_NONE, MAP_NOTICE_LOCKED, MAP_NOTICE_FINISH, MAP_NOTICE_ARRIVAL };
enum { MSG_READY, MSG_NEW, MSG_SEEN, MSG_TIRED, MSG_HIDDEN, MSG_DAY, MSG_DONE,
       MSG_FOCUS, MSG_MISS, MSG_FLED, MSG_CANCEL, MSG_TRACK, MSG_ESCAPE, MSG_STAMP, MSG_COVERED, MSG_FLOCK };
enum { DAY_ENERGY=9, FOCUS_MAX=60, FOCUS_PERIOD=4, HAPPY_TICKS=72, FOLLOW_STEPS=84 };
enum { SEA_MARK=0, SEA_TALLIED=1, SEA_GONE=2 };
/* Score components occupy five bits each. Scene holds the pixel anchor,
   wing/pose phase, habitat, filter and lighting frozen at the shutter. */
typedef struct { uint32_t meta, points, scene; } PhotoPrint;
enum { PRINT_BEST=0, PRINT_ACTION=1, PRINT_LAST=5, PRINT_PIN=6, PRINT_FIRST=7 };
typedef struct {
    uint32_t magic, phase, habitat, selection, energy, day, time;
    uint32_t score, seen, observations, message, redraws, input_count;
    uint32_t location, alert, focus_ticks, focus_pos, focus_dir, focus_misses;
    uint32_t focus_stage, follow_left, stamps;
    uint32_t random_state, airborne, flight_ticks;
    int32_t bird_x, bird_y, camera_x, camera_y, flight_dx, flight_dy;
    uint32_t region, unlocked, map_x, map_y, facing, atlas_seen, atlas_page;
    uint32_t region_seen[13], cleared_mask, journal_return, trip_region, map_book;
    uint32_t route_cursor, badge_page, badges, boss_mask, cheat_step, assist;
    uint32_t tide_pass, time_chain, flight_guard, clean_count, flight_count, earned_badges;
    uint32_t badge_banner_ticks, badge_banner_id;
    uint32_t sad_ticks;
    uint32_t flock_ticks;
    uint32_t world_ticks, flush_ticks, wild_slot, encounter, notice, start_habitat;
    uint32_t wardrobe_row, gender, hair, hat, shirt, pants;
    uint32_t guide_step, reply, branch, tutorial_page, guide_seen, tutorial_seen;
    uint32_t idle_ticks, sound_event;
    uint32_t audio_off; /* bit0 music muted, bit1 effects muted */
    uint32_t reward_flags, filter, pin, bonus_track;
    uint32_t pause_return, menu_row, menu_screen;
    uint32_t save_request, save_result;
    uint32_t save_slots[SAVE_SLOTS];
    uint32_t crew;
    uint32_t game_ticks, cheat_ticks;
    uint32_t scope, sea_day, sea_clock, sea_count, sea_best, sea_spawn;
    uint32_t sea_mark_ticks, sea_mark_id;
    uint32_t sea_gift, sea_route;   /* 0 inner channel, 1 open water */
    uint32_t sea_event, sea_event_clock; /* 0 none, 3 dinghy, 4 dolphins */
    struct { int32_t x, y; uint32_t size, speed, species, state; } flock[SEA_FLOCK];
    /* The scope slides along the horizon so a distant flock can be found
       without leaving the deck. Appended so saved offsets stay put. */
    int32_t sea_pan;
    uint32_t about_gift, badge_ping, gift_ping;
    /* Ticks of the closing celebration that runs once the last province is
       walked; it hands the walker to the wharf when it runs out. */
    uint32_t finale_ticks;
    /* Which page the keepsake card returns to when it is dismissed, and
       whether the closing celebration has already been played. */
    uint32_t reward_return, finale_played;
    /* Appended observation words preserve every existing save/state offset.
       A nonzero sequence is published only after the complete Mode 3 draw. */
    uint32_t render_busy, render_seq;
    uint32_t host_clock; /* kernel monotonic 60 Hz time; zero on native GBA */
    /* Sound events queued during one game frame; the kernel drains them
       in order, so two cues in the same frame are not lost. */
    uint32_t sound_queue[4];
    /* Atlas bits for species 32..38 (species<32 stay in atlas_seen). */
    uint32_t atlas_high;
    uint32_t restart_return, productive_legs, energy_earned;
    /* New fields are appended. Legacy journals import only the common prefix. */
    uint32_t squad, deck_target, deck_hold, deck_stamps, deck_last;
    uint32_t deck_hint, deck_bonus, crew_cursor, squad_draft, album_cursor;
    uint32_t book_page, favorite, first_photo, best_photo, outer_runs;
    uint32_t season, weather, trail_mode, trail_solved, trail_marks;
    uint32_t trip_marks, reminder, reminder_map, seabird_goal, goal_passed;
    uint32_t photo_flags, best_rating;
    uint32_t wish, book_region, challenge_slot, challenge_done;
    uint32_t encounter_ticks, trip_hits, record_count;
    uint32_t behavior[39], photo[39], origin[39];
    uint32_t friends[12], visits[12], seasonal[4];
    int32_t deck_origin;
    uint32_t event_points;
    uint32_t quit_after_save, deck_follow, plan_gold;
    uint32_t walk_held,walk_repeat;
    uint32_t photo_mode,photo_detail,catalogue,last_id,improved,active_pan;
    uint32_t tracking,track_slot,track_ticks,track_steps;
    int32_t track_pan;
    PhotoPrint last_print,first_print,pinned_print;
    uint32_t first_context[39];
    PhotoPrint prints[39][4];
    /* Append only. Each low 12-bit mask uses one bit per mainland guide.
       Upgrades from the 3548-byte camera journal import none of this tail. */
    uint32_t request_on, request_alt, request_ready, request_done;
    uint32_t hide_found, hide_pass, hide_new, bond_page, bond_choice;
} GameState;
typedef struct {
    const char *name, *scientific, *note;
    uint32_t cost, points, preferred;
} Bird;
enum { REGION_COUNT=12, SPECIES_COUNT=39, LAND_MASK=(1u<<REGION_COUNT)-1,
       BADGE_COUNT=18, BADGES_PER_PAGE=4, BADGE_PAGES=(BADGE_COUNT+BADGES_PER_PAGE-1)/BADGES_PER_PAGE };
extern const Bird birds[SPECIES_COUNT];
unsigned region_species(unsigned region,unsigned slot);
unsigned species_rarity(unsigned id);
unsigned behavior_possible(unsigned id);
unsigned behavior_where(unsigned id,unsigned pose);
unsigned print_total(unsigned points);
unsigned print_stars(unsigned points);
PhotoPrint album_view(const volatile GameState *g,unsigned id,unsigned mode);
int album_will_unpin(const volatile GameState *g,unsigned id,PhotoPrint p);
int species_is_guest(unsigned id);
const char *species_rarity_text(unsigned id);
uint32_t species_galliform_mask(void);
int world_tick(volatile GameState *g);
unsigned world_perch_x(unsigned map,unsigned habitat);
unsigned world_perch_y(unsigned map,unsigned habitat);
int world_observe_here(const volatile GameState *g);
int deck_ready(const volatile GameState *g);
unsigned plan_gold_only(const volatile GameState *g);
unsigned plan_options(const volatile GameState *g);
unsigned guide_lead(const volatile GameState *g,unsigned target);
unsigned field_team(const volatile GameState *g);
unsigned world_perch_slot(const volatile GameState *g,unsigned habitat);
unsigned world_exit_x(unsigned map);
unsigned world_exit_y(unsigned map);
unsigned world_west_y(unsigned map);
unsigned bond_target(unsigned map,unsigned choice);
int hide_here(unsigned map,unsigned x,unsigned y);
int hide_near(unsigned map,unsigned x,unsigned y);
unsigned hide_direction(unsigned map);
const char *hide_hint(unsigned map);
int world_trail(unsigned map,unsigned x,unsigned y);
int world_walkable(unsigned map,unsigned x,unsigned y);
unsigned world_guide_x(unsigned map);
unsigned world_guide_y(unsigned map);
unsigned world_dock_x(unsigned map);
unsigned world_dock_y(unsigned map);
unsigned world_post_x(unsigned map);
unsigned world_post_y(unsigned map);
unsigned world_spawn_x(unsigned map);
unsigned world_spawn_y(unsigned map);
unsigned campaign_goal(unsigned map);
unsigned campaign_boss_slot(unsigned map);
int campaign_boss_target(const volatile GameState *g);
unsigned campaign_cost(const volatile GameState *g,unsigned base);
unsigned campaign_slot_cost(const volatile GameState *g,unsigned slot);
unsigned campaign_focus_width(const volatile GameState *g,unsigned width);
unsigned campaign_follow_time(const volatile GameState *g);
int campaign_penalty(volatile GameState *g);
int campaign_badge_hidden(const volatile GameState *g,unsigned id);
const char *campaign_badge_name(unsigned id);
const char *campaign_badge_goal(unsigned id);
void rules_init(volatile GameState *g);
void rules_watch_attempt(volatile GameState *g);
int rules_input(volatile GameState *g, uint32_t keys);
uint32_t rules_count(uint32_t bits);
int rules_atlas_has(const volatile GameState *g,unsigned species);
unsigned rules_atlas_count(const volatile GameState *g);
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
