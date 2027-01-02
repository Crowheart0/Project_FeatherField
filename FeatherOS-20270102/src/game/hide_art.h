/* Paired with hide_data.h in rules.c. The trail and the stamp use exactly
   the same coordinates, including after a save, restore or route jump. */
extern const uint8_t hide_tiles[REGION_COUNT][4];

static void hide_glint(int x,int y) {
    rect(x-1,y-4,3,9,INK);rect(x-4,y-1,9,3,INK);
    rect(x-2,y-2,5,5,INK);rect(x-1,y-1,3,3,GOLD);
    rect(x-3,y,7,1,GOLD);rect(x,y-3,1,7,WHITE);
}

/* Baked into map_terrain before birds and people. Restoring a tile under
   the flying birds therefore also restores the trail, down to its last dot. */
static void hide_marker(unsigned id) {
    if(id>=REGION_COUNT)return;
    const uint8_t *p=hide_tiles[id];
    int x=8+16*p[0],y=30+14*p[1];
    int dx=(int)p[2]-p[0],dy=(int)p[3]-p[1];
    int found=(game_state.hide_found&(1u<<id))!=0;
    /* Two steps, alternating sides. The trail stays narrow after discovery. */
    for(int i=0;i<2;i++) {
        int off=i?1:-1;
        int tx=x+dx*(5+i*4)+dy*off,ty=y+dy*(5+i*4)+dx*off;
        rect(tx-1,ty-1,3,3,INK);
        rect(tx,ty,1,2,found?GOLD:PAPER);
    }
    if(!found) {
        hide_glint(x,y-2);
        pixel(x+4,y-6,INK);pixel(x+5,y-6,WHITE);
    } else {
        /* A little watch hut with a cut-out observation slit. */
        rect(x-5,y-6,11,9,INK);rect(x-4,y-5,9,6,GOLD);
        rect(x-3,y-4,7,3,INK);rect(x-2,y-4,4,1,WHITE);
        for(int i=0;i<5;i++) {
            rect(x-i-2,y-10+i,5+2*i,1,INK);
            if(i)rect(x-i-1,y-10+i,3+2*i,1,i<3?WHITE:RGB(18,23,18));
        }
    }
}

/* Two inks and a tinted ground. Thirteen rows of thirteen pixels in ROM,
   expanded straight into VRAM. The tiny lino cuts need no extra EWRAM. */
static void hide_stamp(unsigned m,int x,int y,Color ink) {
    static const char plates[REGION_COUNT][13][14]={
        { /* SHELL BANK */
            ".............","....GGGGG....","..GGG.W.GGG..",".G.WG.W.GW.G.",
            "G.W.G.W.G.W.G","G.W.G.W.G.W.G",".G.WG.W.GW.G.","..G.W.W.W.G..",
            "...G.W.W.G...","....GGGGG....","....G...G....","....GGGGG....",
            "............."
        },
        { /* TEA WINDOW */
            ".......WW..G.","......WWW..G.",".....WW.W.G..","....WW.WW.G..",
            "....W.WW.G...",".WW..WW.G....",".WWW...G.WWWW","..W.W.G.WW.W.",
            "...WWG.W.WW..","....G..WW....","...G.........","..G..........",
            ".G..........."
        },
        { /* REED NEEDLE */
            ".............",".....WW......",".....WW...GG.","..GG.WW...GG.",
            "..GG.WW...GG.","..GG.W....G..","..G..W..W.G.W","W.G..W.W..GW.",
            ".WG..WW...G..","..G.WW.WW.G..","..G..W...WG..","GGGG....GGGGG",
            "....WWW......"
        },
        { /* ROUND EAVES */
            ".............","....GGGGG....","..GGWWWWWGG..",".GW.......WG.",
            "GWWWWWWWWWWWG",".GGGGGGGGGGG.",".W.W.W.W.W.W.",".WWWWWWWWWWW.",
            ".WWWW...WWWW.",".WWWW...WWWW.",".WWWW...WWWW.","GGGGGGGGGGGGG",
            "............."
        },
        { /* SKIFF PIER */
            "......W......","......WW.....","......WWW....","......WWWW...",
            "......W.WWW..","......W.WWWW.","......W......",".GGGGGGGGGGGG",
            "..GGGGGGGGGG.","...WWWWWWWW..","WW.....WWW...","...GGG....WWW",
            "............."
        },
        { /* ECHO ROCK */
            ".........WW..","........WW.G.",".......WW.GG.",".....WWW.GG..",
            "....WW..GG...","...WW..GGG...","..WW..GGGGG..",".WW..GGGGGG..",
            ".W...GGGGGGG.","WWW..........","...WWWW..WWW.",".WW...WWW....",
            ".......W....."
        },
        { /* JADE HOLLOW */
            "...WW........","...WW.....GG.","..GGGG...GG..","...WW..GG.WW.",
            "...WWGG..WWW.",".W.WW...GGGG.","..WWWW...WW..","...GG.GG.WW..",
            "...GG...GWW..","..WWWW..GGGG.","...WW....WW..","...WW....WW..",
            "...WW....WW.."
        },
        { /* MIRROR SHORE */
            ".............","......W......",".....WWW...W.","....WW.WW.WWW",
            "...WW...WWW.W","..W...G..W...",".W...GGG..W..","WW..GGGGG..WW",
            ".............","WW...WWW..WWW","..GGGG..GG...","...WW..WW....",
            "............."
        },
        { /* VEIL OF MIST */
            "...W.WW.W....","..WWWWWWWW...",".GGGGGGGGGGG.","...W.G.W..G..",
            "...W.G.W..G..","...W.G.W.WG..","..WW.G.W.WG..","..W..G.W..G..",
            ".WW..G.WW.WG.","WWW.WWWW.WWWW","..GGG...GGG..",".....WWW.....",
            "............."
        },
        { /* SNOW SCRIPT */
            ".........W...",".......W.W.W.","........WWW..",".........W...",
            "...W.....W...",".W.W.W.......","..WWW........","...W.....G...",
            "...W...G.G.G.","........GGG..",".........G...",".........G...",
            "............."
        },
        { /* MOON RIM */
            "....GGGG.....","...GG........","..GG......W..","..GG....W.WWW",
            "...GG....W.W.","....GGGGG....",".............","WW.........WW",
            ".WWW.....WWW.","...WWWWWWW...","GG.........GG","..GGGGGGGGG..",
            "............."
        },
        { /* EMBER CREEK */
            "......GG.....","....GGGGGG...","...GGGGGGGG..","..GG..GGGGGG.",
            "...GG.....GG.","W..........WW",".WWW....WWW..","...WW..WW....",
            "....WWWW.....",".....WW......","W....W...WWWW",".WWW..WWW....",
            "............."
        },
    };
    static const uint8_t half[22]={
        21,21,21,21,21,20,20,20,19,19,18,18,17,16,15,14,13,12,10,9,7,4
    };
    for(int j=-21;j<=21;j++) {
        int r=half[j<0?-j:j];
        rect(x-r+2,y+j+2,2*r+1,1,INK);
        rect(x-r,y+j,2*r+1,1,INK);
        rect(x-r+1,y+j,2*r-1,1,j<0?PAPER:GOLD);
        if(j>=-18 && j<=18) {
            int a=half[(j<0?-j:j)+3];
            rect(x-a,y+j,2*a+1,1,ink);
        }
    }
    for(int j=0;j<13;j++)for(int i=0;i<13;i++) {
        char col=plates[m][j][i];
        if(col!='.')rect(x+2*i-12,y+2*j-12,2,2,col=='W'?WHITE:GOLD);
    }
}

static void hide_screen(void) {
    static const char *const journal[REGION_COUNT][3]={
        {"SHELL BANK",
         "WHEN THE TIDE PULLED BACK","TINY TRACKS RAN BETWEEN THE SHELLS."},
        {"TEA WINDOW",
         "ONE LEAF SHOOK AGAINST THE WIND.","A BEAK PEEKED THROUGH."},
        {"REED NEEDLE",
         "THE BREEZE BENT EVERY STEM BUT ONE.","THEN THAT ONE HOPPED."},
        {"ROUND EAVES",
         "A SWALLOW DREW A CIRCLE IN THE SKY","AND VANISHED UNDER THE TILES."},
        {"SKIFF PIER",
         "BY THE LAST MOORING POST I COUNTED","TWO HERONS. ONE WAS A REFLECTION."},
        {"ECHO ROCK",
         "THE GORGE SENT A WHISTLE BACK.","THIS TIME IT ENDED A NOTE HIGHER."},
        {"JADE HOLLOW",
         "A RAINDROP FELL FROM EACH LEAF","AS A BIRD CLIMBED THE BAMBOO."},
        {"MIRROR SHORE",
         "A SINGLE WINGTIP BRUSHED THE LAKE.","THE SNOW PEAK BROKE INTO RINGS."},
        {"VEIL OF MIST",
         "A DARK WING CUT ACROSS THE FALLS.","THE SPRAY CAUGHT IT IN SILVER."},
        {"SNOW SCRIPT",
         "TWIN TRACKS ENDED UNDER A BIRCH.","WING MARKS TOLD ME WHY."},
        {"MOON RIM",
         "THE MOON ROSE OVER THE CRATER.","A FLOCK CROSSED IT ONE BY ONE."},
        {"EMBER CREEK",
         "THE RED FLATS GREW DARK. THE LAST","BIRDS STILL CAUGHT THE LIGHT."},
    };
    /* A high crop on the peaks and a low crop on the coastal flats. */
    static const uint8_t crops[REGION_COUNT]={39,25,28,31,25,26,32,22,32,32,24,24};
    static const Color enamel[4]={
        RGB(4,12,14),RGB(4,12,9),RGB(11,8,14),RGB(6,9,15)
    };
    unsigned m=game_state.phase==HIDE_FILE?game_state.book_region:game_state.map_book;
    if(m>=REGION_COUNT)return;
    Color ink=enamel[m/3];
    unsigned mask=game_state.hide_found&LAND_MASK;
    const char *const *note=journal[m];
    land_paint(m);
    /* Both the forward, halfword DMA and preview copy are safe for this
       upward, overlapping crop. Do not touch the overworld terrain cache. */
    copy((Color *)(VRAM+16*240),(const Color *)(VRAM+crops[m]*240),240*60);
    rect(0,0,240,16,INK);
    hide_glint(10,7);
    text(20,4,game_state.hide_new?"STAMP EARNED":"LOOKOUT NOTES",GOLD,1);
    text(159,4,"LOOKOUTS",PAPER,1);
    unsigned count=rules_count(mask);
    number(count>=10?209:215,4,count,WHITE,1);text(221,4,"/12",PAPER,1);

    /* Geographic label on the print. No captions are painted over scenery. */
    const char *province=trail_guides[m].province;
    int width=(int)text_width(province,1);
    rect(232-width-24,21,width+26,13,ink);
    number(212-width,24,m+1,LIGHT_GOLD,1);
    text(230-width,24,province,WHITE,1);
    rect(0,75,240,1,ink);
    rect(0,76,240,49,PAPER);
    rect(0,76,240,2,WHITE);
    hide_stamp(m,32,74,ink);
    text(63,82,note[0],ink,2);
    rect(63,98,164,1,RGB(22,21,17));
    text(12,103,note[1],INK,1);text(12,114,note[2],INK,1);
    rect(0,125,240,18,ink);
    rect(10,128,62,12,GOLD);
    text(14,131,game_state.trip_region!=m?"NEXT TRIP":game_state.hide_pass?"READY":"USED",INK,1);
    text(81,131,m/3==1?"NO FIRST ALERT":"FIRST HABITAT MOVE FREE",WHITE,1);
    rect(0,143,240,17,INK);
    for(unsigned i=0;i<REGION_COUNT;i++) {
        int u=12+(int)i*10+(int)(i/3)*4;
        Color fill=(mask&(1u<<i))?district_lights[i/3]:MUTED;
        rect(u,148,7,6,fill);
        if(!(mask&(1u<<i)))rect(u+1,149,5,4,INK);
        if(m==i)rect(u,156,7,1,GOLD);
    }
    text(169,148,"A / B BACK",PAPER,1);
}
