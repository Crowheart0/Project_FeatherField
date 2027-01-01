/* Composite the flying sprite and movable camera before submitting a frame to VRAM. */
/* The overworld and flight never draw together. Invalidate the other key
   whenever this scratch arena changes owners. */
static union {
    uint32_t flight[2][6][FOCUS_ART_W*FOCUS_ART_H];
    Color terrain[240*101];
} scene_cache;
#define flight_layers scene_cache.flight
#define map_terrain scene_cache.terrain
static unsigned map_cached_key;
static unsigned flight_cached_bird;
static int lens_flight_x(int x) {return x;}
static int lens_flight_y(int y) {return y-18;}
static void flight_prepare(unsigned id) {
    if(flight_cached_bird==id+1) return;
    map_cached_key=0;
    for(int pose=0;pose<2;pose++) {
        Color art[38*27];
        bird_flight_pixels(art,id,pose);
        uint32_t *base=flight_layers[pose][0];
        for(int i=0;i<FOCUS_ART_W*FOCUS_ART_H;i++) base[i]=0;
        for(int y=0;y<27;y++) for(int x=0;x<38;x++) {
            Color c=art[y*38+x];
            if(c!=0x8000u) base[(y+6)*FOCUS_ART_W+x+6]=
                (c&31u)|(((c>>5)&31u)<<8)|(((c>>10)&31u)<<16)|(32u<<24);
        }
        focus_blur_levels(flight_layers[pose]);
    }
    flight_cached_bird=id+1;
}
static void flight_frame(void) {
    unsigned id=selected_species(),level=rules_focus_blur(&game_state);
    unsigned pose=(game_state.flight_ticks/16)&1u;
    int bx=lens_flight_x(game_state.bird_x),by=18+lens_flight_y(game_state.bird_y);
    int cx=lens_flight_x(game_state.camera_x),cy=18+lens_flight_y(game_state.camera_y);
    int flip=game_state.flight_dx<0;
    WatchBox frame={cx-FRAME_HALF_W,cy-FRAME_HALF_H,cx+FRAME_HALF_W+1,cy+FRAME_HALF_H+1};
    flight_prepare(id);
    watch_begin(watch_union(frame,watch_sprite_box(bx,by,flip)));
    watch_sprite(flight_layers[pose][level],bx,by,flip);
    watch_reticle(cx,cy,FRAME_HALF_W,FRAME_HALF_H,level?GOLD:GREEN,1);
    watch_submit();
}