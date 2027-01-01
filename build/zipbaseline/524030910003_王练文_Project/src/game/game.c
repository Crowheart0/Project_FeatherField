#include "rules.h"
#include "font.h"
#include "backgrounds.h"
#define RGB(r,g,b) ((r)|((g)<<5)|((b)<<10))
typedef uint16_t Color;
static const Color INK=RGB(4,8,9), PAPER=RGB(29,28,23), WHITE=RGB(31,31,28);
static const Color GOLD=RGB(29,21,9), MUTED=RGB(14,17,15), GREEN=RGB(10,20,13);
volatile GameState game_state __attribute__((section(".game_state"),aligned(4)));
#ifdef GAME_PREVIEW
static Color preview_pixels[240*160];
#define VRAM preview_pixels
#else
#define VRAM ((volatile Color *)0x06000000)
#define REG16(a) (*(volatile uint16_t *)(a))
#define REG32(a) (*(volatile uint32_t *)(a))
#endif

static void fill(Color *dest, unsigned count, Color value) {
#ifdef GAME_PREVIEW
    unsigned i; for(i=0;i<count;i++) dest[i]=value;
#else
    volatile Color source=value;
    REG32(0x040000d4)=(uint32_t)&source;
    REG32(0x040000d8)=(uint32_t)dest;
    REG32(0x040000dc)=0x81000000u|count; /* DMA3 immediate, fixed source, 16-bit. */
#endif
}
static void copy(Color *dest,const Color *src,unsigned count) {
#ifdef GAME_PREVIEW
    unsigned i; for(i=0;i<count;i++) dest[i]=src[i];
#else
    REG32(0x040000d4)=(uint32_t)src;
    REG32(0x040000d8)=(uint32_t)dest;
    REG32(0x040000dc)=0x80000000u|count;
#endif
}
static void rect(int x,int y,int w,int h,Color c) {
    int row;
    if(x<0) { w+=x; x=0; } if(y<0) { h+=y; y=0; }
    if(x+w>240) w=240-x;
    if(y+h>160) h=160-y;
    if(w<=0||h<=0) return;
    for(row=0;row<h;row++) fill((Color *)(VRAM+(y+row)*240+x),(unsigned)w,c);
}
static void pixel(int x,int y,Color c) {
    if((unsigned)x<240u && (unsigned)y<160u) VRAM[y*240+x]=c;
}
static void text(int x,int y,const char *s,Color c,int scale) {
    while(*s) {
        int row,col; unsigned char ch=(unsigned char)*s++;
        for(row=0;row<7;row++) {
            unsigned bits=0;
            if(ch>='A'&&ch<='Z') bits=font_letters[ch-'A'][row];
            else if(ch>='0'&&ch<='9') bits=font_digits[ch-'0'][row];
            else if(ch=='-') bits=row==3?14:0;
            else if(ch=='+') bits=row==3?14:((row>1&&row<5)?4:0);
            else if(ch=='/') bits=(row>=1&&row<=5)?(1u<<(row-1)):0;
            else if(ch=='.') bits=row==6?4:0;
            else if(ch=='\'') bits=row<2?4:0;
            else if(ch==':') bits=(row==2||row==5)?4:0;
            else if(ch=='!') bits=(row<4||row==6)?4:0;
            else if(ch=='<') bits=row<4?(1u<<row):(1u<<(6-row));
            else if(ch=='>') bits=row<4?(8u>>row):(8u>>(6-row));
            for(col=0;col<5;col++) if(bits&(16u>>col)) {
                if(scale==1) pixel(x+col,y+row,c); else rect(x+col*scale,y+row*scale,scale,scale,c);
            }
        }
        x+=6*scale;
    }
}
static void number(int x,int y,uint32_t n,Color c,int scale) {
    char s[4]; unsigned i=0;
    if(n>=100) { s[i++]='0'; while(n>=100) { n-=100; s[i-1]++; } }
    if(n>=10 || i) { s[i++]='0'; while(n>=10) { n-=10; s[i-1]++; } }
    s[i++]=(char)('0'+n); s[i]=0; text(x,y,s,c,scale);
}
static void line(int x,int y,int x2,int y2,Color c) {
    int dx=x2>x?x2-x:x-x2, sx=x<x2?1:-1;
    int dy=y2>y?y-y2:y2-y, sy=y<y2?1:-1,err=dx+dy;
    for(;;) { int e; pixel(x,y,c); if(x==x2&&y==y2) break;
        e=err+err; if(e>=dy) {err+=dy;x+=sx;} if(e<=dx) {err+=dx;y+=sy;}
    }
}
#include "bird_art.h"
#include "focus_art.h"
#include "flight_art.h"
static const char *const habitat_names[]={"WOODLAND","WETLAND","MEADOW"};
static const char *const time_names[]={"DAWN","NOON","DUSK"};
static const char *const messages[]={
    "ARROWS PICK SITE AND BIRD", "NEW ENTRY - BEAUTIFUL FIND!",
    "ALREADY IN YOUR FIELD GUIDE", "LOW ENERGY - B TO REST",
    "CHECK THE BIRD WATCH TIME", "NEW DAY - ALERT CLEARED",
    "YOUR FIELD NOTES ARE READY", "STOP THE MARKER IN GREEN",
    "MISSED - TRY AGAIN", "BIRD FLED - LOST 1 ENERGY",
    "WATCH CANCELLED - ENERGY KEPT", "TRACK LOCKED - SHOOT IN GREEN",
    "BIRD ESCAPED - LOST 1 ENERGY", "DAILY STAMP EARNED!", "BIRD ESCAPED - ENERGY PROTECTED"
};
static void scene(unsigned h) { copy((Color *)(VRAM+18*240),backgrounds[h],240*80); }
static void hud(void) {
    rect(0,0,240,18,INK); text(7,5,"FEATHER FIELD",PAPER,1);
    if(game_state.assist) text(85,5,"FREE",GOLD,1);
    text(133,5,"DAY",GOLD,1); number(157,5,game_state.day,PAPER,1); text(164,5,"/3",MUTED,1);
    for(unsigned i=0;i<DAY_ENERGY;i++) rect(187+(int)i*5,6,3,6,i<game_state.energy?GOLD:RGB(9,12,12));
}
static void gameplay(void) {
    unsigned h=game_state.habitat,slot=h*3+game_state.selection,id=region_species(game_state.region,slot);
    const Bird *b=&birds[id];
    unsigned cost=rules_cost(&game_state),travel=h!=game_state.location;
    scene(h); hud();
    rect(6,23,80,12,INK); text(10,26,habitat_names[h],PAPER,1);
    rect(190,23,44,12,INK); text(195,26,time_names[game_state.time],GOLD,1);
    /* A branch or reed gives the large sprite a readable silhouette. */
    if(h==0) {rect(123,88,113,4,RGB(9,9,6)); line(161,89,144,79,RGB(9,9,6));}
    if(game_state.phase==FOCUS || game_state.phase==HAPPY) {focus_capture();focus_bird();}
    else bird((int)id,166,66,0);
    rect(6,40,92,38,INK);
    if(game_state.seen&(1u<<slot)) {
        text(10,44,"RECORDED",GOLD,1);text(10,58,"NO EXTRA COST",PAPER,1);
        text(10,69,"ARROWS PICK",PAPER,1);
    } else {
        text(10,44,"BASE",PAPER,1);number(86,44,b->cost,PAPER,1);
        text(10,53,"TRAVEL",PAPER,1);number(86,53,travel && cost>b->cost,GOLD,1);
        text(10,62,"ALERT",PAPER,1);number(86,62,!travel && cost>b->cost?cost-b->cost:0,GOLD,1);
        text(10,71,"TOTAL",WHITE,1);number(86,71,cost,GOLD,1);
    }
    for(unsigned i=0;i<3;i++) {
        Color c=(game_state.selection==i)?PAPER:INK;
        rect(10+(int)i*20,83,16,11,c);
        number(15+(int)i*20,85,i+1,(game_state.selection==i)?INK:PAPER,1);
        if(game_state.seen&(1u<<(h*3+i))) pixel(23+(int)i*20,85,GOLD);
    }
    rect(0,98,240,50,PAPER); rect(0,98,240,2,GOLD);
    text(8,102,b->name,INK,1);
    text(176,102,"RANK",MUTED,1);
    for(unsigned i=0;i<species_rarity(id);i++) rect(203+(int)i*7,103,4,5,GOLD);
    text(8,111,b->scientific,MUTED,1);
    if(id==0) text(183,111,"GUEST",GREEN,1);
    text(8,120,"COST",MUTED,1); number(38,120,cost,INK,1);
    text(52,120,"BEST",MUTED,1); text(82,120,time_names[b->preferred],INK,1);
    text(139,120,"PTS",MUTED,1); number(163,120,b->points,INK,1);
    text(182,120,"SEEN",MUTED,1); number(212,120,rules_count(game_state.seen),INK,1); text(218,120,"/9",MUTED,1);
    text(8,129,"SUBJECT",INK,1);
    text(76,129,birds[region_species(game_state.region,rules_subject(&game_state))].name,INK,1);
    int cleared=(game_state.cleared_mask&(1u<<game_state.region))!=0;
    const char *hint=cleared && (game_state.message==MSG_NEW || game_state.message==MSG_STAMP)
        ?"SURVEY DONE - SELECT THEN B FOR MAP":messages[game_state.message];
    if(campaign_boss_target(&game_state) && !(game_state.boss_mask&(1u<<game_state.region))) hint=game_state.region==11?"BOSS - FLYING CLEAN GOLD SHOT":"BOSS - CLEAN GOLD SHOT";
    text(8,138,hint,game_state.message==MSG_NEW?GREEN:INK,1);
    rect(0,148,240,12,INK); text(7,151,"A WATCH  B NEXT  SELECT GUIDE",PAPER,1);
}
static int gold_visible(void) {
    unsigned id=game_state.habitat*3+game_state.selection;
    return (id==rules_subject(&game_state) || campaign_boss_target(&game_state)) && !game_state.focus_misses &&
           (birds[region_species(game_state.region,id)].cost==1 || game_state.focus_stage==1);
}
static void focus_meter(void) {
    unsigned lo=rules_focus_start(&game_state),width=rules_focus_width(&game_state);
    rect(16,124,208,14,PAPER);rect(16,125,208,12,INK);
    rect(28+(int)lo*3,126,(int)width*3,10,GREEN);
    if(gold_visible()) rect(28+(int)rules_gold_start(&game_state)*3,126,6,10,GOLD);
    rect(28+(int)game_state.focus_pos*3,124,2,14,WHITE);
}
static void focus_cursor(unsigned previous_pos) {
    unsigned lo=rules_focus_start(&game_state),width=rules_focus_width(&game_state);
    int x=28+(int)previous_pos*3;
    /* Restore only the old two-pixel marker, keeping the target bar visible. */
    rect(x,124,2,14,PAPER);rect(x,125,2,12,INK);
    if(previous_pos>=lo && previous_pos<lo+width) {
        unsigned gold=rules_gold_start(&game_state);
        int over_gold=gold_visible() && previous_pos>=gold && previous_pos<gold+2;
        rect(x,126,2,10,over_gold?GOLD:GREEN);
    }
    rect(28+(int)game_state.focus_pos*3,124,2,14,WHITE);
    if(!game_state.airborne && focus_drawn_level!=rules_focus_blur(&game_state)) focus_bird();
    if(game_state.focus_stage) {
        rect(203,139,18,7,PAPER);
        number(203,139,game_state.follow_left,INK,1);
    }
}
static void happy(void) {
    gameplay();
    if(game_state.message==MSG_STAMP) {
        rect(0,128,240,20,INK);
        text(8,135,"DAILY STAMP EARNED!",GOLD,1);
        number(191,135,rules_count(game_state.stamps),PAPER,1);
        text(199,135,"/ 3",PAPER,1);
    } else {
        rect(0,138,240,10,PAPER);text(8,138,"IN FOCUS - A HAPPY LITTLE HOP!",INK,1);
    }
    rect(0,148,240,12,INK);
    if(game_state.earned_badges) {
        unsigned badge=0;
        while(!(game_state.earned_badges&(1u<<badge))) badge++;
        text(8,151,"BADGE",GOLD,1);text(50,151,campaign_badge_name(badge),PAPER,1);
    } else text(35,151,"A MOMENT FOR YOUR FIELD NOTES",PAPER,1);
}
static void focus_panel(void) {
    unsigned id=region_species(game_state.region,game_state.habitat*3+game_state.selection);
    int following=game_state.focus_stage!=0,tracking=birds[id].cost>1 && !following;
    rect(0,98,240,50,PAPER);rect(0,98,240,2,GOLD);
    text(8,104,birds[id].name,INK,1);
    rect(157,101,76,12,INK);
    text(161,104,tracking?"1/2 TRACK":(following?"2/2 SHUTTER":"1/1 SHUTTER"),PAPER,1);
    text(8,115,game_state.message==MSG_MISS?"MISSED! TRY AGAIN IN GREEN":
         (gold_visible()?(campaign_boss_target(&game_state)?"BOSS SHOT - HIT GOLD CLEANLY":"GREEN TO SHOOT / GOLD FOR A STAMP"):
         (tracking?"A IN GREEN TO TRACK THE BIRD":"A IN GREEN TO SHOOT")),INK,1);
    focus_meter();
    text(8,139,"TRIES",INK,1);number(44,139,3-game_state.focus_misses,INK,1);
    if(following) {
        text(131,139,"STEPS LEFT",INK,1);
        number(203,139,game_state.follow_left,INK,1);
    } else text(95,139,game_state.assist?"FREE EXPLORE":(game_state.flight_guard?"FLIGHT SHIELD READY":"3 MISSES COST 1 ENERGY"),INK,1);
    rect(0,148,240,12,INK);
    text(8,151,tracking?"A TRACK":"A SHOOT",PAPER,1);
    int penalty=(following || game_state.focus_misses) && !game_state.assist && !game_state.flight_guard;
    text(81,151,penalty?"B CANCEL -1 ENERGY":"B CANCEL FREE",PAPER,1);
}
static void framing_panel(void) {
    rect(0,98,240,50,PAPER);rect(0,98,240,2,GOLD);
    text(8,104,birds[region_species(game_state.region,game_state.habitat*3+game_state.selection)].name,INK,1);
    rect(161,101,72,12,INK);text(166,104,"IN FLIGHT",GOLD,1);
    text(8,117,"MOVE THE FRAME ONTO THE BIRD",INK,1);
    text(8,130,game_state.message==MSG_MISS?"MISSED - CENTER THE BIRD":"GREEN FRAME - PRESS A TO LOCK",INK,1);
    text(8,139,"TRIES",INK,1);number(44,139,3-game_state.focus_misses,INK,1);
    rect(0,148,240,12,INK);text(8,151,"ARROWS AIM   A LOCK   B CANCEL",PAPER,1);
}
static void framing(void) {hud();flight_frame();framing_panel();}
static void focusing(void) {
    if(game_state.airborne) {hud();flight_frame();} else gameplay();
    focus_panel();
}
static void title(void) {
    scene(0); rect(0,0,240,18,INK); text(8,5,"THE BIRDWATCHER ATLAS",PAPER,1);
    rect(11,29,138,48,INK); text(19,36,"FEATHER",PAPER,2); text(19,55,"FIELD",GOLD,2);
    bird(0,183,68,0);
    rect(0,98,240,62,PAPER);
    text(12,102,"12 MAPS / 4 REGIONS / 30 BIRDS",INK,1);
    text(12,112,"WALK TO A BIRDER TO BEGIN",INK,1);
    text(12,122,"BEAT FOUR BOSS PHOTO CHALLENGES",INK,1);
    text(12,132,game_state.assist?"FREE EXPLORE ENABLED":"BUILD YOUR POCKET FIELD GUIDE",INK,1);
    rect(12,143,216,12,INK); text(39,146,"A / START - BEGIN WALK",GOLD,1);
}
#include "overworld_art.h"
static void results(void) {
    unsigned n=rules_count(game_state.seen);
    rect(0,0,240,160,INK); text(36,12,"THE WALK IS COMPLETE",PAPER,1);
    text(15,31,"FIELD",GOLD,2); text(15,49,"NOTES",PAPER,2);
    number(160,33,game_state.score,GOLD,3); text(160,59,"POINTS",MUTED,1);
    rect(15,75,210,1,MUTED);
    text(15,84,"SPECIES",PAPER,1); number(75,84,n,GOLD,1); text(87,84,"/ 9",MUTED,1);
    text(127,84,n==9?"COMPLETE GUIDE":(n>=6?"KEEN NATURALIST":"CURIOUS EXPLORER"),PAPER,1);
    for(unsigned h=0;h<3;h++) {
        int x=20+(int)h*75;
        bird((int)region_species(game_state.region,h*3),x+17,109,1);
        number(x+9,122,rules_count((game_state.seen>>(h*3))&7),GOLD,1);
        text(x+20,122,"/3",MUTED,1);
    }
    text(15,133,"DAILY STAMPS",PAPER,1);
    number(97,133,rules_count(game_state.stamps),GOLD,1);text(106,133,"/ 3",PAPER,1);
    for(unsigned d=0;d<3;d++) {
        int x=151+(int)d*22;
        unsigned earned=game_state.stamps&(1u<<d);
        rect(x,131,16,11,earned?GOLD:MUTED);
        number(x+6,133,d+1,INK,1);
    }
    rect(15,146,210,11,PAPER); text(60,148,"B MAP / START REPLAY",INK,1);
}
static void redraw(void) {
    if(game_state.phase==TITLE) title();
    else if(game_state.phase==PLAY) gameplay();
    else if(game_state.phase==FRAMING) framing();
    else if(game_state.phase==FOCUS) focusing();
    else if(game_state.phase==HAPPY) happy();
    else if(game_state.phase==JOURNAL) atlas();
    else if(game_state.phase==ACHIEVEMENTS) campaign_badges();
    else if(game_state.phase==ROUTES) route_picker();
    else if(game_state.phase==OVERWORLD || game_state.phase==NPC_DIALOG) overworld();
    else results();
    game_state.redraws++;
}
static void draw_input_change(unsigned old_phase) {
    if(old_phase==FRAMING && game_state.phase==FRAMING) {
        flight_frame();
        if(game_state.message==MSG_MISS) framing_panel();
    } else if(old_phase==FOCUS && game_state.phase==FOCUS) {
        focus_panel();
        if(game_state.airborne) flight_frame();
        if(!game_state.airborne && focus_drawn_level!=rules_focus_blur(&game_state)) focus_bird();
        game_state.redraws++;
    } else redraw();
}
void game_main(void) {
#ifndef GAME_PREVIEW
    uint32_t previous=0,scanline,input_clock=0;
    REG16(0x04000000)=0x0403; /* Mode 3, BG2 on. */
    rules_init(&game_state); redraw();
    scanline=REG16(0x04000006);
    for(;;) {
        uint32_t keys=(~REG16(0x04000130))&0xffu;
        uint32_t pressed=keys&~previous;
        unsigned old_phase=game_state.phase;
        ++input_clock;
        if(pressed && rules_input(&game_state,pressed)) {
            if((old_phase==TITLE && game_state.phase==OVERWORLD) || (game_state.phase==PLAY && (pressed&KEY_START)))
                game_state.random_state=input_clock*2654435761u+scanline;
            draw_input_change(old_phase);
        }
        previous=keys;
        uint32_t current=REG16(0x04000006),old_pos=game_state.focus_pos;
        if(current<scanline && rules_tick(&game_state,keys)) {
            if(game_state.phase==FRAMING) flight_frame();
            else if(game_state.phase==FOCUS) {
                focus_cursor(old_pos);
                if(game_state.airborne) flight_frame();
            }
            else if(game_state.phase==HAPPY) focus_bird();
            else redraw();
        }
        scanline=current;
        /* Both flight and the focus meter advance on guest VCOUNT wraps. */
    }
#endif
}
