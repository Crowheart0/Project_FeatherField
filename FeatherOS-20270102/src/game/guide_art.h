/* Field notebook screens. All text fits the cartridge's bitmap alphabet. */
#include "reward.h"
unsigned guide_subject(unsigned province, unsigned reply);

static const struct {
    const char *greeting, *place, *question;
    const char *choices[2], *answers[2], *tips[2];
} local_talk[REGION_COUNT+1] = {
    {"I HEARD A REED WARBLER JUST BEFORE THE TIDE TURNED.",
     "WALK THE SEA WALL AT LOW TIDE. THE FLATS KEEP A RIBBON OF MUD.",
     "OUR GUEST OR THE MUDFLAT",
     {"MEET THE GUEST ROBIN", "SCAN THE MUDFLAT"},
     {"OUR ROBIN IS A SPECIAL GUEST, NOT A LOCAL WILD BIRD. LOOK FOR THE ORANGE BIB.", "A LITTLE EGRET PICKS THROUGH THE SLOW WATER ON YELLOW FEET."},
     {"IT OFTEN PAUSES BETWEEN HOPS. ONE GREEN SHUTTER WILL DO.", "WAIT THROUGH THE FIRST GREEN. THE NEXT GOLD SHUTTER COUNTS."}},
    {"I LEFT A POT OF TEA WARMING. THE HILL CAN WAIT FOR ONE CUP.",
     "FROST STILL HIDES BETWEEN THE TEA ROWS. THE POND IS ALREADY BRIGHT.",
     "TEA ROWS OR THE POND",
     {"AMONG THE TEA ROWS", "AT THE TEA POND"},
     {"A BLACK-THROATED TIT IS WORKING ITS WAY ALONG THIS HEDGE.", "A MANDARIN DUCK IS FOLDING ITS ORANGE SAILS IN THE SHADE."},
     {"FOLLOW ONE BRANCH AT A TIME. THE TIT DOES NOT MIND A QUIET WAIT.", "TRY THE EDGE OF THE POND AT DAWN. LOOK FOR THE BRIGHT FLANK."}},
    {"PUT YOUR EAR BESIDE THE REEDS. HEAR THAT DRY LITTLE CHATTER.",
     "THE BANK LOOKS STILL UNTIL A WHOLE ROW OF REED TIPS SHIVERS.",
     "REED CHATTER OR OPEN WATER",
     {"FOLLOW THE CHATTER", "WATCH THE CHANNEL"},
     {"THE REED PARROTBILL IS IN THERE. THAT THICK BILL SPLITS A STEM.", "THE SPOONBILL WORKS IN THE CHANNEL. WATCH ITS BILL SWEEP SIDEWAYS."},
     {"OUR BOSS LEAD IS A DUSK SHOT. NO MISSES AND THE FINAL GOLD.", "THE SPOONBILL FEEDS OUT IN THE OPEN. FRAME THE WHOLE HEAD."}},
    {"I TIED MY RAIN CAPE TO THE TULOU GATE. THE SKY FINALLY CLEARED.",
     "FROM THIS OLD WALL YOU CAN HEAR THE GROVE AND THE WATER AT ONCE.",
     "THE GROVE OR THE CREEK",
     {"CHECK THE GROVE", "WATCH THE CREEK"},
     {"THE RED-WHISKERED BULBUL SITS ON THE OUTERMOST BRANCH.", "A WHITE-THROATED KINGFISHER HAS TAKEN THE STONE BY THE CREEK."},
     {"LOOK FOR THE RED CHEEK JUST BELOW ITS LITTLE BLACK CREST.", "WAIT FOR THE WHITE BIB TO FACE THE HIDE. A CLEAN GOLD PAYS BACK ENERGY."}},
    {"THE WATERMARK ON THAT PIER WAS ABOVE MY HEAD LAST SUMMER.",
     "TODAY POYANG HAS LEFT A PATH OF LILY PADS BETWEEN OUR BOATS.",
     "LILY PADS OR THE SANDBAR",
     {"FOLLOW THE LILY PADS", "SCAN THE SANDBAR"},
     {"A JACANA STEPS ACROSS THE FLOATING LEAVES ON LONG TOES.", "THE WHITE SHAPE ON THE BAR IS A SIBERIAN CRANE."},
     {"LET IT STEP CLEAR OF THE STEMS. GOLD SHOTS GIVE YOU ENERGY.", "WE CAN WAIT UNTIL DUSK. WATCH FOR ITS RED FACE WHEN IT TURNS."}},
    {"STEP WHERE I STEP. THE RED SANDSTONE GETS SLICK AT THE BEND.",
     "THE RAPIDS RUN HIGH TODAY. PHEASANT TRACKS LEAD OFF THE PATH.",
     "PHEASANT TRACKS OR BAMBOO",
     {"FIND THE PALE TAIL", "LISTEN IN THE BAMBOO"},
     {"A SILVER PHEASANT LEFT FINE LINES IN THE DUST. OUR BOSS IS NEAR.", "THE RED-BILLED LEIOTHRIX LIKES THE LOW LEAVES BY THE STREAM."},
     {"SAVE YOUR TRIP TO THE WOODS FOR DUSK. CLEAN GOLD WINS THE SEAL.", "LOOK BELOW THE CANOPY. THE BRIGHT BILL CAN GIVE THE BIRD AWAY."}},
    {"MY BAMBOO WALKING STICK JUST LOST ITS FERRULE IN THAT MUD.",
     "FROM THIS GULLY THE RIDGE HIDES THE SOUND OF OUR FOOTSTEPS.",
     "GOLD CREST OR BAMBOO TIPS",
     {"LOOK FOR THE GOLD CREST", "CHECK THE BAMBOO TIPS"},
     {"A GOLDEN PHEASANT WAS SCRATCHING HERE. THE RED FEATHERS ARE HIS.", "THAT SMALL RUSTY CAP ABOVE THE LEAVES BELONGS TO A BLACK-THROATED TIT."},
     {"COME BACK AT DUSK FOR THE PHEASANT. STAYING IN ONE HABITAT COSTS LESS HERE.", "WAIT FOR THE TIT TO HANG FROM A BUD. MATCH TWICE AT BEST TIME FOR ENERGY."}},
    {"THE LAKE GOT ITS BLUE BACK WHEN THE MORNING CLOUD LIFTED.",
     "THE WATERLINE BELOW US HOLDS ONE KIND OF BIRD. THE PINE RIDGE HOLDS ANOTHER.",
     "THE RIDGE OR THE WATERLINE",
     {"TRY THE RIDGE", "TRY THE WATERLINE"},
     {"A SILVER PHEASANT WEARS FINE BLACK LINES ON A WHITE BACK.", "THERE IS A WHITE-THROATED KINGFISHER ON THE REED FENCE."},
     {"USE THE EVENING LIGHT. FOLLOW THE LONG TAIL WHEN IT SLIPS INTO COVER.", "LOOK ALONG THE POSTS FOR ITS RED BILL. A SECOND BEST-TIME PHOTO EARNS ENERGY."}},
    {"THE FALLS ARE LOUD TODAY. YOU WILL HAVE TO FIND OUR BIRD BY SIGHT.",
     "ON THE LIMESTONE LEDGE A LONG BARRED TAIL CAN LOOK LIKE A LOOSE ROOT.",
     "THE LEDGE OR THE FALLS",
     {"FOLLOW THE LONG TAIL", "LOOK BELOW THE FALLS"},
     {"REEVES' PHEASANT IS OUR BOSS. WAIT UNTIL THE TAIL CLEARS THE ROCK.", "A LITTLE EGRET STANDS WHERE THE WHITE SPRAY MEETS DARK STONE."},
     {"USE THE DAWN LIGHT. NO MISSES AND A FINAL GOLD SHUTTER FOR THE SEAL.", "ITS DARK BILL SHOWS UP AGAINST THE FOAM. YOU CAN WAIT FOR A BETTER FRAME."}},
    {"THOSE LONG TRACKS CROSS MY SKI MARKS AND RUN STRAIGHT TO THE WATER.",
     "HERE IN THE BIRCHES A DAILY STAMP EARNS A GUARD AGAINST A MISS.",
     "LONG TRACKS OR THE BIRCHES",
     {"FOLLOW THE LONG TRACKS", "CHECK THE BIRCHES"},
     {"A RED-CROWNED CRANE IS FEEDING WHERE A SPRING KEEPS THE WATER OPEN.", "AN AZURE-WINGED MAGPIE HAS LANDED ON THE PALE BIRCH TRUNK."},
     {"COME AT DUSK TO SEE THE RED CROWN. THE LONG NORTHERN FOLLOW WINDOW HELPS.", "TRACK THE BLUE WING AGAINST THE SNOW. A CLEAN FLIGHT SHOT EARNS A GUARD."}},
    {"I COUNT THE BIRDS TWICE UP HERE. THE LAKE REFLECTS EVERY PASSING WING.",
     "OUR LAKE MIRRORS YOUR DAILY STAMP. EACH ONE ADDS FOUR MORE POINTS.",
     "FIR NEEDLES OR THE LAKE",
     {"CHECK THE FIR NEEDLES", "SCAN THE LAKE"},
     {"A HAZEL GROUSE LEFT A LINE OF PRINTS JUST UNDER THAT FIR.", "THE RED-CROWNED CRANE IS ON THE OPEN WATER SIDE OF THE RIM."},
     {"VISIT THE WOODS AT DUSK. ITS WHITE-EDGED BIB STANDS OUT IN THE SHADE.", "WAIT UNTIL DUSK. A CLEAN AIRBORNE PHOTO WILL GUARD YOUR NEXT PENALTY."}},
    {"THE RED BEACH IS ALMOST UNDER WATER. THE FLOCK IS ABOUT TO LIFT.",
     "AT THIS LAST STOP WE COUNT THE BIRDS WHEN THEY CROSS THE REED LINE.",
     "TIDAL FLOCK OR WOODLAND EDGE",
     {"TRACK THE TIDAL FLOCK", "WALK THE WOODLAND EDGE"},
     {"THE DARK FACE AND FLAT BILL MARK OUR FINAL BOSS. THAT IS THE BLACK-FACED SPOONBILL.", "A WHITE-TAILED EAGLE WATCHES THE WET MEADOW FROM THE EDGE."},
     {"COME AT DUSK. FOR THE SEAL YOU MUST FRAME IT IN FLIGHT AND FINISH CLEAN IN GOLD.", "LOOK FOR ITS WHITE TAIL AT DUSK. RETURN TO THE SHORE FOR THE FLYING BOSS."}},
    {"A STIFF WIND RUNS OFF THE FLATS.",
     "FORTY STORMS BEHIND THIS BOAT.",
     "CHOOSE YOUR ROUTE",
     {"INNER CHANNEL", "OPEN WATER"},
     {"THE STREAKED SHEARWATERS RIDE THE WAKES. LOOK FOR THE PALE FOREHEAD.", "THE TROPICBIRDS CROSS NEAR THE ISLET. MIND THEIR STREAMERS."},
     {"MARK ONE PER WATCH. TWO WATCHES EARN MY BELL. THREE EARN SEA LEGS.", "MARK ONE PER WATCH. TWO WATCHES EARN MY BELL. THREE EARN SEA LEGS."}},
};

/* Render on word boundaries, keeping text clear of the portrait or artwork. */
static const char *notebook_lines_bounded(int x, int y, unsigned width, int bottom,
                                          const char *s, Color ink) {
    if (width>39) width=39;
    if (!width) return s;
    while (*s && y+7<=bottom) {
        char row[40];
        unsigned n=0, last_space=0;
        while (s[n] && n<width) {
            if (s[n]==' ') last_space=n;
            n++;
        }
        if (s[n] && s[n]!=' ' && last_space) n=last_space;
        for (unsigned i=0;i<n;i++) row[i]=s[i];
        row[n]=0;
        text(x,y,row,ink,1);
        y+=10; s+=n;
        while (*s==' ') s++;
    }
    return s;
}
static void notebook_lines(int x, int y, unsigned width, const char *s, Color ink) {
    notebook_lines_bounded(x,y,width,147,s,ink);
}

static void notebook_footer(const char *left, const char *right) {
    rect(0,147,240,13,INK);
    text(6,150,left,PAPER,1);
    unsigned n=0; while(right[n]) n++;
    text(234-(int)n*6,150,right,GOLD,1);
}

static unsigned guide_drawn_id,guide_drawn_step,guide_drawn_reward,guide_drawn_valid;
static unsigned guide_local_id(void) {
    /* The table has thirteen rows: twelve stations plus OLD FEN at SEA_MAP.
       A leftover sea region on a land map still speaks that land's guide. */
    unsigned id=game_state.region<REGION_COUNT?game_state.region:game_state.map_book;
    return id<=SEA_MAP?id:SEA_MAP;
}
/* Hearts count the independent talk, keepsake and meet-up milestones. Their
   outlines stay visible when empty. The station's tint also frames the page. */
static void talk_heart(int x,int y,int filled){
    Color c=filled?RGB(23,7,7):RGB(15,16,13);
    rect(x+1,y,2,1,c);rect(x+4,y,2,1,c);
    rect(x,y+1,7,2,c);rect(x+1,y+3,5,1,c);
    rect(x+2,y+4,3,1,c);pixel(x+3,y+5,c);
    if(!filled){
        rect(x+1,y+1,2,1,PAPER);rect(x+4,y+1,2,1,PAPER);
        rect(x+1,y+2,5,1,PAPER);rect(x+2,y+3,3,1,PAPER);
    }else pixel(x+1,y+1,RGB(31,21,15));
}
static void talk_choice(unsigned id,int y,int selected){
    rect(5,y-2,230,11,selected?district_panels[id/3]:RGB(26,25,20));
    if(selected){
        rect(5,y-2,2,11,GOLD);
        rect(225,y+2,5,3,district_lights[id/3]);
        rect(226,y+1,3,5,district_lights[id/3]);
    }
}
static void guide_reply_update(void) {
    unsigned id=guide_local_id();
    rect(7,109,224,35,PAPER);
    text(9,111,"YOUR REPLY",INK,1);
    rect(74,114,157,1,RGB(22,21,17));
    for (unsigned j=0;j<2;j++) {
        int y=123+(int)j*12;
        talk_choice(id,y,game_state.reply==j);
        text(13,y,local_talk[id].choices[j],game_state.reply==j?WHITE:INK,1);
    }
}
static void guide_dialog_panel(void) {
    /* The table follows the station whose map is on screen, so a leftover
       sea region can never speak the wharf boat's lines on a land map. */
    unsigned id=guide_local_id();
    unsigned step=game_state.guide_step, branch=game_state.branch;
    const TrailGuide *guide=&trail_guides[id];
    int reward=reward_due(&game_state);
    int sea_talk=guide_local_id()==SEA_MAP;
    rect(0,64,240,83,PAPER);
    rect(0,63,240,2,district_lights[id/3]);
    rect(0,65,3,82,district_inks[id/3]);
    rect(7,69,38,35,RGB(20,19,15));
    map_portrait(7,69,id);
    int name_w=(int)text_width(guide->guide,1);
    rect(49,68,name_w+8,11,district_panels[id/3]);
    text(53,70,guide->guide,WHITE,1);
    text(50,82,guide->role,NOTE,1);
    if(!sea_talk){
        unsigned bond=rules_count(game_state.friends[id]&7u);
        for(unsigned j=0;j<3;j++)talk_heart(64+name_w+(int)j*10,71,j<bond);
        if(!step){
            unsigned bit=1u<<id;
            int ready=(game_state.request_ready&bit) && !(game_state.request_done&bit);
            const char *tab=ready?"TAB DELIVER":game_state.request_on&bit?"TAB REQUEST":"TAB STORY";
            rect(138,79,94,12,ready?RGB(7,15,13):GOLD);
            text(185-(int)text_width(tab,1)/2,82,tab,ready?WHITE:INK,1);
        }
    }
    number(208,70,step+1,INK,1);text(215,70,reward?"/8":(sea_talk || crew_offer_due(&game_state)?"/7":"/6"),INK,1);
    unsigned pages=reward?8:sea_talk||crew_offer_due(&game_state)?7:6;
    for(unsigned j=0;j<pages;j++)
        rect(201-6*(int)(pages-j),72,4,3,j<=step?district_inks[id/3]:RGB(23,22,18));
    rect(49,93,184,1,RGB(23,22,18));
    if (reward) {
        if (step==7) {
            text(50,98,"A GIFT FOR YOU",RGB(17,10,5),1);
            text(50,110,reward_gift_name(id),INK,1);
            notebook_lines(50,122,30,reward_gift_note(id),NOTE);
        } else notebook_lines(50,98,30,reward_line(id,step),INK);
    } else if (sea_talk && step==6) {
        text(50,98,"THE BOAT IS READY",INK,1);
        notebook_lines(50,110,30,"A SETS THE SAIL ON THIS RUN. B LEAVES IT FOR ANOTHER NIGHT.",NOTE);
    } else if (step==6 && crew_offer_due(&game_state)) {
        text(50,98,"JOIN THE SEA CREW?",INK,1);
        notebook_lines(50,110,30,"SAY THE WORD AND I WILL SIGN ON FOR THE PELAGIC RUN.",NOTE);
        text(50,132,"A SIGN UP    B SURVEY ONLY",RGB(17,10,5),1);
    } else if (sea_talk && step==2) {
        /* The boatman's briefing keeps its reply rows below one short line,
           so the prompt never runs under the choices. */
        text(50,98,local_talk[id].question,INK,1);
        for (unsigned j=0;j<2;j++) {
            int y=112+(int)j*12;
            talk_choice(id,y,game_state.reply==j);
            Color row=game_state.reply==j?WHITE:INK;
            text(13,y,local_talk[id].choices[j],row,1);
            text(130,y,j?"9 SPECIES":"5 SPECIES",row,1);
        }
        unsigned mask=game_state.reply?511u:((1u<<0)|(1u<<1)|(1u<<5)|(1u<<6)|(1u<<8));
        text(13,138,game_state.reply?"TROPICBIRDS / BOOBIES":"SHEARWATERS / PETRELS",INK,1);
        text(172,138,"NEW",INK,1);number(200,138,rules_count(mask&~game_state.region_seen[SEA_MAP]),PINE,1);
    } else if (step==2) {
        text(50,98,local_talk[id].question,INK,1);
        guide_reply_update();
    } else if (sea_talk && step==5) {
        text(50,98,game_state.reply?"OPEN WATER":"INNER CHANNEL",INK,1);
        if(game_state.reply && game_state.outer_runs>=2) {
            text(50,111,"TAB PICK FIRST PASS",PINE,1);
            text(9,127,game_state.seabird_goal?birds[game_state.seabird_goal].name:"RANDOM / NO TARGET",INK,1);
        } else {
            text(50,111,game_state.reply?"PAN WITH BIRD FOR TRACK +6":"ONE MARK PER WATCH",PINE,1);
            text(50,124,"2 FOR BELL   3 FOR SEA LEGS",INK,1);
        }
    } else if (step==5) {
        unsigned lead=guide_lead(&game_state,guide_subject(id,branch));
        text(50,98,lead<9?"LET'S WATCH FOR":"NO MORE LEADS",INK,1);
        if(lead<9)text(8,115,birds[region_species(id,lead)].name,INK,1);
        text(8,131,lead<9?"A FIELD  TAB BOOK":"A CONTINUE",NOTE,1);
        if(lead<9)text(124,131,time_names[birds[region_species(id,lead)].preferred],PINE,1);
    } else {
        const char *line1=step==0?local_talk[id].greeting:
                         step==1?local_talk[id].place:
                         step==3?local_talk[id].answers[branch]:local_talk[id].tips[branch];
        notebook_lines(50,98,30,line1,INK);
    }
    notebook_footer(reward?(step==7?"A ACCEPT  B LEAVE":"A NEXT  B LEAVE")
                           :(sea_talk&&step==6?"A SET SAIL  B STAY"
                             :step==6?"A SIGN UP  B SURVEY ONLY"
                             :(step==2?(sea_talk?GLYPH_LR " PICK  A REPLY":GLYPH_UD " PICK  A REPLY"):"A NEXT  B BACK")),
                    reward?"ENTER SKIP":(sea_talk?"ENTER SAILS":"ENTER SURVEY"));
    guide_drawn_id=id;
    guide_drawn_step=step;
    guide_drawn_reward=reward;
    guide_drawn_valid=1;
}
static void guide_screen(void) {
    overworld();
    guide_dialog_panel();
}
/* Only a reply toggle on an already visible choice page can keep its body.
   Entering step 2 must erase the previous line and update the expression. */
static void guide_page_update(void) {
    unsigned id=guide_local_id();
    if (!guide_drawn_valid || guide_drawn_id!=id) {guide_screen();return;}
    /* One full repaint per step: the reply rows used to be patched in place,
       which left the previous page's words under the two choices. */
    guide_dialog_panel();
}

/* OLD FEN keeps the crossing. His own face, his own words, his own bell. */
static void __attribute__((unused)) wharf_boatman(int x,int y) {
    Color coat=RGB(9,14,18),skin=RGB(24,19,14),cap=RGB(11,12,14),ink=RGB(4,6,7);
    rect(x+3,y+9,10,9,coat);                 /* oilskin coat */
    rect(x+5,y+3,6,6,skin);                  /* face */
    rect(x+3,y+1,10,3,cap);                  /* sou'wester */
    rect(x+2,y+3,12,1,ink);
    rect(x+6,y+5,1,1,ink);rect(x+9,y+5,1,1,ink);
    rect(x+6,y+7,4,1,RGB(18,12,9));          /* weathered mouth */
    rect(x+1,y+11,2,4,coat);rect(x+13,y+11,2,4,coat);
}
/* The Nanhui wharf shows the signed roster; four names weigh anchor. */
static void sea_port_screen(void) {
    unsigned count=rules_count(game_state.crew);
    unsigned pages=(count+SEA_CREW-1)>>2;if(!pages)pages=1;
    unsigned page=game_state.crew_cursor>>2;if(page>=pages)page=0;
    unsigned base=page*SEA_CREW;
    unsigned book=game_state.map_book<REGION_COUNT?game_state.map_book:0;
    const char *port=trail_guides[book].province;
    rect(0,0,240,160,PAPER);
    rect(0,0,240,22,INK);
    text(8,7,port,WHITE,1);
    unsigned pl=8;for(const char *q=port;*q;q++)pl+=6;
    text((int)pl,7," WHARF",WHITE,1);
    text(146,7,"SEA VOYAGE",GOLD,1);
    rect(8,30,224,1,RGB(22,22,17));
    text(8,40,"CREW ROSTER",INK,1);
    text(88,40,"SIGNED",NOTE,1);
    number(134,40,count,INK,1);
    text(148,40,"/12",INK,1);
    if(pages>1){text(180,40,GLYPH_LR "PAGE",NOTE,1);}
    for (unsigned i=0;i<SEA_CREW;i++) {
        int y=52+(int)i*17;
        rect(12,y,216,15,i&1?RGB(25,25,20):RGB(28,27,22));
        unsigned member=REGION_COUNT,index=0;
        for (unsigned m=0;m<REGION_COUNT;m++) {
            if (!(game_state.crew&(1u<<m))) continue;
            if (index==base+i) { member=m; break; }
            index++;
        }
        number(20,y+3,base+i+1,INK,1);
        if (member<REGION_COUNT) {
            text(34,y+3,trail_guides[member].guide,INK,1);
            text(92,y+3,trail_guides[member].role,CARD_BROWN,1);
        } else text(34,y+3,"AWAITING A BIRDER",CARD_NOTE,1);
    }
    rect(12,124,216,18,INK);
    if (count>=SEA_CREW)
        text(24,129,"A SET SAIL    TAB PICK TEAM",GOLD,1);
    else if (game_state.assist)
        text(24,129,"A SET SAIL - NO CREW NEEDED",GOLD,1);
    else text(24,129,"NEED FOUR BIRDERS TO SET SAIL",PAPER,1);
    rect(0,148,240,12,INK);
    text(7,151,"A OK",PAPER,1);text(45,151,"B BACK",PAPER,1);
    if(pages>1){
        text(84,151,GLYPH_LR " PAGE",GOLD,1);
        text(136,151,"GIFTS SIGN CREW",PAPER,1);
    } else text(112,151,"GIFTS SIGN A CREW",PAPER,1);
}

static const char *const wardrobe_labels[]={"GENDER","HAIR","HAT","SHIRT","PANTS"};
static const char *const wardrobe_names[][5]={
    {"MAN","WOMAN",0,0,0},{"CROP","BOB","BRAID",0,0},
    {"FIELD CAP","SUN HAT","WOOL CAP",0,0},
    {"TEAL","PLUM","MOSS","HONEY","REED"},{"SLATE","SAND","PINE","BERRY",0}
};
static unsigned wardrobe_prev_row, wardrobe_prev_choice[7];
static unsigned wardrobe_valid;
static unsigned wardrobe_rows(void) {
    unsigned rows=5;
    if (reward_pin_count(&game_state)>1) rows++;
    if (reward_filter_count(&game_state)>1) rows++;
    return rows;
}
static const char *wardrobe_row_label(unsigned i) {
    if (i<5) return wardrobe_labels[i];
    return i==5 && reward_pin_count(&game_state)>1?"PIN":"LENS";
}
static const char *wardrobe_row_value(unsigned i) {
    unsigned choices[]={game_state.gender,game_state.hair,game_state.hat,
                        game_state.shirt,game_state.pants};
    if (i<5) return wardrobe_names[i][choices[i]];
    if (i==5 && reward_pin_count(&game_state)>1) return reward_pin_name(game_state.pin);
    return reward_filter_name(game_state.filter);
}
static void wardrobe_row(unsigned i) {
    int tight=wardrobe_rows()>5;
    int y=tight?26+17*(int)i:28+23*(int)i;
    int active=i==game_state.wardrobe_row;
    rect(100,y,133,tight?17:21,active?BUTTON:RGB(27,27,22));
    text(105,y+(tight?1:2),wardrobe_row_label(i),active?LIGHT_GOLD:CARD_NOTE,1);
    text(105,y+(tight?9:12),wardrobe_row_value(i),active?WHITE:INK,1);
    if (active) text(209,y+(tight?8:11),"< >",LIGHT_GOLD,1);
}
static void wardrobe_mirror(void) {
    Color wall=RGB(24,25,19);
    /* Enlarge the very same map sprite for the fitting mirror. Stage the
       sprite in the mirror corner, read it, and erase the staging at once
       so no frame can catch the raw sprite and flash. */
    Color thumbnail[19*21];
    rect(6,33,19,21,wall);
    map_character(15,50,-1,0,0);
    for (unsigned y=0;y<21;y++) for (unsigned x=0;x<19;x++)
        thumbnail[y*19+x]=VRAM[(33+y)*240+6+x];
    rect(6,33,19,21,wall); /* instant erase before anything else draws */
    rect(6,31,88,103,RGB(17,18,12));rect(8,33,84,98,wall);
    rect(11,36,78,1,RGB(30,29,24));rect(11,37,1,86,RGB(30,29,24));
    for (unsigned y=0;y<21;y++) for (unsigned x=0;x<19;x++) {
        Color c=thumbnail[y*19+x];
        if (c!=wall) rect(21+3*(int)x,48+3*(int)y,3,3,c);
    }
    text(25,118,"FIELD KIT",INK,1);
}
static void wardrobe_screen(void) {
    Color paper=RGB(30,29,24);
    rect(0,0,240,160,paper);rect(0,0,240,24,INK);
    text(8,8,"FIELD OUTFITTER",WHITE,1);
    text(154,8,"TRAIL PORTRAIT",GOLD,1);
    wardrobe_mirror();
    for (unsigned i=0;i<wardrobe_rows();i++) wardrobe_row(i);
    notebook_footer(GLYPH_UD " ROW  " GLYPH_LR " PICK","A / ENTER WEAR");
    wardrobe_prev_row=game_state.wardrobe_row;
    wardrobe_valid=1;
    unsigned choices[]={game_state.gender,game_state.hair,game_state.hat,
                        game_state.shirt,game_state.pants,
                        game_state.pin,game_state.filter};
    for (unsigned i=0;i<7;i++) wardrobe_prev_choice[i]=choices[i];
}
/* Left/right and up/down repaint only the touched rows and, when the sprite
   itself changes, the fitting mirror. The full cream repaint on every press
   made the outfitter flash and strain the eyes. */
static void wardrobe_update(void) {
    if (!wardrobe_valid) { wardrobe_screen(); return; }
    unsigned choices[]={game_state.gender,game_state.hair,game_state.hat,
                        game_state.shirt,game_state.pants,
                        game_state.pin,game_state.filter};
    int outfit_changed=0;
    for (unsigned i=0;i<6;i++) if (wardrobe_prev_choice[i]!=choices[i]) outfit_changed=1;
    if (game_state.wardrobe_row!=wardrobe_prev_row) {
        wardrobe_row(wardrobe_prev_row);
        wardrobe_row(game_state.wardrobe_row);
    } else wardrobe_row(game_state.wardrobe_row);
    if (outfit_changed) wardrobe_mirror();
    wardrobe_prev_row=game_state.wardrobe_row;
    for (unsigned i=0;i<7;i++) wardrobe_prev_choice[i]=choices[i];
}

static void tutorial_figure(unsigned page) {
    Color dark=RGB(8,15,15),light=RGB(25,26,20);
    int x=12,y=48;
    rect(x,y,64,65,RGB(21,24,19));
    rect(x+1,y+1,62,63,light);
    if (page==0) {
        rect(x+4,y+39,24,4,RGB(22,18,12));
        rect(x+24,y+23,4,20,RGB(22,18,12));
        rect(x+27,y+23,32,4,RGB(22,18,12));
        map_character(x+15,y+39,-1,2,0);map_character(x+47,y+23,0,0,0);
        map_mark(x+52,y+5,1,0);
    } else if (page==1) {
        bird(0,x+30,y+28,1);
        for (int j=0;j<3;j++) {
            rect(x+10+j*16,y+45,11,6,dark);
            rect(x+12+j*16,y+47,7,2,j?RGB(22,22,16):GOLD);
        }
    } else if (page==2) {
        bird(4,x+31,y+30,1);
        for (int j=0;j<2;j++) for (int k=0;k<2;k++) {
            int corner_x=x+13+34*j,corner_y=y+16+27*k;
            rect(corner_x-(j?6:0),corner_y,7,2,GREEN);
            rect(corner_x,corner_y-(k?6:0),2,7,GREEN);
        }
    } else if (page==3) {
        bird(7,x+31,y+27,1);
        rect(x+6,y+45,52,8,dark);rect(x+31,y+46,15,6,GREEN);
        rect(x+37,y+46,4,6,GOLD);rect(x+37,y+42,2,3,dark);
    } else if (page==4) {
        for (int j=0;j<3;j++) {
            for (int k=0;k<3;k++) rect(x+9+k*15,y+13+j*12,10,7,j==2?RGB(19,20,16):GOLD);
        }
        text(x+13,y+51,"ENERGY",CARD_NOTE,1);
    } else {
        rect(x+9,y+10,46,39,dark);rect(x+11,y+12,20,34,PAPER);
        rect(x+33,y+12,20,34,PAPER);bird(0,x+21,y+23,1);
        rect(x+37,y+17,12,2,GOLD);rect(x+37,y+22,10,1,MUTED);
        rect(x+37,y+27,12,1,MUTED);rect(x+37,y+32,8,1,MUTED);
        text(x+15,y+53,"ATLAS",CARD_NOTE,1);
    }
}
/* Use a stable page instead of repeatedly darkening the previous frame
   during keyboard navigation. Slot requests keep their corresponding page. */
static void slot_description(unsigned v,int y,int active) {
    unsigned region=(v>>8)&255u,day=(v>>16)&15u,score=(v>>20)&2047u;
    Color ink=active?WHITE:INK;
    text(52,y,region<REGION_COUNT?trail_guides[region].province:"AT SEA",active?LIGHT_GOLD:INK,1);
    if(region==SEA_MAP) {
        if(day>=1 && day<=3){number(144,y,day,ink,1);text(150,y,"/3",ink,1);}
        else text(144,y,day==15?"DONE":"DECK",ink,1);
    } else if(!day) {
        text(144,y,"MAP",ink,1);
        return; /* No active day or points at the displayed station. */
    } else {text(144,y,"D",ink,1);number(152,y,day,ink,1);}
    number(180,y,score,ink,1);
}
static void pause_screen(void) {
    static const char *const rows_main[]={"RESUME","SAVE GAME","LOAD GAME","OUTFIT","KEEPSAKES","MUSIC","SOUND","QUIT TO TITLE"};
    unsigned screen=game_state.menu_screen;
    if(screen==MENU_QUIT) {
        rect(0,0,240,160,INK);rect(12,22,216,110,PAPER);rect(12,22,216,3,GOLD);
        text_center(38,"RETURN TO TITLE?",INK,1);
        if(game_state.pause_return!=TITLE && game_state.pause_return!=ABOUT)
            text_center(60,"A   SAVE AND QUIT",PINE,1);
        text_center(80,"B / ESC   KEEP PLAYING",INK,1);
        text_center(108,"ENTER   DISCARD CHANGES",RGB(19,6,4),1);
        return;
    }
    if(screen==MENU_IMPORT || screen==MENU_REPLACE || screen==MENU_IMPORTED) {
        int done=screen==MENU_IMPORTED, replace=screen==MENU_REPLACE;
        rect(0,0,240,160,INK);rect(12,22,216,110,PAPER);
        rect(12,22,216,3,GOLD);
        text(24,37,done?"JOURNAL IMPORTED":replace?"REPLACE THIS SLOT?":"IMPORT OLD JOURNAL?",INK,1);
        if(done) {
            text(24,58,"YOUR MAP AND ATLAS ARE READY.",INK,1);
            text(24,72,"THE OLD FILE IS UNCHANGED.",INK,1);
            text(24,86,"SAVE TO A FREE SLOT TO KEEP IT.",PINE,1);
        } else if(replace && (game_state.save_slots[game_state.menu_row]>>31)) {
            unsigned summary=game_state.save_slots[game_state.menu_row];
            int map_only=((summary>>8)&255u)<REGION_COUNT && !((summary>>16)&15u);
            text(23,55,"SLOT",NOTE,1);number(52,55,game_state.menu_row+1,INK,1);
            if(!map_only) {
                text(145,55,"DAY",NOTE,1);text(180,55,"PTS",NOTE,1);
                text(24,83,"TRIP SPECIES",NOTE,1);number(109,83,summary&255u,INK,1);
            } else text(24,83,"NO ACTIVE SURVEY AT THIS STOP",INK,1);
            slot_description(summary,69,0);
            text(24,95,"OLD PROGRESS WILL BE LOST.",RGB(19,6,4),1);
        } else if(replace) {
            text(24,58,"THIS SLOT HAS OLD OR DAMAGED",INK,1);
            text(24,72,"DATA. KEEP A BACKUP FIRST.",INK,1);
            text(24,86,"PICK AN EMPTY SLOT IF UNSURE.",PINE,1);
        } else {
            text(24,58,"KEEP COLLECTIONS AND UNLOCKS.",INK,1);
            text(24,72,"RETURN TO THE MAP. UNSAVED",INK,1);
            text(24,86,"TRIP PROGRESS WILL BE LOST.",INK,1);
        }
        rect(24,104,192,17,INK);
        text(32,109,done?"A  BACK TO MAP":replace?"ENTER REPLACE    B CANCEL":"A IMPORT       B CANCEL",WHITE,1);
        return;
    }
    unsigned shown=screen==3||screen==5?0:(screen==4||screen==7?2:screen==6?1:screen);
    rect(0,0,240,160,PAPER);rect(0,0,240,22,INK);
    if (shown==0) text(15,7,game_state.save_result==1?"SAVE FAILED - STILL PLAYING":"PAUSED",WHITE,1);
    else text(15,7,shown==1?(game_state.quit_after_save?"SAVE AND QUIT":"SAVE GAME"):"LOAD GAME",WHITE,1);
    unsigned rows=shown==0?8:SAVE_SLOTS;
    for (unsigned i=0;i<rows;i++) {
        int y=26+(int)i*14;
        int active=i==game_state.menu_row;
        rect(12,y,216,13,active?BUTTON:RGB(26,26,21));
        if (shown==0) {
            int locked=i==1 && (game_state.pause_return==TITLE || game_state.pause_return==ABOUT);
            text(22,y+3,locked?"SAVE LOCKED":rows_main[i],active?(locked?SOFT_WHITE:WHITE):(locked?CARD_NOTE:INK),1);
            if (i>=5 && i<=6) {
                int on=!(game_state.audio_off&(i==5?1u:2u));
                int w=(on?2:3)*6;
                text(226-w,y+3,on?"ON":"OFF",active?(on?LIGHT_GOLD:SOFT_WHITE):(on?CARD_GREEN:CARD_NOTE),1);
            }
            if (i==4) {
                unsigned count=gift_slot_count(&game_state);
                unsigned slots=REGION_COUNT+2;
                int width=(count<10?6:12)+6+(slots<10?6:12), x=226-width;
                Color ink=active?LIGHT_GOLD:INK;
                number(x,y+5,count,ink,1); x+=count<10?6:12;
                text(x,y+5,"/",ink,1);     x+=6;
                number(x,y+5,slots,ink,1);
            }
        }
        else {
            number(34,y+4,i+1,active?WHITE:INK,1);
            unsigned v=game_state.save_slots[i];
            if (v>>31) {
                slot_description(v,y+4,active);
            } else {
                const char *note=v==SLOT_V2?"IMPORT V2 JOURNAL":v==SLOT_PREVIOUS?"IMPORT OLD JOURNAL":
                                 v==SLOT_DAMAGED?"DAMAGED":v==SLOT_FOREIGN?"OTHER VERSION":"EMPTY";
                text(52,y+4,note,active?WHITE:INK,1);
            }
        }
        if (active) { rect(12,y,3,13,GOLD); }
    }
    if(shown==2 && game_state.save_result==1)text(16,102,"CANNOT LOAD THIS SLOT",INK,1);
    notebook_footer(GLYPH_UD " PICK  A OPEN","B / ESC BACK");
}
static void tutorial_screen(void) {
    static const char *const titles[]={
        "WALK AND TALK","CHOOSE A BIRD","FRAME A FLYER",
        "TIME THE SHUTTER","PLAN THREE DAYS","YOUR FIELD RECORDS"
    };
    static const char *const notes[]={
        "WALK WITH " GLYPH_ALL ". A TALKS TO A GUIDE OR APPROACHES A WILD BIRD AT A PERCH. Z ALSO WORKS FOR A. X ALSO WORKS FOR B.",
        "LEFT/RIGHT CHANGES HABITAT. UP/DOWN PICKS A BIRD. A RAISES THE GLASSES. FOLLOW THE CALL OR ACTIVITY CUE AND PAN WITH " GLYPH_ALL ".",
        "HALF YOUR BIRDS TAKE FLIGHT. HOLD " GLYPH_ALL " TO CENTER THE BIRD. PRESS A WHEN THE FRAME IS GREEN.",
        "A FOR FOCUS. ENTER FOR BURST IN FIND: SKIP TRACK FOR 1 ENERGY. GREEN MAY SHRINK. BOSSES NEED CLEAN GOLD. LIAONING NEEDS FLIGHT.",
        "NINE ENERGY A DAY. B RESTS OR CANCELS. GOLD NAME: NEW TO ATLAS. GOLD DOT: SEEN HERE. SITE KEEPS ALL TRIPS. WALK TO THE SIGN AFTER CLEARING.",
        "TAB ATLAS. ENTER GIFTS. UP ALBUM. ENTER SCORES. LEFT/RIGHT FOR POSES. A PINS A PRINT. ON MAP B ROUTES AND ENTER BADGES."
    };
    unsigned page=game_state.tutorial_page;
    rect(0,0,240,160,PAPER);rect(0,0,240,22,INK);
    text(8,7,"BIRDER'S HANDBOOK",WHITE,1);
    number(203,7,page+1,GOLD,1);text(211,7,"/6",PAPER,1);
    text(8,29,titles[page],INK,1);rect(8,40,224,1,RGB(22,22,17));
    tutorial_figure(page);
    notebook_lines(84,48,25,notes[page],INK);
    for (unsigned j=0;j<6;j++) rect(10+j*9,129,7,3,j<=page?GREEN:RGB(22,23,18));
    text(84,127,page==5?"A TO START WALKING":"LEFT BACK / RIGHT NEXT",NOTE,1);
    notebook_footer(page==5?"A FINISH":"A NEXT PAGE",page?"ENTER SKIP":"B / ENTER LEAVE");
}
