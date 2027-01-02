/* Original scenery and pixel sprites for the twelve field-guide maps. The road
 * uses the same traversability test as input, including both bridge spans. */
#ifndef FEATHER_OVERWORLD_ART_H
#define FEATHER_OVERWORLD_ART_H
typedef struct {
    const char *province, *guide, *role, *line1, *line2;
    Color coat, trim, hair;
} TrailGuide;
static const TrailGuide trail_guides[]={
    {"NANHUI","JIU","TIDE COUNTER","TRADE YOUR TIDE PASS FOR","ONE FREE HABITAT CROSSING.",RGB(25,9,9),RGB(31,25,17),RGB(7,7,9)},
    {"ZHEJIANG","QIU","TEA GROWER","SEE THE POST ABOVE THE TEA?","IT ISSUES A FREE CROSSING.",RGB(12,20,11),RGB(30,23,13),RGB(9,8,7)},
    {"JIANGSU","BO","MARSH KEEPER","FIND THE BOSS BIRD.","A CLEAN GOLD SHUTTER WINS.",RGB(7,14,21),RGB(28,26,18),RGB(18,18,17)},
    {"FUJIAN","LAN","COAST RANGER","OUR CANOPY HIDES LINK SITES.","TRAVEL COSTS NO ENERGY.",RGB(21,13,8),RGB(27,22,13),RGB(7,8,6)},
    {"JIANGXI","YU","LAKE WARDEN","WAIT FOR THE CENTER IN GOLD.","A CLEAN SHOT RESTORES ENERGY.",RGB(7,18,18),RGB(24,24,12),RGB(10,8,7)},
    {"HUNAN","NAN","GORGE GUIDE","THE CLIFFS HIDE OUR BOSS.","NO MISSES. FINISH IN GOLD.",RGB(18,11,18),RGB(29,16,10),RGB(8,7,10)},
    {"SICHUAN","HE","BAMBOO SCOUT","HERE THE RIDGE MUFFLES SOUND.","BIRDS COST LESS ALERT ENERGY.",RGB(8,17,11),RGB(27,24,13),RGB(10,7,6)},
    {"YUNNAN","SU","LAKE COUNTER","TWO BIRDS AT THEIR BEST TIME","RESTORE TWO ENERGY.",RGB(19,10,15),RGB(26,19,24),RGB(8,8,13)},
    {"GUIZHOU","JIN","FALLS WARDEN","A RARE BIRD HAUNTS THE FALLS.","NO MISSES. FINISH IN GOLD.",RGB(7,17,17),RGB(28,21,11),RGB(7,10,9)},
    {"HEILONGJIANG","AN","BIRCH RANGER","THE SNOW MAKES TRACKS CLEAR.","YOU HAVE LONGER TO FOLLOW.",RGB(17,11,9),RGB(31,25,20),RGB(8,9,11)},
    {"JILIN","WEN","CRATER GUIDE","TAKE A CLEAN FLIGHT SHOT.","IT GUARDS YOUR NEXT PENALTY.",RGB(11,15,23),RGB(24,26,28),RGB(9,9,11)},
    {"LIAONING","LAI","FLYWAY WARDEN","THE BOSS MUST BE IN FLIGHT.","NO MISSES. FINISH IN GOLD.",RGB(22,10,12),RGB(30,23,12),RGB(15,14,13)},
    {"OPEN SEA","OLD FEN","BOATMAN","WHICH WATER TONIGHT BIRDER","LEFT-RIGHT PICKS THE RUN.",RGB(9,14,19),RGB(27,24,14),RGB(11,9,8)}
};
static const char *const province_landmarks[]={
    "DONGTAN FLATS","TEA TERRACES","REED FLATS","TULOU COVE","POYANG PIERS","DANXIA RAPIDS",
    "BAMBOO GULLY","PLATEAU LAKE","KARST FALLS","BIRCH MARSH","CRATER RIM","RED BEACH",
    "PELAGIC RUN"};
static const char *const district_names[]={"TIDELANDS","EVERGREEN","HIGHLANDS","SNOWLANDS","OPEN WATER"};
static const Color district_inks[]={RGB(7,15,16),RGB(8,14,11),RGB(13,12,17),RGB(10,13,18),RGB(6,11,18)};
/* Deeper district swatches for narrow type only. Portraits, scenery and
   region highlights keep the original, brighter district colours. */
static const Color district_panels[]={RGB(4,11,12),RGB(5,11,7),RGB(10,8,14),RGB(6,9,14),RGB(5,9,14)};
static const Color district_lights[]={RGB(28,24,13),RGB(22,27,15),RGB(27,21,24),RGB(23,27,30),RGB(20,27,31)};
/* Raster artwork is made from a few reusable pixel shapes. Transparent
 * cells cost no VRAM writes. The character and botanical tiles are original. */
static void map_sprite(int x,int y,const char *const *rows,int height,
                       const Color *palette,int scale,int flip) {
    for(int v=0;v<height;v++) {
        const char *row=rows[v];
        int width=0;
        while(row[width]) width++;
        for(int u=0;u<width;u++) {
            int i=row[u]-'0';
            if(i<=0) continue;
            int px=x+(flip?width-1-u:u)*scale;
            if(scale==1) pixel(px,y+v,palette[i]);
            else rect(px,y+v*scale,scale,scale,palette[i]);
        }
    }
}
static void map_tree(int x,int y,int kind) {
    static const char *const willow[]={
        "000000111000000","000011223110000","000123332321000",
        "001332443232100","012324343323210","013243332432310",
        "132343133234321","132431313132321","123431513123231",
        "120131515103131","010101551001010","000000551000000",
        "000000551000000","000005555100000"};
    static const char *const fir[]={
        "000000010000000","000000121000000","000000231000000",
        "000001232100000","000012332210000","000002232100000",
        "000012333210000","000123433221000","000012332210000",
        "000122333221000","001233433322100","012343332322210",
        "000011121110000","000000551000000","000000551000000"};
    static const Color willow_ink[]={0,RGB(9,15,12),RGB(15,21,12),RGB(20,24,13),RGB(24,27,16),RGB(14,13,10)};
    static const Color fir_ink[]={0,RGB(5,11,12),RGB(8,16,14),RGB(12,20,15),RGB(18,24,16),RGB(12,11,10)};
    rect(x-5,y,12,2,kind?RGB(11,17,14):RGB(16,20,12));
    map_sprite(x-7,y-(kind?14:13),kind?fir:willow,kind?15:14,kind?fir_ink:willow_ink,1,0);
}
static void map_roof(int x,int y,int w,int timber) {
    Color dark=timber?RGB(11,9,10):RGB(7,12,13);
    Color tile=timber?RGB(17,12,11):RGB(11,17,18);
    Color sun=timber?RGB(24,16,12):RGB(17,22,22);
    rect(x+5,y,w-10,2,dark); rect(x+3,y+2,w-6,2,tile);
    rect(x+1,y+4,w-2,2,tile);rect(x,y+6,w,2,dark);
    for(int i=4;i<w-3;i+=4) line(x+i+1,y+2,x+i-1,y+5,sun);
    line(x,y+6,x-2,y+4,dark); line(x+w-1,y+6,x+w+1,y+4,dark);
    rect(x+4,y-1,w-8,1,sun);
}
static void map_house(int x,int y,int w,int timber) {
    /* y is the doorstep. Dark eaves cast a two-pixel shadow on plaster. */
    Color wall=timber?RGB(23,17,13):RGB(29,28,23);
    Color shadow=timber?RGB(15,13,11):RGB(20,23,20);
    Color beam=timber?RGB(11,10,10):RGB(10,13,13);
    rect(x+1,y-10,w-2,11,shadow);rect(x+2,y-8,w-6,8,wall);
    rect(x+4,y-7,4,4,beam);pixel(x+6,y-6,RGB(27,23,15));
    rect(x+w-10,y-7,4,7,beam);line(x+9,y-1,x+w-11,y-1,shadow);
    rect(x,y,w+1,2,beam);map_roof(x-1,y-16,w+2,timber);
    if(timber) {rect(x+1,y-9,2,9,beam);rect(x+w-4,y-9,2,9,beam);}
}
static void map_pagoda(int x,int y) {
    Color brick=RGB(23,15,10), light=RGB(30,25,17);
    rect(x-9,y-8,19,10,brick); rect(x-7,y-6,15,6,light);
    for(int i=-6;i<=6;i+=6) rect(x+i,y-7,2,8,brick);
    map_roof(x-14,y-16,29,0);
    rect(x-5,y-22,11,7,light); rect(x-1,y-21,3,5,brick);
    map_roof(x-9,y-29,19,0);
    line(x,y-33,x,y-29,RGB(9,12,12));pixel(x,y-34,GOLD);
    rect(x-11,y+1,23,2,RGB(18,19,16));
}
static void map_boat(int x,int y) {
    static const char *const rows[]={
        "00000000300000000000","00000003330000000000","00000032223000000000",
        "00000032223000040000","10000032223000400100","01111111111111111000",
        "00122222222222210000","00001111111111000000"};
    static const Color pal[]={0,RGB(9,13,12),RGB(21,15,9),RGB(27,22,13),RGB(14,13,10)};
    map_sprite(x,y,rows,8,pal,1,0);
    rect(x+4,y+9,13,1,RGB(13,23,23));
}
static void map_bamboo(int x,int y) {
    const Color reed=RGB(8,16,12), leaf=RGB(15,23,13), light=RGB(22,25,15);
    for(int i=0;i<4;i++){
        int bx=x+i*3, top=y-13-(i%3)*3;
        line(bx,y,bx+1,top,reed);
        for(int level=top+3;level<y-2;level+=5){
            pixel(bx+1,level,light);
            line(bx,level,bx-3,level-3,leaf);
            line(bx+1,level-2,bx+4,level-5,reed);
        }
    }
}
static void map_watchtower(int x,int y) {
    Color wood=RGB(12,10,9),sun=RGB(23,16,10);
    for(int i=0;i<=10;i+=10) {rect(x+i,y-18,3,20,wood);rect(x+i,y-17,1,17,sun);}
    line(x+2,y-14,x+10,y-4,wood);line(x+10,y-14,x+2,y-4,wood);
    rect(x-2,y-18,17,3,wood);rect(x-1,y-24,2,8,wood);rect(x+11,y-24,2,8,wood);
    rect(x-2,y-22,17,2,sun);map_roof(x-5,y-31,23,1);
}
#include "province_landscapes.h"

static void map_path(unsigned map) {
    static const Color beds[]={RGB(26,24,19),RGB(27,25,17),RGB(25,21,15),RGB(27,23,17),
        RGB(22,17,11),RGB(27,19,15),RGB(23,21,15),RGB(26,23,19),RGB(24,23,18),
        RGB(23,23,21),RGB(21,21,22),RGB(24,18,15),RGB(24,20,14)};
    Color edge=district_inks[map/3],bed=beds[map];
    for(int pass=0;pass<2;pass++){
        int r=pass?2:3;Color color=pass?bed:edge;
        for(unsigned row=1;row<=5;row++) for(unsigned col=1;col<=13;col++){
            if(!world_trail(map,col,row)) continue;
            int x=8+(int)col*16,y=30+(int)row*14;
            if(world_trail(map,col+1,row)) rect(x-r,y-r,17+r*2,1+r*2,color);
            if(world_trail(map,col,row+1)) rect(x-r,y-r,1+r*2,15+r*2,color);
            if(pass && (map==0 || map==4 || map==11 || map==12)) {
                /* Deck joints turn the harbor, stilt village, flyway and
                 * ship-deck walks into boardwalks. The white cap is the rail end. */
                if(world_trail(map,col+1,row)) {rect(x+6,y-2,1,5,edge);pixel(x+15,y-3,PAPER);}
                if(world_trail(map,col,row+1)) {rect(x-2,y+6,5,1,edge);pixel(x-3,y+12,PAPER);}
            } else if(pass) pixel(x+1,y+1,RGB(18,17,14));
        }
    }
}
static void map_character(int x,int y,int id,unsigned facing,int stride) {
    static const char *const front[]={
        "000011111000","000122222100","001233333210","001222222210",
        "012222333221","000144444100","000141414100","000144444100",
        "000014641000","000155551100","001566665510","001452255410",
        "000155555100","000017771000","000017071000","000011011000"};
    static const char *const profile[]={
        "000011111000","000122222100","001233333210","001222222210",
        "001222223221","001224444100","001224414100","000124444410",
        "000014641000","000165551000","001166555100","001165545100",
        "001165555100","000017771000","000017071000","000011011000"};
    static const char *const back[]={
        "000011111000","000122222100","001233333210","001222222210",
        "012222222221","000122222100","000122222100","000012221000",
        "000016661000","000155551000","001566665510","001456665410",
        "000156665100","000017771000","000017071000","000011011000"};
    int player=id<0;
    Color palette[8]={0,RGB(4,8,9),RGB(17,11,7),RGB(25,18,11),RGB(30,23,17),
                      RGB(8,17,20),RGB(29,18,7),RGB(9,13,15)};
    if(!player) {
        palette[2]=trail_guides[id].hair;palette[3]=trail_guides[id].trim;
        palette[5]=trail_guides[id].coat;palette[6]=trail_guides[id].trim;
    } else {
        static const Color caps[]={RGB(24,10,6),RGB(26,21,12),RGB(8,15,22)};
        static const Color bands[]={RGB(31,17,8),RGB(13,14,8),RGB(15,21,27)};
        static const Color shirts[]={RGB(8,17,20),RGB(21,9,13),RGB(13,19,9),RGB(25,16,7),RGB(19,22,12)};
        static const Color trousers[]={RGB(9,13,15),RGB(16,14,10),RGB(10,15,8),RGB(15,9,14)};
        palette[2]=caps[game_state.hat];palette[3]=bands[game_state.hat];
        palette[5]=shirts[game_state.shirt];palette[7]=trousers[game_state.pants];
    }
    rect(x-5,y,11,2,RGB(13,15,12));
    map_sprite(x-6,y-15,facing==3?back:(facing?profile:front),16,palette,1,facing==1);
    if(player && stride) {
        rect(x-3,y,3,2,palette[1]);rect(x+1,y-1,2,1,palette[7]);
    }
    if(player) {
        Color hair=game_state.hair==2?RGB(19,11,6):RGB(7,7,8);
        int side=facing==1?1:-1;
        if(facing==3) rect(x-3,y-10,6,3,hair);
        rect(x+side*3,y-10,2,game_state.hair?4:2,hair);
        if(game_state.hair==1) rect(x-side*3,y-9,2,3,hair);
        if(game_state.hair==2) {
            rect(x+side*4,y-7,2,4,hair);pixel(x+side*4,y-3,GOLD);
        }
        if(game_state.hat==0) {
            rect(facing==1?x-7:x+1,y-12,6,2,palette[2]);
        } else if(game_state.hat==1) {
            rect(x-3,y-16,7,3,palette[2]);rect(x-7,y-12,14,2,palette[3]);
        } else {
            rect(x-2,y-17,4,2,palette[3]);rect(x-4,y-12,9,2,palette[3]);
        }
        if(game_state.gender==1) {
            rect(x-4,y-3,8,1,palette[5]);
            pixel(x+2,y-8,RGB(29,17,14));
        } else rect(x-4,y-6,2,2,palette[5]);
        if(game_state.pin) {
            /* A keepsake from a guide, worn on the chest. */
            static const Color pins[]={0,RGB(31,22,8),RGB(15,23,12),RGB(30,22,10),RGB(26,28,30)};
            Color c=pins[game_state.pin<=4?game_state.pin:0];
            rect(x-1,y-9,2,2,c);pixel(x-2,y-8,c);pixel(x+2,y-8,c);pixel(x,y-10,c);
        }
        if(facing==0) {rect(x-2,y-5,4,3,palette[1]);pixel(x,y-4,WHITE);}
    } else if(id==1 || id==2 || id==6 || id==9) {
        rect(x-5,y-13,10,2,palette[3]);rect(x-7,y-11,14,1,palette[2]);
    } else if(id==3 || id==8) {
        rect(x+5,y-7,1,9,RGB(13,10,7));pixel(x+5,y-7,palette[3]);
    } else if(id==4 || id==10) {
        rect(x-3,y-9,2,2,palette[1]);rect(x,y-9,2,2,palette[1]);
    } else if(id==5 || id==7 || id==11) {
        rect(x+4,y-10,2,5,palette[2]);pixel(x+5,y-6,palette[3]);
    }
}
/* OLD FEN on the deck: the same oilskin sou'wester, salt moustache and pipe
   his portrait wears, so the pier and the talk panel never disagree. */
static void map_boatman(int x,int y) {
    static const char *const body[]={
        "000033333000","000333333300","003333333330","001111111100",
        "012222222210","012211221210","012222222210","001444444100",
        "000144444100","001566666510","001566665510","001566665410",
        "000155555100","000017771000","000017071000","000011011000"};
    Color pal[8]={0,RGB(4,8,9),RGB(24,19,14),RGB(9,14,19),RGB(24,25,24),
                  RGB(10,15,20),RGB(15,21,26),RGB(9,13,15)};
    map_sprite(x-6,y-15,body,16,pal,1,0);
}
static void map_mark(int x,int y,int available,int cleared) {
    /* A lit speech pennant, a small lock, or the birder's finished seal. */
    Color bg=available?RGB(8,13,13):RGB(5,8,10);
    Color fg=available?(cleared?RGB(22,28,17):RGB(31,25,11)):RGB(27,28,24);
    rect(x-3,y-5,8,9,bg);rect(x-4,y-4,10,7,bg);
    pixel(x-2,y+4,bg);pixel(x-3,y+5,bg);
    if(!available){
        rect(x-1,y-3,4,4,fg);rect(x,y-2,2,2,bg);rect(x-2,y,6,3,fg);
    } else if(cleared) {
        line(x-2,y,x,y+2,fg);line(x,y+2,x+3,y-2,fg);
    } else {rect(x,y-3,2,4,fg);rect(x,y+2,2,1,fg);}
}
/* OLD FEN, the wharf boat: his own face instead of the twelve trail guides'
   shared head. Oilskin sou'wester, salt moustache and a pipe on calm days.
   Three expressions follow the sea dialogue: quiet, warm, keen. */
static unsigned boatman_expression(void) {
    if (game_state.phase==NPC_DIALOG && game_state.map_book==SEA_MAP)
        return game_state.sea_route?2u:1u;
    return 0u;
}
static void boatman_portrait(int x,int y,unsigned expr) {
    static const char *const quiet[]={
        "0000006666000000",
        "0000666666660000",
        "0006655555566000",
        "0066666666666600",
        "0166666666666610",
        "0111111111111110",
        "0003443333443000",
        "0032222222222300",
        "0232222222222320",
        "0232112332112320",
        "0042222332222400",
        "0040444444440400",
        "0040001111000400",
        "0000222222220000",
        "0000444444440000",
        "0000000000000000",};
    static const char *const warm[]={
        "0000006666000000",
        "0000666666660000",
        "0006655555566000",
        "0066666666666600",
        "0166066666606610",
        "0115111111115110",
        "0003553333553000",
        "0032222222222300",
        "0232222222222320",
        "0232112332112320",
        "0032222332222300",
        "0040414444140400",
        "0040001111000400",
        "0000222222220000",
        "0000444444440000",
        "0000000000000000",};
    static const char *const keen[]={
        "0000006666000000",
        "0000666666660000",
        "0006655555566000",
        "0066666666666600",
        "0166666666666610",
        "0111111111111110",
        "0003335335333000",
        "0032552222552300",
        "0232222222222320",
        "0232112332112320",
        "0042222332222400",
        "0040444444440400",
        "0040001111000400",
        "0000222222220000",
        "0000444444440000",
        "0000000000000000",};
    Color color[]={0,RGB(5,8,9),RGB(24,19,14),RGB(18,13,10),RGB(24,25,24),RGB(15,17,16),RGB(9,14,19)};
    rect(x,y,36,33,RGB(9,14,19));
    rect(x+2,y+1,31,31,RGB(23,24,19));
    map_sprite(x+3,y+1,expr==1?warm:(expr==2?keen:quiet),16,color,2,0);
}

static void map_portrait(int x,int y,unsigned id) {
    static const char *const face[]={
        "0000011111100000","0001122222211000","0012222333222100","0012222222222100",
        "0122222444422210","0122244444422210","0122444444442210","0124454444542210",
        "0014414444144100","0014444444444100","0001444454441000","0000144554410000",
        "0000114444110000","0011661441661100","0155666116665510","1555566666655551"};
    if(id==SEA_MAP) { boatman_portrait(x,y,boatman_expression()); return; }
    const TrailGuide *guide=&trail_guides[id];
    Color color[]={0,RGB(5,8,9),guide->hair,guide->trim,RGB(29,22,16),RGB(21,14,11),guide->trim};
    rect(x,y,36,33,guide->coat);
    rect(x+2,y+1,31,31,RGB(23,24,19));
    map_sprite(x+3,y+1,face,16,color,2,0);
    Color cap=guide->coat, trim=guide->trim;
    /* Distinct headwear and signature accessories at portrait scale. */
    switch(id) {
    case 0: rect(x+7,y+5,19,3,cap);rect(x+24,y+5,6,2,trim);pixel(x+27,y+7,cap);break;
    case 1: rect(x+9,y+2,15,2,trim);rect(x+5,y+4,23,3,trim);
            rect(x+2,y+7,31,2,RGB(16,12,8));rect(x+4,y+7,26,1,trim);break;
    case 2: rect(x+8,y+3,18,5,cap);rect(x+5,y+7,25,2,trim);
            rect(x+14,y+23,10,2,RGB(20,21,19));break;
    case 3: rect(x+10,y+1,15,3,cap);rect(x+7,y+4,20,4,cap);
            rect(x+3,y+8,30,2,RGB(11,13,9));rect(x+9,y+6,17,2,trim);break;
    case 4: rect(x+8,y+15,9,5,INK);rect(x+20,y+15,8,5,INK);
            rect(x+17,y+16,3,2,INK);rect(x+10,y+16,5,2,RGB(20,25,23));rect(x+22,y+16,4,2,RGB(20,25,23));break;
    case 6: rect(x+6,y+4,25,3,trim);rect(x+11,y+1,14,3,cap);
            rect(x+9,y+21,3,4,guide->hair);break;
    case 7: rect(x+8,y+2,20,5,cap);rect(x+5,y+7,24,2,trim);
            rect(x+4,y+11,4,13,guide->hair);rect(x+4,y+23,4,2,trim);break;
    case 8: rect(x+7,y+3,22,4,cap);rect(x+5,y+7,25,2,trim);
            rect(x+16,y+3,4,4,WHITE);rect(x+17,y+4,2,2,GOLD);break;
    case 9: rect(x+6,y+2,22,7,trim);rect(x+5,y+6,5,12,cap);rect(x+25,y+6,5,12,cap);
            rect(x+10,y+3,15,4,cap);break;
    case 10: rect(x+6,y+7,23,3,cap);rect(x+8,y+7,7,4,INK);rect(x+18,y+7,7,4,INK);
             rect(x+9,y+8,4,2,trim);rect(x+19,y+8,4,2,trim);break;
    case 11: rect(x+8,y+2,21,5,cap);rect(x+6,y+6,26,3,trim);
             rect(x+12,y+22,11,2,guide->hair);break;
    default: rect(x+24,y+9,5,3,trim);rect(x+27,y+13,4,11,color[2]);
             rect(x+27,y+23,4,2,trim);break;
    }
    if(game_state.phase==NPC_DIALOG) {
        unsigned beat=game_state.guide_step;
        if(beat==2) {
            line(x+10,y+14,x+14,y+12,INK);rect(x+21,y+14,5,1,INK);
            rect(x+16,y+21,4,3,RGB(17,10,10));
        } else if(beat==3 || beat==5) {
            line(x+10,y+17,x+12,y+15,INK);line(x+12,y+15,x+14,y+17,INK);
            line(x+21,y+17,x+23,y+15,INK);line(x+23,y+15,x+25,y+17,INK);
            rect(x+15,y+22,8,2,INK);rect(x+17,y+24,4,1,INK);
        } else if(beat==4) {
            line(x+10,y+14,x+15,y+16,INK);line(x+21,y+16,x+26,y+14,INK);
        }
    }
}
static void map_crown(int x,int y,Color fill) {
    rect(x,y+3,9,3,fill);rect(x,y,1,4,fill);rect(x+4,y-1,1,4,fill);
    rect(x+8,y,1,4,fill);pixel(x+1,y+2,fill);pixel(x+7,y+2,fill);
}
static int map_near(unsigned x,unsigned y) {
    int dx=(int)game_state.map_x-(int)x,dy=(int)game_state.map_y-(int)y;
    return (dx<0?-dx:dx)+(dy<0?-dy:dy)<=1;
}
/* The first line names the subject, the second line the action. Resolving
   prompts in input order avoids pointing at a perch behind the local guide. */
static void map_key(int x,const char *key,const char *action){
    int w=(int)text_width(key,1)+4;
    rect(x,149,w,10,RGB(8,13,13));rect(x,149,w,1,RGB(16,20,18));
    text(x+2,151,key,WHITE,1);text(x+w+4,151,action,PAPER,1);
}
static void map_action(const char *label){
    int w=(int)text_width(label,1)+8;
    rect(7,133,w,11,INK);rect(7,133,2,11,GOLD);
    text(12,135,label,WHITE,1);
}
static void map_caption(unsigned id) {
    const TrailGuide *guide=&trail_guides[id];
    unsigned boss=campaign_boss_slot(id);
    unsigned count=rules_count(game_state.region_seen[id]),goal=campaign_goal(id);
    Color shade=NOTE;
    rect(0,118,240,30,PAPER);rect(0,117,240,1,district_lights[id/3]);rect(0,148,240,12,INK);
    rect(0,118,3,30,district_inks[id/3]);
    if(game_state.phase==NPC_DIALOG) {
        /* The larger dialogue panel owns everything below the scenery. */
        return;
    }
    unsigned bit=1u<<id,mx=game_state.map_x,my=game_state.map_y;
    int near_guide=map_near(world_guide_x(id),world_guide_y(id));
    int approach=world_observe_here(&game_state);
    int near_post=!near_guide && !approach && id<3 && map_near(world_post_x(id),world_post_y(id));
    int found=(game_state.hide_found&bit)!=0;
    int ready=(game_state.request_ready&bit) && !(game_state.request_done&bit);
    if(game_state.notice==MAP_NOTICE_LOCKED){
        text(8,122,"EXIT LOCKED",INK,1);
        text(8,135,boss<9?"FINISH THE SURVEY AND BOSS PHOTO":"FINISH THE LOCAL SURVEY TO LEAVE",shade,1);
    } else if(game_state.notice==MAP_NOTICE_FINISH){
        text(8,122,(game_state.cleared_mask&LAND_MASK)==LAND_MASK?"EXPEDITION COMPLETE":"END OF THE FLYWAY",INK,1);
        text(8,135,"THE EXIT BOAT LEADS TO NANHUI",shade,1);
    } else if(id<REGION_COUNT && hide_here(id,mx,my)){
        text(8,122,found?"OBSERVATION HIDE":"HIDDEN VIEWPOINT",INK,1);
        map_action(found?"A VIEW HIDE":"A CLAIM STAMP");
        text(133,135,found?"STAMP KEPT":"NEW DISCOVERY",shade,1);
    } else if(id<REGION_COUNT && hide_near(id,mx,my)){
        unsigned key=hide_direction(id);
        text(8,122,found?"OBSERVATION HIDE":"FOLLOW THE TRACKS",INK,1);
        rect(215,120,16,11,INK);
        /* Point at the actual branch, with a wide arrowhead and narrow tail. */
        if(key==KEY_LEFT || key==KEY_RIGHT){
            rect(218,125,10,1,GOLD);
            for(int j=0;j<4;j++)rect(key==KEY_LEFT?218+j:227-j,125-j,1,2*j+1,GOLD);
        }else{
            rect(223,122,1,7,GOLD);
            for(int j=0;j<4;j++)rect(223-j,key==KEY_UP?122+j:128-j,2*j+1,1,GOLD);
        }
        text(8,135,hide_hint(id),shade,1);
    } else if(!approach && id==0 && map_near(world_dock_x(id),world_dock_y(id)) && !near_guide && !near_post){
        unsigned crew=rules_count(game_state.crew);
        text(8,122,"THE WHARF BOAT",INK,1);
        if(game_state.assist) text(158,122,"FREE BOARD",shade,1);
        else {number(crew>=10?166:172,122,crew,INK,1);text(178,122,"/12 CREW",shade,1);}
        if(crew>=SEA_CREW || game_state.assist) map_action("Z/A SET SAIL");
        else text(8,135,"FOUR GIFTED GUIDES SIGN THE ROSTER",shade,1);
    } else if(approach && !near_guide && !near_post){
        unsigned slot=world_perch_slot(&game_state,game_state.encounter-1);
        text(8,122,birds[region_species(id,slot)].name,INK,1);
        if(approach>0)map_action("Z/A OBSERVE");
        else text(8,135,approach==-1?"LOGGED HERE":"REST AT GUIDE",shade,1);
        text(163,135,habitat_name(slot/3),shade,1);
    } else {
        if(game_state.notice==MAP_NOTICE_ARRIVAL && !near_guide)text(8,122,"NEW TRAIL",INK,1);
        else {
            text(8,122,guide->guide,INK,1);
            text(13+(int)text_width(guide->guide,1),122,guide->role,shade,1);
        }
        Color survey=BUTTON;
        rect(155,120,78,11,survey);
        text(160,122,id==SEA_MAP?"SPECIES":"SURVEY",PAPER,1);
        number(208,122,count,LIGHT_GOLD,1);text(215,122,"/",PAPER,1);
        number(222,122,id==SEA_MAP?9:goal,PAPER,1);
        if(id==11 && (game_state.cleared_mask&bit) && map_near(world_exit_x(id),world_exit_y(id)))
            map_action("A WHARF BOAT");
        else if(near_guide)map_action(id==SEA_MAP?"Z/A TALK":ready?"A TALK / DELIVER":"A TALK / STORY");
        else if(near_post){
            if(game_state.tide_pass)text(8,135,"PASS READY / EXIT >",INK,1);
            else map_action("Z/A TIDE PASS");
        }
        else if(map_near(world_exit_x(id),world_exit_y(id))) text(8,135,"WALK TO EXIT >",INK,1);
        else if(id>=1 && id<SEA_MAP && map_near(0,world_west_y(id))) text(8,135,"WALK LEFT TO RETURN <",INK,1);
        else if(ready)text(8,135,"RETURN TO YOUR GUIDE",INK,1);
        else text(8,135,id==SEA_MAP?"TALK TO OLD FEN":"APPROACH A BIRD",INK,1);
        if(boss<9) {
            map_crown(152,135,RGB(16,10,7));
            text(165,135,(game_state.boss_mask&bit)?"BOSS CLEAR":"BOSS SURVEY",INK,1);
        } else if(game_state.assist) text(176,135,"FREE ROAM",shade,1);
        else if(id<3 && game_state.tide_pass && !near_post) text(169,135,"PASS READY",shade,1);
        else if(id<REGION_COUNT && game_state.hide_pass && game_state.trip_region==id) text(157,135,id/3==1?"QUIET PASS":"FREE CROSS",shade,1);
    }
    map_key(4,"X/B","ROUTES");map_key(78,"ENTER","BADGES");map_key(178,"TAB","ATLAS");
}
/* The untouched terrain is cached in EWRAM. Walking and dialogue only restore
 * a single contiguous strip before drawing the two people and status text. */
#include "world_life.h"
#include "hide_art.h"

static void map_people(unsigned id){
    unsigned gx=world_guide_x(id),gy=world_guide_y(id);
    int overlap=game_state.map_x==gx && game_state.map_y==gy;
    int x=8+16*(int)gx-(overlap?6:0),y=30+14*(int)gy;
    if(id==SEA_MAP) map_boatman(x,y);
    else map_character(x,y,(int)id,0,0);
    if(campaign_boss_slot(id)<9){
        rect(x+3,y-24,13,10,INK);map_crown(x+5,y-22,GOLD);
    } else map_mark(x+7,y-20,1,(game_state.cleared_mask>>id)&1u);
    if(id==SEA_MAP){
        /* The signed crew stands watch around the deck. */
        static const uint8_t spots[SEA_CREW][2]={{3,3},{9,3},{4,2},{10,4}};
        unsigned index=0;
        for (unsigned m=0;m<REGION_COUNT;m++) {
            if (!(field_team(&game_state)&(1u<<m))) continue;
            if (index>=SEA_CREW) break;
            map_character(8+16*(int)spots[index][0],30+14*(int)spots[index][1],(int)m,0,0);
            index++;
        }
    }
    int px=8+16*(int)game_state.map_x+(overlap?5:0),py=30+14*(int)game_state.map_y;
    map_character(px,py,-1,game_state.facing,(game_state.map_x+game_state.map_y)&1u);
    if(game_state.flush_ticks && game_state.phase==OVERWORLD && world_observe_here(&game_state)>0)
        map_mark(px,py-23,1,0);
}
/* People only need redrawing when their own state changes, or when an
 * incremental life patch touched a person's sprite cell. */
static unsigned map_people_key,map_people_valid;
static unsigned map_people_state(unsigned id){
    unsigned k=(unsigned)id;
    k|=((unsigned)game_state.map_x&63u)<<5;
    k|=((unsigned)game_state.map_y&63u)<<11;
    k|=((unsigned)game_state.facing&3u)<<17;
    k|=((game_state.cleared_mask>>id)&1u)<<19;
    k|=((game_state.flush_ticks && game_state.phase==OVERWORLD && world_observe_here(&game_state)>0)?1u:0u)<<20;
    k|=((unsigned)game_state.hat&3u)<<21;
    k|=((unsigned)game_state.shirt&7u)<<23;
    k|=((unsigned)game_state.pants&3u)<<26;
    k|=((unsigned)game_state.hair&3u)<<28;
    k^=(unsigned)game_state.map_book<<2;
    if(id==SEA_MAP) k^=field_team(&game_state)*2654435761u;
    return k;
}
static int map_patch_hits(int x,int y,int w,int h,int px,int py){
    return x+w>px-8 && x<px+8 && y+h>py-18 && y<py+2;
}
static int map_people_patched(unsigned id){
    unsigned gx=world_guide_x(id),gy=world_guide_y(id);
    int gx0=8+16*(int)gx,gy0=30+14*(int)gy;
    int px0=8+16*(int)game_state.map_x,py0=30+14*(int)game_state.map_y;
    WorldPatch list[8]; unsigned n=0;
    list[n++]=world_old_flock;
    for(unsigned h=0;h<3;h++){
        list[n++]=world_old_bird[h];
        list[n++]=(WorldPatch){world_bank_x(id,h)-15,world_bank_y(id,h)-14,31,20};
    }
    list[n++]=(WorldPatch){px0-6,py0-30,18,17};
    for(unsigned i=0;i<n;i++){
        WorldPatch p=list[i];
        if(map_patch_hits(p.x,p.y,p.w,p.h,gx0,gy0)||map_patch_hits(p.x,p.y,p.w,p.h,px0,py0))
            return 1;
        if(id==SEA_MAP && game_state.crew){
            static const uint8_t spots[SEA_CREW][2]={{3,3},{9,3},{4,2},{10,4}};
            unsigned index=0;
            for(unsigned m=0;m<REGION_COUNT && index<SEA_CREW;m++) if(field_team(&game_state)&(1u<<m)){
                if(map_patch_hits(p.x,p.y,p.w,p.h,8+16*(int)spots[index][0],30+14*(int)spots[index][1]))
                    return 1;
                index++;
            }
        }
    }
    return 0;
}
static void __attribute__((unused)) overworld_motion(void){
    unsigned id=game_state.map_book;
    unsigned key=map_people_state(id);
    int before=map_people_patched(id);
    world_life(id,1);
    int after=map_people_patched(id);
    if(!map_people_valid || key!=map_people_key || before || after){
        map_people(id);
        map_people_key=key;
        map_people_valid=1;
    }
}
static void overworld(void) {
    unsigned id=game_state.map_book;
    unsigned terrain_key=id+1+((id==REGION_COUNT-1 && (game_state.cleared_mask&(1u<<id)))?32u:0u);
    if(id<REGION_COUNT)terrain_key|=((game_state.hide_found>>id)&1u)<<6;
    if(map_cached_key!=terrain_key){
        flight_cached_bird=0;
        land_paint(id);map_path(id);world_landmarks(id);
        if(id<3){
            int px=8+16*(int)world_post_x(id),py=30+14*(int)world_post_y(id);
            rect(px-1,py-10,3,10,RGB(11,12,10));rect(px-6,py-14,13,8,INK);
            rect(px-5,py-13,11,6,RGB(24,23,15));
            line(px-3,py-10,px-1,py-12,RGB(8,15,16));line(px-1,py-12,px+1,py-10,RGB(8,15,16));
            line(px+1,py-10,px+3,py-12,RGB(8,15,16));
        }
        if(id==0){
            /* The wharf: a gangplank and the waiting pelagic boat. */
            int px=8+16*(int)world_dock_x(id),py=30+14*(int)world_dock_y(id);
            rect(px-4,py+2,14,3,RGB(11,12,10));rect(px-4,py-2,14,2,RGB(24,23,15));
            map_boat(px-16,py+12);
            line(px+10,py-2,px+14,py-2,RGB(8,15,16));
        }
        if(id<REGION_COUNT)hide_marker(id);
        copy(map_terrain,(const Color *)(VRAM+16*240),240*101);
        map_cached_key=terrain_key;
    } else copy((Color *)(VRAM+16*240),map_terrain,240*101);
    world_life(id,0);map_people(id);map_people_key=map_people_state(id);map_people_valid=1;
    Color accent=district_lights[id/3];
    rect(0,0,240,15,district_panels[id/3]);rect(0,15,240,1,accent);
    /* A location pin and numbered stop tab keep the two scales distinct. */
    rect(5,3,7,5,accent);rect(6,8,5,2,accent);rect(7,10,3,1,accent);
    pixel(8,11,accent);rect(7,4,3,3,district_inks[id/3]);
    text(17,4,trail_guides[id].province,WHITE,1);
    int left=17+(int)text_width(trail_guides[id].province,1);
    rect(left+3,4,1,7,accent);text(left+10,4,province_landmarks[id],PAPER,1);
    rect(195,2,40,11,accent);
    if(id==SEA_MAP) text(206,4,"SEA",INK,1);
    else {number(id<9?203:200,4,id+1,INK,1);text(id<9?210:213,4,"/12",INK,1);}
    map_caption(id);
}
static void atlas_label(int x,int y,const char *name) {
    char first[19];int n=0,last_space=-1;
    while(name[n] && n<18) {if(name[n]==' ') last_space=n;n++;}
    if(!name[n]) {text(x,y,name,INK,1);return;}
    int split=last_space>0?last_space:n;
    for(int i=0;i<split;i++) first[i]=name[i];
    first[split]=0;
    text(x,y,first,INK,1);text(x,y+8,name+split+(name[split]==' '),INK,1);
}
static void atlas(void) {
    Color paper=RGB(30,29,25),rule=RGB(23,22,18),faint=NOTE;
    Color stamp=BUTTON;
    unsigned page=game_state.atlas_page;
    rect(0,0,240,160,paper);rect(0,0,240,17,INK);rect(0,17,240,1,GOLD);
    text(7,5,"POCKET ATLAS",PAPER,1);
    unsigned count=rules_atlas_count(&game_state);
    number(count<10?196:190,5,count,GOLD,1);text(205,5,"/",PAPER,1);number(213,5,SPECIES_COUNT,PAPER,1);
    rect(119,18,1,129,rule);rect(120,18,1,129,RGB(28,26,22));
    for(unsigned i=0;i<6;i++){
        unsigned id=page*6+i;
        int x=5+(i%2)*120,y=19+(i/2)*43;
        if(id>=SPECIES_COUNT) continue;
        int seen=rules_atlas_has(&game_state,id);
        if(i>=2) rect(x-2,y-1,114,1,rule);
        rect(x+1,y+3,17,10,seen?stamp:rule);
        if(id<9) {text(x+3,y+5,"0",seen?PAPER:INK,1);number(x+9,y+5,id+1,seen?PAPER:INK,1);}
        else number(x+3,y+5,id+1,seen?PAPER:INK,1);
        if(seen) {
            const char *status=species_rarity_text(id);
            text(x+1,y+16,status,status[0]=='L'?faint:RGB(16,10,8),1);
            bird((int)id,x+76,y+12,1);
            /* Keep long species names below the tail, inside this 43-row cell. */
            rect(x,y+26,113,15,paper);
            atlas_label(x+1,y+27,birds[id].name);
        } else {
            /* An unfilled field-note line and feather are the unrevealed entry. */
            line(x+54,y+18,x+68,y+4,rule);line(x+58,y+13,x+60,y+7,rule);
            line(x+60,y+12,x+67,y+10,rule);line(x+64,y+8,x+67,y+3,rule);
            text(x+1,y+27,"UNRECORDED",faint,1);
        }
    }
    rect(0,148,240,12,INK);text(6,151,"UP BOOK",PAPER,1);
    text(67,151,"<",GOLD,1);number(80,151,page+1,WHITE,1);text(88,151,"/",GOLD,1);number(96,151,(SPECIES_COUNT+5)/6,PAPER,1);text(106,151,">",GOLD,1);
    text(120,151,"ENTER GIFTS  B MAP",PAPER,1);
}
static void pin_emblem(int x,int y,unsigned id,int awarded,int secret) {
    Color edge=awarded?RGB(12,13,11):RGB(17,18,16);
    Color metal=awarded?RGB(26,21,11):RGB(22,23,20);
    Color face=awarded?(id>=16?RGB(4,13,18):district_inks[id/4]):RGB(18,20,18);
    Color mark=awarded?RGB(31,28,18):RGB(27,28,24);
    rect(x+3,y+13,5,8,edge);rect(x+11,y+13,5,8,edge);
    rect(x+4,y+14,3,5,metal);rect(x+12,y+14,3,5,metal);
    rect(x+3,y,13,17,edge);rect(x,y+3,19,11,edge);
    rect(x+3,y+1,13,15,metal);rect(x+1,y+3,17,11,metal);
    rect(x+4,y+3,11,11,face);rect(x+3,y+5,13,7,face);
    if(secret){rect(x+6,y+7,7,5,mark);rect(x+7,y+4,5,4,mark);rect(x+8,y+5,3,2,face);return;}
    switch(id%4) {
    case 0: /* camera */ rect(x+4,y+6,11,6,mark);rect(x+6,y+4,4,2,mark);
            rect(x+8,y+7,4,4,face);pixel(x+9,y+8,mark);break;
    case 1: /* field book */ rect(x+4,y+5,5,7,mark);rect(x+10,y+5,5,7,mark);
            rect(x+6,y+7,2,1,face);rect(x+11,y+8,2,1,face);break;
    case 2: /* feather */ line(x+5,y+12,x+13,y+4,mark);line(x+7,y+8,x+11,y+4,mark);
            line(x+8,y+10,x+13,y+7,mark);break;
    default: /* migration */ line(x+4,y+6,x+8,y+10,mark);line(x+8,y+10,x+14,y+5,mark);
             line(x+6,y+6,x+9,y+8,mark);break;
    }
}
static void campaign_badges(void) {
    unsigned page=game_state.badge_page;
    Color divider=RGB(23,23,19),muted=NOTE;
    rect(0,0,240,160,PAPER);rect(0,0,240,20,INK);
    text(7,6,"EXPEDITION BADGES",WHITE,1);
    unsigned earned=rules_count(game_state.badges);
    number(earned<10?201:195,6,earned,GOLD,1);text(210,6,"/18",PAPER,1);
    for(unsigned j=0;j<4;j++){
        unsigned id=page*BADGES_PER_PAGE+j;
        if(id>=BADGE_COUNT)break;
        int y=24+j*30,got=(game_state.badges&(1u<<id))!=0,hidden=campaign_badge_hidden(&game_state,id);
        if(j) rect(6,y-4,228,1,divider);
        pin_emblem(8,y,id,got,hidden);
        text(38,y+1,hidden?"HIDDEN BADGE":campaign_badge_name(id),got?PINE:INK,1);
        text(38,y+13,hidden?"DISCOVER IT IN THE FIELD":campaign_badge_goal(id),muted,1);
        if(got) {line(222,y+4,225,y+7,RGB(8,16,11));line(225,y+7,231,y+1,RGB(8,16,11));}
    }
    rect(0,147,240,13,INK);text(7,150,"A PAGE",PAPER,1);number(57,150,page+1,GOLD,1);
    text(64,150,"/5",GOLD,1);text(154,150,"B/SELECT BACK",PAPER,1);
}
static void route_ship(int x, int y, Color c) {
    static const char ship[6][12] = {
        "     1     ",
        "     11    ",
        "     111   ",
        "     1111  ",
        "1111111111 ",
        " 111111111 ",
    };
    for (int row=0;row<6;row++)
        for (int col=0;col<10;col++)
            if (ship[row][col]=='1') VRAM[(y+row)*240+x+col]=c;
}
/* A small portrait of the walker, set into the name bar of the district the
   feet are standing in, so the route book also marks the current position. */
static void route_face(int x,int y) {
    static const char face[9][10]={
        "011111110",
        "111111111",
        "122222221",
        "123222321",
        "122222221",
        "122444221",
        "022222220",
        "001111100",
        "001151100",
    };
    /* The marker is a miniature of the walker, so it reads the same outfit
       slots the map sprite and the outfitter's mirror read. */
    static const Color caps[]={RGB(24,10,6),RGB(26,21,12),RGB(8,15,22)};
    static const Color bands[]={RGB(31,17,8),RGB(13,14,8),RGB(15,21,27)};
    static const Color shirts[]={RGB(8,17,20),RGB(21,9,13),RGB(13,19,9),RGB(25,16,7),RGB(19,22,12)};
    Color hair=game_state.hair==2?RGB(19,11,6):RGB(7,7,8);
    Color cap=caps[game_state.hat],band=bands[game_state.hat];
    Color palette[]={0,RGB(6,6,5),RGB(28,22,13),RGB(20,15,9),hair,shirts[game_state.shirt],GOLD};
    for(int row=0;row<9;row++)
        for(int col=0;col<9;col++){
            char ch=face[row][col];
            if(ch!='0') pixel(x+col,y+row,palette[ch-'0']);
        }
    if(game_state.hair==2) pixel(x+8,y+5,hair);
    else if(game_state.hair==1) { pixel(x,y+5,hair); pixel(x+8,y+5,hair); }
    if(game_state.hat==0) { rect(x,y,9,1,cap); rect(x+1,y+1,7,1,band); }
    else if(game_state.hat==1) { rect(x+2,y,5,1,cap); rect(x,y+1,9,1,band); }
    else { rect(x+1,y,7,1,band); rect(x,y+1,9,1,cap); }
    if(game_state.gender==1) pixel(x+4,y+5,RGB(29,17,14));
}
static unsigned route_drawn_cursor,route_drawn_book,route_drawn_unlocked;
static unsigned route_drawn_cleared,route_drawn_assist,route_drawn_valid;
static void route_row(unsigned id) {
    unsigned selected=game_state.route_cursor;
    Color muted=NOTE,brown=CARD_BROWN;
    if(id==REGION_COUNT) {
        int active=selected==REGION_COUNT;
        rect(6,114,228,12,active?BUTTON:PAPER);
        text(12,117,"KEEPSAKES",active?WHITE:INK,1);
        text(88,117,"BROWSE YOUR COLLECTION",active?PAPER:muted,1);
        return;
    }
    unsigned district=id/3;
    int x=3+(district%2)*119,y=32+(district/2)*48+(id%3)*11;
    int available=game_state.assist || id<=game_state.unlocked;
    int current=id==game_state.map_book,active=id==selected;
    Color bg=active?(current?RGB(27,24,18):BUTTON):PAPER;
    Color fg=current?brown:(active?WHITE:(available?INK:muted));
    rect(x+1,y,113,11,bg);
    if(active)text(x+3,y+2,">",current?brown:LIGHT_GOLD,1);
    text(x+12,y+2,trail_guides[id].province,fg,1);
    if(id==0) route_ship(x+103,y+2,fg);
    else if(game_state.cleared_mask&(1u<<id)){
        line(x+101,y+5,x+104,y+8,fg);line(x+104,y+8,x+109,y+3,fg);
    } else if(!available) {
        rect(x+102,y+5,6,4,fg);rect(x+103,y+2,4,4,fg);
        rect(x+104,y+3,2,2,bg);
    } else if(campaign_boss_slot(id)<9) map_crown(x+100,y+2,fg);
}
static void route_details(void) {
    unsigned selected=game_state.route_cursor;
    int ksel=selected==REGION_COUNT;
    Color muted=NOTE;
    Color here=selected==game_state.map_book?CARD_BROWN:INK;
    Color here_soft=selected==game_state.map_book?OCHRE:muted;
    rect(6,129,228,18,PAPER);
    text(7,130,ksel?"YOUR KEEPSAKE CASE":province_landmarks[selected],ksel?INK:here,1);
    if(ksel) text(142,130,"A TO OPEN",PINE,1);
    else if(selected>game_state.unlocked && !game_state.assist)text(142,130,"ROUTE LOCKED",muted,1);
    else text(142,130,selected==game_state.map_book?"YOU ARE HERE":"A TO TRAVEL",muted,1);
    static const char *const district_skills[]={"TIDE POST","CANOPY HIDE","RIDGE ECHO","SNOW WATCH"};
    if(!ksel) text(7,139,district_skills[selected/3],here_soft,1);
    if(!ksel && campaign_boss_slot(selected)<9)text(142,139,"BOSS SURVEY",INK,1);
}
static void route_picker(void) {
    unsigned selected=game_state.route_cursor;
    Color rule=RGB(23,23,19);
    rect(0,0,240,160,PAPER);rect(0,0,240,18,INK);
    text(6,5,"PROVINCIAL ROUTES",PAPER,1);
    if(game_state.assist) text(177,5,"FREE ROAM",GOLD,1);
    else {number(193,5,rules_count(game_state.cleared_mask&LAND_MASK),GOLD,1);text(208,5,"/12",PAPER,1);}
    for(unsigned district=0;district<4;district++){
        int x=3+(district%2)*119,y=21+(district/2)*48;
        int current=district==game_state.map_book/3;
        rect(x+1,y,113,10,current?RGB(28,24,17):district_panels[district]);
        text(x+5,y+2,district_names[district],current?CARD_BROWN:PAPER,1);
        if(current) route_face(x+104,y+1);
        for(unsigned j=0;j<3;j++) route_row(district*3+j);
    }
    route_row(REGION_COUNT);
    rect(6,127,228,1,rule);route_details();
    rect(0,148,240,12,INK);text(6,151,"A GO",PAPER,1);text(48,151,"ENTER HELP",GOLD,1);text(121,151,"TAB OUTFIT",PAPER,1);
    text(200,151,"B BACK",PAPER,1);
    route_drawn_cursor=selected;route_drawn_book=game_state.map_book;
    route_drawn_unlocked=game_state.unlocked;route_drawn_cleared=game_state.cleared_mask;
    route_drawn_assist=game_state.assist;route_drawn_valid=1;
}
static void route_update(void) {
    if(!route_drawn_valid || route_drawn_book!=game_state.map_book ||
       route_drawn_unlocked!=game_state.unlocked || route_drawn_cleared!=game_state.cleared_mask ||
       route_drawn_assist!=game_state.assist) {route_picker();return;}
    if(route_drawn_cursor==game_state.route_cursor)return;
    route_row(route_drawn_cursor);
    route_row(game_state.route_cursor);
    route_details();
    route_drawn_cursor=game_state.route_cursor;
}
#endif
