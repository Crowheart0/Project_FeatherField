/* Closing celebration: the twelve provinces are walked, so the sky over the
   red beach opens into fireworks and the walker is handed to the wharf boat. */
static const uint8_t finale_bursts[][2] = {
    {54, 34}, {128, 22}, {188, 40}, {92, 58}, {166, 62},
};
static void finale_burst(int cx, int cy, int age, Color color) {
    if (age < 0 || age > 34) return;
    static const int8_t dx[] = {10, 7, 0, -7, -10, -7, 0, 7};
    static const int8_t dy[] = {0, 7, 10, 7, 0, -7, -10, -7};
    int r=age/2;
    if (age < 6) { rect(cx-1,cy-1,2,2,WHITE); return; }
    for (int i=0;i<8;i++) {
        int x=cx+dx[i]*r/6, y=cy+dy[i]*r/6;
        if (x<0||x>237||y<0||y>96) continue;
        rect(x,y,2,1,color);
        if (r>3) { int tx=cx+dx[i]*(r-3)/6, ty=cy+dy[i]*(r-3)/6;
            rect(tx,ty,1,1,RGB(22,18,10)); }
    }
}
static void finale_sky(unsigned elapsed) {
    rect(0,0,240,104,RGB(5,7,10));
    /* three stars and the red beach horizon, so the sky reads as a place */
    rect(14,12,1,1,PAPER); rect(226,18,1,1,PAPER); rect(70,8,1,1,MUTED);
    rect(0,84,240,20,RGB(9,7,9));
    for (int x=0;x<240;x+=3) rect(x,84+(x%5),1,20,RGB(11,8,9));
    for (unsigned i=0;i<5;i++) {
        /* The loop period is a literal so the modulo folds to shifts: the game
           links without libgcc and a variable divisor would need __aeabi_uidivmod. */
        unsigned local=(elapsed+i*37)%118u;
        if (local<40) finale_burst(finale_bursts[i][0],finale_bursts[i][1],(int)local,
                                   (i&1)?GOLD:PAPER);
    }
}
static void finale_ship(int x,int y,int scale) {
    for (int step=0;step<scale;step++) route_ship(x+step*11,y+step*6,RGB(20,15,7));
    rect(x-3,y+6*scale+2,10*scale+8,1,RGB(16,13,8));
}
static void finale_show(void) {
    unsigned elapsed=FINALE_TICKS-(game_state.finale_ticks<FINALE_TICKS?game_state.finale_ticks:FINALE_TICKS);
    finale_sky(elapsed);
    if(elapsed<90 || !game_state.first_photo)finale_ship(104,72,3);
    else {
        unsigned id=(elapsed<168?game_state.first_photo:game_state.favorite?game_state.favorite:game_state.best_photo)-1;
        rect(25,13,190,84,INK);
        text_center(19,elapsed<168?"MY FIRST PRINT":game_state.favorite?"MY FAVOURITE":"MY BEST PRINT",GOLD,1);
        if(id>=SPECIES_COUNT)id=game_state.first_photo-1;
        unsigned mode=elapsed<168?PRINT_FIRST:game_state.favorite?PRINT_PIN:PRINT_BEST;
        PhotoPrint p=album_view(&game_state,id,mode);
        if(id<SPECIES_COUNT){
            if(!p.meta && mode==PRINT_FIRST){
                text_center(45,"ARCHIVE / FIRST SIGHTING",PAPER,1);
                if(game_state.origin[id])text_center(61,print_place((game_state.origin[id]-1)<<6),GOLD,1);
            }else draw_print(id,p,mode,80,31,1);
            text_center(84,birds[id].name,PAPER,1);
        }
    }
}
static void finale_screen(void) {
    rect(0,0,240,160,INK);
    finale_show();
    text_center(112,(game_state.cleared_mask&LAND_MASK)==LAND_MASK?"THE EXPEDITION IS COMPLETE":"LIAONING SURVEY COMPLETE",GOLD,1);
    text(15,125,"PRINTS",PAPER,1);number(58,125,game_state.record_count,GOLD,1);
    text(113,125,"SEA GAPS",PAPER,1);number(174,125,9-rules_count(game_state.region_seen[SEA_MAP]&511u),GOLD,1);
    unsigned lead=0;
    for(unsigned m=1;m<REGION_COUNT;m++)if(game_state.visits[m]>game_state.visits[lead])lead=m;
    if(game_state.visits[lead]){
        text(15,136,"MOST VISITED",SOFT_WHITE,1);text(113,136,trail_guides[lead].province,PAPER,1);
    } else text_center(136,"FIND THE BOAT AT THE TRAIL EXIT",SOFT_WHITE,1);
    rect(0,148,240,12,INK);
    text_center(151,"ENTER WHARF    A / B RED BEACH",PAPER,1);
}
static __attribute__((unused)) void finale_frame(void) {
    finale_show();
    game_state.redraws++;
}

static void wharf_confirm_screen(void) {
    overworld();
    rect(9,49,222,66,INK);rect(11,51,218,62,PAPER);
    text(23,60,"TRAVEL TO NANHUI WHARF?",INK,1);
    text(23,76,"YOUR RECORDS STAY WITH YOU.",NOTE,1);
    text(23,94,"A YES    B STAY HERE",PINE,1);
}
