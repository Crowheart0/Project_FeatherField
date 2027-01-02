#ifndef FEATHER_FIELD_ACTIVITY_H
#define FEATHER_FIELD_ACTIVITY_H
#include "rules.h"

/* Pure encounter presentation: no RNG draw, timer change, or saved fields.
 * The four values match the existing bird pose renderer. These are authored
 * game activities, not a species behavior or conservation classification. */
enum { FIELD_FORAGE, FIELD_SING, FIELD_REST, FIELD_FLUTTER };
static inline unsigned species_activity(unsigned id,unsigned habitat,unsigned time) {
    static const uint8_t activity[SPECIES_COUNT]={
        FIELD_SING, FIELD_SING, FIELD_REST, FIELD_FORAGE, FIELD_FORAGE,
        FIELD_FORAGE, FIELD_FORAGE, FIELD_SING, FIELD_FLUTTER,
        FIELD_FLUTTER, FIELD_FORAGE, FIELD_FLUTTER, FIELD_FLUTTER,
        FIELD_FORAGE, FIELD_SING, FIELD_SING, FIELD_REST, FIELD_FLUTTER,
        FIELD_SING, FIELD_FORAGE, FIELD_REST, FIELD_SING, FIELD_FLUTTER,
        FIELD_FORAGE, FIELD_FORAGE, FIELD_FORAGE, FIELD_FORAGE,
        FIELD_REST, FIELD_FORAGE, FIELD_FORAGE,
        FIELD_FLUTTER, FIELD_FLUTTER, FIELD_REST, FIELD_FLUTTER,
        FIELD_FLUTTER, FIELD_FLUTTER, FIELD_FLUTTER, FIELD_FLUTTER, FIELD_FLUTTER
    };
    unsigned action=activity[id];
    if(time==birds[id].preferred) return action;
    if(time==1 && action!=FIELD_FORAGE) return FIELD_REST;
    if(habitat==1) return FIELD_FORAGE;
    return ((id+time)&1u)?FIELD_FLUTTER:FIELD_FORAGE;
}
static inline unsigned field_activity(const volatile GameState *g) {
    return species_activity(region_species(g->region,g->habitat*3+g->selection),g->habitat,g->time);
}
static inline unsigned field_activity_beat(const volatile GameState *g) {
    unsigned id=region_species(g->region,g->habitat*3+g->selection);
    return ((g->idle_ticks>>4)+id*3+g->time)&7u;
}
static inline const char *field_activity_cue(const volatile GameState *g) {
    static const char *const cue[]={
        "FORAGING - WATCH THE GROUND", "SINGING - FOLLOW THE CALL",
        "RESTING - SCAN THE PERCH", "FLUTTERING - WATCH THE WINGS"
    };
    return cue[field_activity(g)];
}

/* Same dual circles as lens_art.h: (86,50)/(154,50), radius 46.
 * The bird anchor projects to (120+dx,56+dy). Its center must really be
 * visible; the old rectangle also accepted dark corners outside the glass. */
static inline int field_search_visible(const volatile GameState *g) {
    int dx=g->bird_x-g->camera_x,dy=g->bird_y-g->camera_y;
    if(dx<-80 || dx>80 || dy<-52 || dy>40) return 0;
    int near_x=dx<0?dx+34:dx-34,near_y=dy+6;
    return near_x*near_x+near_y*near_y<=46*46;
}
static inline unsigned field_search_direction(const volatile GameState *g) {
    if(field_search_visible(g)) return 0;
    int dx=g->bird_x-g->camera_x,dy=g->bird_y-g->camera_y;
    int near_x=dx<0?dx+34:dx-34,near_y=dy+6;
    int ax=near_x<0?-near_x:near_x,ay=near_y<0?-near_y:near_y;
    if(ay>=ax) return near_y<0?KEY_UP:KEY_DOWN;
    return near_x<0?KEY_LEFT:KEY_RIGHT;
}
static inline const char *field_search_hint(const volatile GameState *g) {
    unsigned direction=field_search_direction(g);
    if(direction==KEY_LEFT) return "PAN LEFT - SIGNS OF A BIRD";
    if(direction==KEY_RIGHT) return "PAN RIGHT - SIGNS OF A BIRD";
    if(direction==KEY_UP) return "PAN UP - CHECK THE CANOPY";
    if(direction==KEY_DOWN) return "PAN DOWN - CHECK BELOW";
    return "BIRD IN THE GLASS - A WATCH";
}
static inline int field_familiar(const volatile GameState *g) {
    unsigned slot=g->habitat*3+g->selection;
    return !!(g->region_seen[g->region]&(1u<<slot));
}
/* After a local record the player remembers the perch. Center the camera
 * near it, with a small deterministic offset, without relocating the bird.
 * Calling code still performs the normal visibility, focus and flight checks. */
static inline void field_search_camera(const volatile GameState *g,int *x,int *y) {
    *x=0;*y=0;
    if(!field_familiar(g)) return;
    unsigned id=region_species(g->region,g->habitat*3+g->selection);
    int offset=((id+g->day)&1u)?28:-28;
    *x=g->bird_x-offset;
    *y=g->bird_y+6;
}
/* Optional short lead-in for the first focus: still outside the green zone,
 * with a different anticipation length for each activity. */
static inline unsigned field_focus_lead(const volatile GameState *g) {
    static const uint8_t lead[]={6,8,10,7};
    return lead[field_activity(g)];
}
#endif
