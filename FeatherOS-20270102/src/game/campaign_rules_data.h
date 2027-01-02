/* One bit per walkable x coordinate, rows y=1..5. Shared by the game
   renderer and movement rules so every marked bridge is traversable. */
static const struct {
    uint16_t trail[5];
    uint8_t guide_x, guide_y, post_x, post_y;
} province_map[REGION_COUNT+1] = {
    {{0x3e00, 0x03e0, 0x0020, 0x003e, 0x0000}, 3, 4, 13, 1},
    {{0x3f00, 0x011e, 0x0110, 0x01f0, 0x0000}, 4, 2, 13, 1},
    {{0x07c0, 0x0440, 0x047e, 0x0400, 0x3c00}, 5, 3, 13, 5},
    {{0x00f0, 0x0090, 0x3f90, 0x001e, 0x0000}, 6, 1, 13, 3},
    {{0x003e, 0x3c20, 0x0420, 0x0420, 0x07e0}, 4, 1, 13, 2},
    {{0x3f00, 0x0100, 0x01f0, 0x0010, 0x001e}, 6, 3, 13, 1},
    {{0x3c00, 0x07ce, 0x0048, 0x0078, 0x0000}, 5, 4, 13, 1},
    {{0x01e0, 0x3120, 0x113e, 0x1f00, 0x0000}, 7, 1, 13, 2},
    {{0x3800, 0x08f0, 0x0890, 0x089e, 0x0f80}, 6, 2, 13, 1},
    {{0x000e, 0x3c08, 0x0478, 0x0440, 0x07c0}, 5, 3, 13, 2},
    {{0x1e00, 0x1200, 0x33e0, 0x0020, 0x003e}, 7, 3, 13, 3},
    {{0x0f80, 0x089e, 0x0890, 0x3890, 0x00f0}, 9, 1, 13, 4},
    {{0x01e0, 0x03f0, 0x0ffc, 0x3ffc, 0x07f8}, 6, 3, 12, 4},
};

/* Woodland branch, wetland pool, and meadow edge, in habitat order.
   Each perch borders a walkable square on the illustrated trail. */
static const uint8_t perches[REGION_COUNT+1][3][2] = {
    {{8,2},{5,3},{11,1}}, {{5,4},{8,2},{11,1}}, {{2,3},{7,1},{10,4}},
    {{2,4},{10,3},{7,3}}, {{1,1},{10,3},{7,5}}, {{2,5},{8,2},{11,1}},
    {{2,2},{8,2},{11,1}}, {{3,3},{10,4},{12,2}}, {{2,4},{8,5},{11,2}},
    {{2,1},{8,5},{11,2}}, {{2,5},{9,2},{12,1}}, {{2,2},{6,5},{11,3}},
    {{8,1},{4,2},{10,5}}
};
unsigned world_perch_x(unsigned map,unsigned habitat) { return perches[map][habitat][0]; }
unsigned world_perch_y(unsigned map,unsigned habitat) { return perches[map][habitat][1]; }
unsigned world_exit_x(unsigned map) { (void)map; return 14; }
unsigned world_exit_y(unsigned map) { return province_map[map].post_y; }

/* The left edge leads back to the previous map; the sea deck has no shore. */
unsigned world_west_y(unsigned map) {
    if (map<1 || map>=SEA_MAP) return 0;
    for (unsigned y=1;y<=5;y++)
        if (province_map[map].trail[y-1] & 2u) return y;
    return 1;
}

#include "hide_data.h"
int world_walkable(unsigned map,unsigned x,unsigned y) {
    return world_trail(map,x,y) || hide_here(map,x,y);
}
int world_trail(unsigned map, unsigned x, unsigned y) {
    if(map>SEA_MAP) return 0;
    if(x==world_exit_x(map)) return y==world_exit_y(map);
    if(x==0 && map>=1 && map<SEA_MAP) return y==world_west_y(map);
    return x <= 13 && y >= 1 && y <= 5 &&
           (province_map[map].trail[y-1] & (1u << x)) != 0;
}
unsigned world_guide_x(unsigned map) { return province_map[map].guide_x; }
unsigned world_guide_y(unsigned map) { return province_map[map].guide_y; }
unsigned world_post_x(unsigned map) { return province_map[map].post_x; }
unsigned world_post_y(unsigned map) { return province_map[map].post_y; }
unsigned world_spawn_x(unsigned map) { return world_guide_x(map) - 1; }
unsigned world_spawn_y(unsigned map) { return world_guide_y(map); }
/* The Nanhui wharf: recruit four birders, then set sail from here. */
unsigned world_dock_x(unsigned map) { (void)map; return 9; }
unsigned world_dock_y(unsigned map) { (void)map; return 1; }

unsigned campaign_goal(unsigned map) { return 3 + map % 3 + map / 6; }
unsigned campaign_boss_slot(unsigned map) {
    static const uint8_t subjects[] = {5, 2, 8, 5};
    return map % 3 == 2 ? subjects[map / 3] : 9;
}
int campaign_boss_target(const volatile GameState *g) {
    return g->habitat * 3 + g->selection == campaign_boss_slot(g->region);
}

static const char *const badge_text[BADGE_COUNT][2] = {
    {"FIRST FRAME", "RECORD YOUR FIRST BIRD"},
    {"POCKET GUIDE", "RECORD 10 SPECIES"},
    {"WIDE LENS", "RECORD 20 SPECIES"},
    {"COMPLETE ATLAS", "RECORD ALL 39 SPECIES"},
    {"GALLIFORM CLUB", "RECORD ALL 4 GALLIFORMES"},
    {"STEADY HAND", "TAKE 10 MISS-FREE PHOTOS"},
    {"WING TRACKER", "PHOTOGRAPH 5 FLYING BIRDS"},
    {"LOCAL EXPERT", "FIND ALL 9 AT ONE STOP"},
    {"TIDELAND SEAL", "QUALIFY THE JIANGSU BOSS"},
    {"EVERGREEN SEAL", "QUALIFY THE HUNAN BOSS"},
    {"HIGHLAND SEAL", "QUALIFY THE GUIZHOU BOSS"},
    {"SNOWLAND SEAL", "QUALIFY THE LIAONING BOSS"},
    {"GRAND TOUR", "CLEAR ALL 12 PROVINCES"},
    {"STAMP ALBUM", "EARN 3 STAMPS IN ONE TRIP"},
    {"GOLDEN WING", "CLEAN GOLD PHOTO IN FLIGHT"},
    {"TIDEWALKER", "USE A TIDE PASS TO CROSS"},
    {"SEA LEGS", "MARK A BIRD IN ALL 3 WATCHES"},
    {"PELAGIC CLUB", "RECORD ALL 9 SEA BIRDS"}
};
const char *campaign_badge_name(unsigned id) { return badge_text[id][0]; }
const char *campaign_badge_goal(unsigned id) { return badge_text[id][1]; }
