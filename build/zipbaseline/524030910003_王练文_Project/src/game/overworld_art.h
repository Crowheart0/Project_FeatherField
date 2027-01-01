/* Original scenery and pixel sprites for the twelve field-guide maps. The road
 * uses the same traversability test as input, including both bridge spans. */
#ifndef FEATHER_OVERWORLD_ART_H
#define FEATHER_OVERWORLD_ART_H
typedef struct {
    const char *province, *guide, *role, *line1, *line2;
    Color coat, trim, hair;
} TrailGuide;
static const TrailGuide trail_guides[]={
    {"SHANGHAI","MEI","TIDE COUNTER","TRADE YOUR TIDE PASS FOR","ONE FREE HABITAT CROSSING.",RGB(25,9,9),RGB(31,25,17),RGB(7,7,9)},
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
    {"LIAONING","LAI","FLYWAY WARDEN","THE BOSS MUST BE IN FLIGHT.","NO MISSES. FINISH IN GOLD.",RGB(22,10,12),RGB(30,23,12),RGB(15,14,13)}
};
static const char *const province_landmarks[]={
    "BUND FERRY","TEA TERRACES","REED FLATS","TULOU COVE","POYANG PIERS","DANXIA RAPIDS",
    "BAMBOO GULLY","PLATEAU LAKE","KARST FALLS","BIRCH MARSH","CRATER RIM","RED BEACH"};
static const char *const district_names[]={"TIDELANDS","EVERGREEN","HIGHLANDS","SNOWLANDS"};
static const Color district_inks[]={RGB(7,15,16),RGB(8,14,11),RGB(13,12,17),RGB(10,13,18)};
static const Color district_lights[]={RGB(28,24,13),RGB(22,27,15),RGB(27,21,24),RGB(23,27,30)};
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
        RGB(23,23,21),RGB(21,21,22),RGB(24,18,15)};
    Color edge=district_inks[map/3],bed=beds[map];
    for(int pass=0;pass<2;pass++){
        int r=pass?2:3;Color color=pass?bed:edge;
        for(unsigned row=1;row<=5;row++) for(unsigned col=1;col<=13;col++){
            if(!world_walkable(map,col,row)) continue;
            int x=8+(int)col*16,y=30+(int)row*14;
            if(world_walkable(map,col+1,row)) rect(x-r,y-r,17+r*2,1+r*2,color);
            if(world_walkable(map,col,row+1)) rect(x-r,y-r,1+r*2,15+r*2,color);
            if(pass && (map==0 || map==4 || map==11)) {
                /* Deck joints turn the harbor, stilt village and flyway
                 * walks into boardwalks. The white cap is the rail end. */
                if(world_walkable(map,col+1,row)) {rect(x+6,y-2,1,5,edge);pixel(x+15,y-3,PAPER);}
                if(world_walkable(map,col,row+1)) {rect(x-2,y+6,5,1,edge);pixel(x-3,y+12,PAPER);}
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
        palette[2]=RGB(24,10,6);palette[3]=RGB(31,17,8);
    }
    rect(x-5,y,11,2,RGB(13,15,12));
    map_sprite(x-6,y-15,facing==3?back:(facing?profile:front),16,palette,1,facing==1);
    if(player && stride) {
        rect(x-3,y,3,2,palette[1]);rect(x+1,y-1,2,1,palette[7]);
    }
    if(player) {
        /* Bright camera strap, off-white lens, and a conspicuous red field cap. */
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
static void map_portrait(int x,int y,unsigned id) {
    static const char *const face[]={
        "0000011111100000","0001122222211000","0012222333222100","0012222222222100",
        "0122222444422210","0122244444422210","0122444444442210","0124454444542210",
        "0014414444144100","0014444444444100","0001444454441000","0000144554410000",
        "0000114444110000","0011661441661100","0155666116665510","1555566666655551"};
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
}
static void map_crown(int x,int y,Color fill) {
    rect(x,y+3,9,3,fill);rect(x,y,1,4,fill);rect(x+4,y-1,1,4,fill);
    rect(x+8,y,1,4,fill);pixel(x+1,y+2,fill);pixel(x+7,y+2,fill);
}
static int map_near(unsigned x,unsigned y) {
    int dx=(int)game_state.map_x-(int)x,dy=(int)game_state.map_y-(int)y;
    return (dx<0?-dx:dx)+(dy<0?-dy:dy)<=1;
}
static void map_caption(unsigned id) {
    const TrailGuide *guide=&trail_guides[id];
    unsigned boss=campaign_boss_slot(id);
    unsigned count=rules_count(game_state.region_seen[id]),goal=campaign_goal(id);
    Color shade=RGB(12,16,15);
    rect(0,118,240,30,PAPER);rect(0,117,240,1,GOLD);rect(0,148,240,12,INK);
    if(game_state.phase==NPC_DIALOG) {
        rect(0,106,240,42,PAPER);rect(0,105,240,1,GOLD);
        map_portrait(5,110,id);
        text(47,109,guide->guide,INK,1);text(75,109,guide->role,shade,1);
        if(boss<9) {
            text(47,122,birds[region_species(id,boss)].name,INK,1);
            text(47,133,id==11?"CLEAN GOLD SHUTTER IN FLIGHT":"NO MISSES. FINISH IN GOLD.",INK,1);
        } else {
            text(47,122,guide->line1,INK,1);text(47,133,guide->line2,INK,1);
        }
        text(8,151,"Z/A START SURVEY",GOLD,1);text(138,151,"X/B LEAVE",PAPER,1);
    } else {
        text(7,121,guide->guide,INK,1);text(34,121,guide->role,shade,1);
        text(159,121,"SURVEY",shade,1);number(201,121,count,INK,1);
        text(208,121,"/",shade,1);number(216,121,goal,INK,1);
        if(id<3 && map_near(world_post_x(id),world_post_y(id))) {
            text(7,135,game_state.tide_pass?"TIDE PASS READY":"Z/A TAKE TIDE PASS",INK,1);
        } else {
            text(7,135,map_near(world_guide_x(id),world_guide_y(id))?"Z/A TALK":"WALK TO THE GUIDE",INK,1);
        }
        if(boss<9) {
            map_crown(138,135,RGB(16,10,7));
            text(152,135,(game_state.boss_mask&(1u<<id))?"BOSS CLEAR":"BOSS SURVEY",INK,1);
        } else if(game_state.assist) text(176,135,"FREE ROAM",shade,1);
        else if(id<3 && game_state.tide_pass) text(169,135,"PASS READY",shade,1);
        text(3,151,"X/B ROUTES",PAPER,1);text(68,151,"ENTER/START BADGES",GOLD,1);text(183,151,"SEL ATLAS",PAPER,1);
    }
}
/* The untouched terrain is cached in EWRAM. Walking and dialogue only restore
 * a single contiguous strip before drawing the two people and status text. */
static Color map_terrain[240*101];
static unsigned map_cached_key;
static void overworld(void) {
    unsigned id=game_state.map_book;
    if(map_cached_key!=id+1){
        land_paint(id);map_path(id);
        if(id<3){
            int px=8+16*(int)world_post_x(id),py=30+14*(int)world_post_y(id);
            rect(px-1,py-10,3,10,RGB(11,12,10));rect(px-6,py-14,13,8,INK);
            rect(px-5,py-13,11,6,RGB(24,23,15));
            line(px-3,py-10,px-1,py-12,RGB(8,15,16));line(px-1,py-12,px+1,py-10,RGB(8,15,16));
            line(px+1,py-10,px+3,py-12,RGB(8,15,16));
        }
        copy(map_terrain,(const Color *)(VRAM+16*240),240*101);
        map_cached_key=id+1;
    } else copy((Color *)(VRAM+16*240),map_terrain,240*101);
    unsigned gx=world_guide_x(id),gy=world_guide_y(id);
    int overlap=game_state.map_x==gx && game_state.map_y==gy;
    int x=8+16*(int)gx-(overlap?6:0),y=30+14*(int)gy;
    map_character(x,y,(int)id,0,0);
    if(campaign_boss_slot(id)<9){
        rect(x+3,y-24,13,10,INK);map_crown(x+5,y-22,GOLD);
    } else map_mark(x+7,y-20,1,(game_state.cleared_mask>>id)&1u);
    map_character(8+16*(int)game_state.map_x+(overlap?5:0),30+14*(int)game_state.map_y,-1,
                  game_state.facing,(game_state.map_x+game_state.map_y)&1u);
    rect(0,0,240,15,district_inks[id/3]);rect(0,15,240,1,district_lights[id/3]);
    text(6,4,trail_guides[id].province,WHITE,1);
    int left=6;const char *p=trail_guides[id].province;while(*p++){left+=6;}
    text(left+3,4,"/",district_lights[id/3],1);text(left+13,4,province_landmarks[id],PAPER,1);
    number(id<9?202:196,4,id+1,district_lights[id/3],1);text(211,4,"/12",PAPER,1);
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
    Color paper=RGB(30,29,25),rule=RGB(23,22,18),faint=RGB(13,16,14);
    Color stamp=RGB(8,16,15);
    unsigned page=game_state.atlas_page;
    rect(0,0,240,160,paper);rect(0,0,240,17,INK);rect(0,17,240,1,GOLD);
    text(7,5,"POCKET ATLAS",PAPER,1);
    unsigned count=rules_count(game_state.atlas_seen);
    number(count<10?196:190,5,count,GOLD,1);text(205,5,"/",PAPER,1);number(213,5,SPECIES_COUNT,PAPER,1);
    rect(119,18,1,129,rule);rect(120,18,1,129,RGB(28,26,22));
    for(unsigned i=0;i<6;i++){
        unsigned id=page*6+i;
        int x=5+(i%2)*120,y=19+(i/2)*43;
        if(id>=SPECIES_COUNT) continue;
        int seen=(game_state.atlas_seen&(1u<<id))!=0;
        if(i>=2) rect(x-2,y-1,114,1,rule);
        rect(x+1,y+3,17,10,seen?stamp:rule);
        if(id<9) {text(x+3,y+5,"0",seen?PAPER:INK,1);number(x+9,y+5,id+1,seen?PAPER:INK,1);}
        else number(x+3,y+5,id+1,seen?PAPER:INK,1);
        if(seen) {
            static const char *const rarity_names[]={"COMMON","UNCOMMON","RARE","EPIC"};
            unsigned rare=species_rarity(id)-1;
            text(x+1,y+16,rarity_names[rare],rare>=2?RGB(16,10,8):faint,1);
            bird((int)id,x+76,y+12,1);
            atlas_label(x+1,y+25,birds[id].name);
        } else {
            /* An unfilled field-note line and feather are the unrevealed entry. */
            line(x+54,y+18,x+68,y+4,rule);line(x+58,y+13,x+60,y+7,rule);
            line(x+60,y+12,x+67,y+10,rule);line(x+64,y+8,x+67,y+3,rule);
            text(x+1,y+27,"UNRECORDED",faint,1);
        }
    }
    rect(0,148,240,12,INK);text(6,151,"A PAGE",PAPER,1);
    text(67,151,"<",GOLD,1);number(80,151,page+1,WHITE,1);text(88,151,"/",GOLD,1);number(96,151,(SPECIES_COUNT+5)/6,PAPER,1);text(106,151,">",GOLD,1);
    text(130,151,"B MAP  SELECT BACK",PAPER,1);
}
static void pin_emblem(int x,int y,unsigned id,int awarded,int secret) {
    Color edge=awarded?RGB(12,13,11):RGB(17,18,16);
    Color metal=awarded?RGB(26,21,11):RGB(22,23,20);
    Color face=awarded?district_inks[id/4]:RGB(18,20,18);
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
    Color divider=RGB(23,23,19),muted=RGB(12,15,13);
    rect(0,0,240,160,PAPER);rect(0,0,240,20,INK);
    text(7,6,"EXPEDITION BADGES",WHITE,1);
    unsigned earned=rules_count(game_state.badges);
    number(earned<10?201:195,6,earned,GOLD,1);text(210,6,"/16",PAPER,1);
    for(unsigned j=0;j<4;j++){
        unsigned id=page*4+j;
        int y=24+j*30,got=(game_state.badges&(1u<<id))!=0,hidden=id>=13 && !got;
        if(j) rect(6,y-4,228,1,divider);
        pin_emblem(8,y,id,got,hidden);
        text(38,y+1,hidden?"HIDDEN BADGE":campaign_badge_name(id),got?RGB(7,15,11):INK,1);
        text(38,y+13,hidden?"DISCOVER IT IN THE FIELD":campaign_badge_goal(id),muted,1);
        if(got) {line(222,y+4,225,y+7,RGB(8,16,11));line(225,y+7,231,y+1,RGB(8,16,11));}
    }
    rect(0,147,240,13,INK);text(7,150,"A PAGE",PAPER,1);number(57,150,page+1,GOLD,1);
    text(64,150,"/4",GOLD,1);text(154,150,"B/SELECT BACK",PAPER,1);
}
static void route_picker(void) {
    unsigned selected=game_state.route_cursor;
    Color muted=RGB(13,16,15),rule=RGB(23,23,19);
    rect(0,0,240,160,PAPER);rect(0,0,240,18,INK);
    text(6,5,"PROVINCIAL ROUTES",PAPER,1);
    if(game_state.assist) text(177,5,"FREE ROAM",GOLD,1);
    else {number(193,5,rules_count(game_state.cleared_mask),GOLD,1);text(208,5,"/12",PAPER,1);}
    for(unsigned district=0;district<4;district++){
        int x=3+(district%2)*119,y=21+(district/2)*53;
        rect(x+1,y,113,10,district_inks[district]);
        text(x+5,y+2,district_names[district],district_lights[district],1);
        for(unsigned j=0;j<3;j++){
            unsigned id=district*3+j;
            int py=y+11+(int)j*12,available=game_state.assist || id<=game_state.unlocked;
            Color fg=id==selected?WHITE:(available?INK:muted);
            if(id==selected) rect(x+1,py,113,11,RGB(10,15,15));
            if(id==selected)text(x+3,py+2,">",GOLD,1);
            text(x+12,py+2,trail_guides[id].province,fg,1);
            if(game_state.cleared_mask&(1u<<id)){
                line(x+101,py+5,x+104,py+8,fg);line(x+104,py+8,x+109,py+3,fg);
            } else if(!available) {
                rect(x+102,py+5,6,4,fg);rect(x+103,py+2,4,4,fg);
                rect(x+104,py+3,2,2,id==selected?INK:PAPER);
            } else if(campaign_boss_slot(id)<9) map_crown(x+100,py+2,fg);
        }
    }
    rect(6,124,228,1,rule);text(7,128,province_landmarks[selected],INK,1);
    if(selected>game_state.unlocked && !game_state.assist)text(142,128,"ROUTE LOCKED",muted,1);
    else text(142,128,selected==game_state.map_book?"YOU ARE HERE":"A TO TRAVEL",muted,1);
    static const char *const district_skills[]={"TIDE POST","CANOPY HIDE","RIDGE ECHO","SNOW WATCH"};
    text(7,138,district_skills[selected/3],muted,1);
    if(campaign_boss_slot(selected)<9)text(142,138,"BOSS SURVEY",INK,1);
    rect(0,148,240,12,INK);text(6,151,"ARROWS PICK",PAPER,1);text(85,151,"A TRAVEL",GOLD,1);
    text(183,151,"B BACK",PAPER,1);
}
#endif
