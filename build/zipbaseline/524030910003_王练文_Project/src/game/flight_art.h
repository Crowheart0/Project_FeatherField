/* Composite the flying sprite and movable camera before submitting a frame to VRAM. */
static uint32_t flight_layers[2][6][FOCUS_ART_W*FOCUS_ART_H];
static unsigned flight_cached_bird;

static void flight_prepare(unsigned id) {
    if(flight_cached_bird==id+1) return;
    const BirdStyle *style=&bird_styles[id];
    for(int pose=0;pose<2;pose++) {
        Color art[38*27];
        bird_pixels(art,(int)id,0);
        for(int y=23;y<27;y++) for(int x=0;x<38;x++) art[y*38+x]=0x8000u;
        /* Sweep a tapered wing from the shoulder toward the outer primary feathers. */
        for(int feather=0;feather<15;feather++) {
            int x=12-feather, y=pose?12+feather/2:12-feather;
            int depth=1+(14-feather)/3;
            bird_block(art,x,y,2,depth+1,style->edge);
            bird_block(art,x,y+1,2,depth,style->wing);
            if(feather<10) bird_block(art,x,y+1,1,1,style->wing_light);
        }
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
    unsigned id=region_species(game_state.region,game_state.habitat*3+game_state.selection);
    flight_prepare(id);
    unsigned level=rules_focus_blur(&game_state),pose=(game_state.flight_ticks/16)&1u;
    const uint32_t *sprite=flight_layers[pose][level];
    copy(&camera_output.flying[0][0],backgrounds[game_state.habitat],240*80);
    int bx=game_state.bird_x,by=game_state.bird_y-18;
    for(int y=0;y<FOCUS_ART_H;y++) for(int x=0;x<FOCUS_ART_W;x++) {
        uint32_t fg=sprite[y*FOCUS_ART_W+x];
        if(!(fg>>24)) continue;
        int px=bx+(game_state.flight_dx>0?x-28:28-x),py=by+y-19;
        if((unsigned)px<240 && (unsigned)py<80)
            camera_output.flying[py][px]=focus_blend(fg,camera_output.flying[py][px]);
    }
    int cx=game_state.camera_x,cy=game_state.camera_y-18;
    Color color=level?GOLD:GREEN;
    for(int dx=-1;dx<=1;dx+=2) for(int dy=-1;dy<=1;dy+=2) {
        int x=cx+dx*FRAME_HALF_W,y=cy+dy*FRAME_HALF_H;
        for(int i=0;i<6;i++) {
            camera_output.flying[y+dy][x-dx*i]=INK;camera_output.flying[y-dy*i][x+dx]=INK;
            camera_output.flying[y][x-dx*i]=color;camera_output.flying[y-dy*i][x]=color;
        }
    }
    camera_output.flying[cy][cx-1]=WHITE;camera_output.flying[cy][cx+1]=WHITE;
    camera_output.flying[cy-1][cx]=WHITE;camera_output.flying[cy+1][cx]=WHITE;
    copy((Color *)(VRAM+18*240),&camera_output.flying[0][0],240*80);
}
