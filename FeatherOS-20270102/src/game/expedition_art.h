/* Notebook spread, 240 by 160. The footer never shares a row with content. */
static const char *const scene_goals[]={
    "NOON TIDE / WETLAND", "CLEAN SHOT / WOODLAND",
    "WAIT FOR REEDS / GOLD", "DAWN / WETLAND",
    "TWO WETLAND BIRDS IN ONE TRIP", "IN FLIGHT / NO MISSES",
    "WAIT IN THE WOODS / NO TRAVEL", "CHANGE HABITAT / WINGS OPEN",
    "DAWN LIGHT / GOLD", "PERCHED / WOODLAND",
    "WETLAND REFLECTION / GOLD", "WAIT FOR TAKEOFF / FLYING GOLD"
};
static const char *const season_names[]={"SPRING","SUMMER","AUTUMN","WINTER"};
static const char *const skies[]={"CLEAR","WIND","RAIN","MIST"};
static const char *const actions[]={"FEED","SONG","REST","WINGS"};
static const char *const plans[]={"TWO IN WOODLAND","TWO IN WETLAND","TWO IN MEADOW","TWO DIFFERENT HABITATS"};
static void team_screen(void) {
    static const char *const skill[]={
        "CALLS OUT THE NEXT SILHOUETTE","FIRST WATCH +1","CENTRE SHOTS +1",
        "TRACK FOR 18 TICKS INSTEAD OF 24","NEW SPECIES +1","LARGE BIRDS +1",
        "NIGHT WATCH +1","SMALL BIRDS +1","TRACKED SHOTS +1",
        "COST THREE BIRDS +1","INNER CHANNEL +1","OPEN WATER +1"
    };
    unsigned i=game_state.crew_cursor,n=rules_count(game_state.squad_draft);
    rect(0,0,240,160,PAPER);rect(0,0,240,17,INK);
    text(8,5,"DECK TEAM",PAPER,1);number(200,5,n,GOLD,1);text(206,5,"/4",GOLD,1);
    for(unsigned j=0;j<12;j++) {
        int x=7+(int)(j/4)*77,y=23+(int)(j%4)*13;
        int chosen=game_state.squad_draft&(1u<<j);
        if(i==j)rect(x-2,y-2,73,11,INK);
        if(chosen)rect(x,y+1,4,4,i==j?GOLD:GREEN);
        text(x+7,y,trail_guides[j].guide,i==j?PAPER:game_state.crew&(1u<<j)?INK:NOTE,1);
    }
    rect(8,77,224,1,MUTED);map_portrait(10,81,i);
    text(55,85,trail_guides[i].province,INK,1);
    text(55,98,game_state.crew&(1u<<i)?(game_state.squad_draft&(1u<<i)?"ON DECK":"SIGNED"):"AWAITING SIGNATURE",PINE,1);
    text(10,119,skill[i],INK,1);
    text(10,134,n==4?"ENTER CONFIRM   B CANCEL":"PICK FOUR   B CANCEL",PINE,1);
    rect(0,148,240,12,INK);text_center(151,GLYPH_UD " BIRDER    A ADD OR REMOVE",PAPER,1);
}
#include "print_art.h"
/* Once a scene is stamped, use the same space to suggest a missing pose
   at this particular station. A global first-location hint could send the
   player to another province. No random draws or changes to the survey. */
static void stamped_scene(unsigned m) {
    for(unsigned slot=0;slot<9;slot++) {
        unsigned id=region_species(m,slot),seen=game_state.behavior[id];
        for(unsigned t=0;t<3;t++) {
            if(birds[id].cost==3 && t!=birds[id].preferred)continue;
            unsigned pose=species_activity(id,slot/3,t);
            if(seen&(1u<<pose))pose=FIELD_FLUTTER;
            if(seen&(1u<<pose))continue;
            text(9,121,"STAMPED / NEXT",PINE,1);
            text(106,121,habitat_names[slot/3],INK,1);
            text(194,121,time_names[t],INK,1);
            text(9,134,birds[id].name,INK,1);
            text(194,134,actions[pose],OCHRE,1);
            return;
        }
    }
    text_center(126,"STAMPED / ALL LOCAL POSES FOUND",PINE,1);
}
static void book_screen(void) {
    static const char *const pages[]={"PHOTO ALBUM","SOUND TRAILS","LOCAL GUIDES","DAILY PLAN","FLYWAY"};
    unsigned page=game_state.book_page,m=game_state.book_region;
    if(!page && game_state.photo_detail){print_detail(game_state.album_cursor);return;}
    rect(0,0,240,160,PAPER);rect(0,0,240,16,INK);
    if(!page)text(105,5,game_state.catalogue?"TAB PRINTS":"TAB ALL",GOLD,1);
    text(8,5,pages[page],WHITE,1);number(205,5,page+1,GOLD,1);text(211,5,"/5",GOLD,1);
    if(!page)album_print(game_state.album_cursor);
    if(page==1) {
        rect(8,23,224,22,game_state.trail_mode?PINE:INK);
        text_center(30,game_state.trail_mode?"A TURN TRAILS OFF":"A TURN TRAILS ON",PAPER,1);
        text_center(54,"ONE CALL LEFT / TWO CALLS RIGHT",INK,1);
        text_center(66,"FOLLOW THE ARROWS WITH SOUND OFF",NOTE,1);
        text_center(78,"FIND +2   LOCAL SCENE +5 PER TRIP",PINE,1);
        text_center(96,trail_guides[m].province,INK,1);
        text_center(109,scene_goals[m],PINE,1);
        if(game_state.trail_marks&(1u<<m))stamped_scene(m);
        else text_center(126,"WAIT IN FIND TO FILL THE BAR",NOTE,1);
    } else if(page==2) {
        unsigned f=game_state.friends[m],bit=1u<<m;
        int active=!!(game_state.request_on&bit),ready=!!(game_state.request_ready&bit);
        int done=!!(game_state.request_done&bit),found=!!(game_state.hide_found&bit);
        Color deep=district_panels[m/3],quiet=CARD_NOTE;
        rect(8,21,224,40,deep);rect(9,22,38,38,district_lights[m/3]);
        map_portrait(10,23,m);
        text(54,25,trail_guides[m].guide,WHITE,1);
        text(54,36,trail_guides[m].province,WHITE,1);
        text(54,48,trail_guides[m].role,WHITE,1);
        text(155,26,"MAIL",PAPER,1);number(198,26,rules_count(game_state.request_done),LIGHT_GOLD,1);
        text(211,26,"/12",PAPER,1);
        text(155,38,"HIDES",PAPER,1);number(198,38,rules_count(game_state.hide_found),LIGHT_GOLD,1);
        text(211,38,"/12",PAPER,1);
        static const char *const steps[]={"TALK","GIFT","MEET UP"};
        for(int k=0;k<3;k++) {
            int x=12+k*73,on=f&(1u<<k);
            bond_heart(x,67,deep,on?RGB(30,12,8):PAPER);
            text(x+12,67,steps[k],on?INK:quiet,1);
        }
        rect(8,79,224,25,INK);
        if(active) {
            unsigned slot=bond_target(m,!!(game_state.request_alt&bit));
            text(14,82,ready?"READY / RETURN TO GUIDE":"REQUEST / TAKE A PHOTO",GOLD,1);
            text(14,94,birds[region_species(m,slot)].name,WHITE,1);
        } else {
            text(14,82,done?"LETTER RECEIVED":f?"REQUEST AVAILABLE":"MEET THE GUIDE",GOLD,1);
            text(14,94,done?bond_letters[m].token:"TAB AT THE FIRST LINE FOR STORY",WHITE,1);
        }
        rect(8,107,105,11,done?deep:RGB(25,26,21));
        text(14,109,done?"ENTER LETTER":"MAIL LOCKED",done?WHITE:quiet,1);
        rect(117,107,115,11,found?deep:RGB(25,26,21));
        text(123,109,found?"TAB LOOKOUT":"HIDE NOT FOUND",found?WHITE:quiet,1);
        if(game_state.reminder && m==game_state.reminder_map) {
            unsigned id=region_species(m,game_state.reminder-1);
            text(9,123,birds[id].name,INK,1);text(200,123,time_names[birds[id].preferred],deep,1);
            text_center(135,"A CANCEL / EXPIRES AFTER THIS TIME",INK,1);
        } else if((game_state.cleared_mask&bit) && !(game_state.reward_flags&bit)) {
            text_center(123,"FINISH THE FAREWELL TALK FIRST",INK,1);
            text_center(135,"COLLECT YOUR GIFT TO EARN A HEART",deep,1);
        } else {
            text_center(123,"TAB AT A GUIDE'S FINAL TIP TO BOOK",INK,1);
            text_center(135,f==7?"FRIEND / FASTER SOUND TRAIL HINTS":"SHOOT AT THE AGREED TIME",deep,1);
        }
    } else if(page==3) {
        unsigned opts=plan_options(&game_state);
        text_center(29,"TWO PHOTOS BEFORE YOUR NEXT REST",INK,1);
        text_center(45,"EARN FOUR EXTRA POINTS",PINE,1);
        rect(10,65,220,29,INK);
        if(game_state.challenge_slot) {
            text_center(76,plans[game_state.challenge_slot-1],GOLD,1);
            unsigned goal=game_state.challenge_slot-1;
            unsigned hit=game_state.trip_hits&(goal==3?511u:(7u<<(goal*3)));
            text_center(97,game_state.challenge_done?"2/2":hit?"1/2":game_state.plan_gold?"0/2   FIRST SHOT GOLD":"0/2",INK,1);
            int away=game_state.trip_region!=game_state.region;
            text_center(109,game_state.challenge_done?"COMPLETE":away?"RETURN TO THIS STOP TO CANCEL":"A CANCEL   NO PENALTY",INK,1);
            if(game_state.trip_region<REGION_COUNT) {
                text(16,55,trail_guides[game_state.trip_region].province,INK,1);
                text(174,55,"DAY",INK,1);number(198,55,game_state.day,INK,1);
            }
        } else if(opts) {
            text_center(76,plans[game_state.wish],GOLD,1);
            if(plan_gold_only(&game_state)&(1u<<game_state.wish))text_center(97,"FIRST SHOT GOLD",INK,1);
            text_center(109,GLYPH_LR " CHOOSE   A ACCEPT",INK,1);
        } else text_center(76,game_state.journal_return==PLAY?"NO PAIR IN REACH":"OPEN DURING A LAND WATCH",PAPER,1);
        text_center(132,"PLANS RESET EACH DAY",NOTE,1);
    } else if(page==4) {
        text_center(24,"COLLECT A FLIGHT IN EACH SEASON",INK,1);
        for(unsigned j=0;j<4;j++) {
            int y=43+(int)j*14;
            text(13,y,season_names[j],INK,1);
            for(unsigned i=0;i<12;i++)rect(68+13*(int)i,y,10,7,game_state.seasonal[j]&(1u<<i)?GREEN:RGB(23,23,19));
        }
        text(14,103,"LOCAL STAMPS",INK,1);number(102,103,rules_count(game_state.trail_marks),PINE,1);
        text(115,103,"/12",NOTE,1);
        unsigned seasons=0;
        for(unsigned i=0;i<4;i++)seasons+=!!game_state.seasonal[i];
        text(146,103,"FLIGHT",INK,1);number(190,103,seasons,PINE,1);text(197,103,"/4",NOTE,1);
        int stamps=game_state.trail_marks==LAND_MASK;
        text_center(119,stamps && seasons==4?"EXHIBITION COMPLETE":stamps?"ALL LOCAL STAMPS":seasons==4?"FOUR SEASONS COMPLETE":"NEW SURVEY / NEXT SEASON",PINE,1);
        text_center(134,trail_guides[m].province,INK,1);rect(68+13*(int)m,98,10,2,GOLD);
    }
    rect(0,148,240,12,INK);text_center(151,!page?GLYPH_UD " PAGE  " GLYPH_LR " BIRD  ENTER VIEW  B ATLAS":GLYPH_UD " PAGE    " GLYPH_LR " SELECT    B ATLAS",PAPER,1);
}
