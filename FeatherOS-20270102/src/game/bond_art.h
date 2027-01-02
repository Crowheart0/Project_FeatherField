/* A local commission is a conversation, not a second survey tally.
   Talk, the normal parting gift and a kept appointment open the three
   lines of the keepsake letter. Only the selected bird changes the reply. */
typedef struct {
    const char *title,*opening,*answer[2],*token,*letter[3];
} BondLetter;
static const BondLetter bond_letters[REGION_COUNT]={
    {"A BLANK PAGE",
     "ONE PAGE IN DAD'S TIDE BOOK IS BLANK. IT WAS MY FIRST DAY HERE. WHAT DID WE SEE IN THE MUD?",
     {"THESE YELLOW FEET! I FOLLOWED THEIR PRINTS. DAD HAD TO CARRY BOTH MY BOOTS HOME.",
      "THAT YELLOW BILL TIP! DAD LET ME PUT A DOT OF PAINT ON EACH DUCK IN HIS SKETCH."},
     "TIDE RULER",{"DAD CUT THE NOTCHES HIMSELF.","HE MARKED MY HEIGHT ON THE BACK.","I SAVED THIS PAGE FOR YOUR PRINT."}},
    {"TWO TEACUPS",
     "GRAN TAUGHT ME A WHISTLE FOR THE TEA ROWS. SOMETHING STILL ANSWERS. CAN YOU FIND MY TEA GUEST?",
     {"A TIT! THAT LITTLE CAP BOBS EVERY TIME I WHISTLE. GRAN CALLED IT A BOW.",
      "BLUE WINGS! NO WONDER THE SKY SEEMED TO MOVE BETWEEN THE ROWS."},
     "TEA STRAINER",{"I STILL SET OUT TWO CUPS.","ONE USED TO GO COLD BY NOON.","FROM NOW ON THE SECOND IS YOURS."}},
    {"SOUND MAP",
     "MY EYES MISS THINGS NOW. I DREW A MAP OF THE MARSH BY EAR. I NEED A PICTURE FOR THE KEY.",
     {"SEE THE SWEEP OF THAT BILL? I DREW THE SAME CURVE WHERE I HEARD THE WATER SWISH.",
      "SO THAT RATTLE WAS A MAGPIE. I HAD MARKED IT AS A LOOSE PLANK ON THE BRIDGE."},
     "REED PEN",{"I CUT A WIDER NIB THIS YEAR.","MY DOTS LOOK LIKE BIRDS NOW.","TAKE MY LEFT ARM. LEAD THE WALK."}},
    {"WALL MUSIC",
     "WE USED TO SING FROM THE OLD GATE. NOW A BIRD TAKES THE HIGH PART. WHO SHOULD GET THE CREDIT?",
     {"A RED BILL BY THE CREEK! THAT SHARP CALL CARRIES ALL THE WAY UP TO THE ROOF.",
      "THE BULBUL IN THE GROVE! I HAVE BEEN SINGING ITS PART AN OCTAVE TOO LOW."},
     "CLAY FLUTE",{"MY SISTER MADE THIS FROM RED CLAY.","SHE SENT ME THE OTHER HALF TODAY.","COME PLAY THE LOW PART WITH ME."}},
    {"WATERMARK",
     "THE OLD PIER IS COMING DOWN. I WANT ONE LAST PRINT OF THE WATER BESIDE IT FOR OUR FERRYMAN.",
     {"THOSE TOES SPAN TWO LEAVES. HE USED TO CROSS TWO PLANKS AT A TIME TOO.",
      "THE DUCK LEFT A WAKE LIKE HIS FERRY. FOR A MOMENT I COULD HEAR THE ENGINE."},
     "PIER PEG",{"HE WORE A GROOVE IN THIS PEG.","WE PUT A BENCH ON THE OLD BANK.","HE SITS THERE WITH YOUR PICTURE."}},
    {"SECOND LENS",
     "I GROUND A LENS LIKE MY FATHER'S. I CAN SEE THE WHOLE GORGE. SHOW ME ONE DETAIL I MISSED.",
     {"THAT BILL IS RED TO THE TIP. MY LENS LEFT A WHITE HALO. ONE MORE TURN ON THE STONE!",
      "THAT FORK IN THE TAIL IS SO SLIM. I HAD POLISHED UNTIL THE TWO TIPS BLURRED TOGETHER."},
     "LENS CLOTH",{"DAD LEFT ME A BOX OF BAD LENSES.","I THOUGHT I HAD TO FIX THEM ALL.","HE KEPT HIS FIRST TRIES TOO."}},
    {"LOST TUNE",
     "I FIXED A RADIO WITH BAMBOO GLUE. THE CASE NEEDS A NEW COVER. WHICH BIRD WOULD YOU PUT ON IT?",
     {"THAT CREST CATCHES THE LIGHT LIKE THE OLD BRASS DIAL. I CAN ALMOST HEAR IT TURN.",
      "THE TIT IS JUST THE SIZE OF THE VOLUME KNOB. I WILL GIVE IT A LITTLE PERCH."},
     "BRASS DIAL",{"A STRANGER LEFT THE RADIO HERE.","I FOUND A NAME UNDER THE DIAL.","WE WROTE. IT WAS A GIFT ALL ALONG."}},
    {"THE MARGIN",
     "I HAVE COUNTED EVERY BIRD TWICE. THE LEDGER STILL FEELS EMPTY. WHAT WOULD YOU PUT IN THE MARGIN?",
     {"I COULD COUNT THE LINES ON THAT SILVER BACK ALL DAY. I THINK I WILL JUST LOOK.",
      "A BRIGHT BILL LIKE A TINY RED PENCIL. I DREW A LINE RIGHT THROUGH MY TOTAL."},
     "RED PENCIL",{"THIS PAGE HAS NO NUMBERS.","I WROTE DOWN THE SMELL OF PINE.","THEN THE SOUND OF YOUR LAUGH."}},
    {"QUIET POST",
     "MY BROTHER ASKS HOW LOUD THE FALLS ARE. I WANT TO SHOW HIM THE QUIET PART INSTEAD.",
     {"THAT PATCH OF WHITE IN THE SPRAY HAS FEET! HE WILL HAVE TO SIT STILL TO FIND THEM.",
      "I CAN SEE THE COLOR OF EACH FEATHER. I HAD FORGOTTEN HOW STILL THE BANK CAN BE."},
     "SLATE TILE",{"WE SKIPPED THESE AS CHILDREN.","HE SENT BACK A SKETCH OF A BIRD.","HE DREW A BENCH FOR THREE."}},
    {"FIRST THAW",
     "THE CHILDREN AT THE RANGER POST THINK WINTER LASTS FOREVER. FIND A FLASH OF COLOR IN THE SNOW.",
     {"ONE RED CROWN. JUST ENOUGH FOR A LITTLE SUN ABOVE THE CALENDAR IN THEIR CLASSROOM.",
      "A BLUE WING BETWEEN TWO BIRCHES. THE CHILDREN WANT TO PAINT THE WHOLE CEILING THAT COLOR."},
     "BIRCH STAR",{"THE CHILDREN CUT A STAR FOR YOU.","THEY LEFT ONE POINT UNPAINTED.","BRING A COLOR FROM YOUR NEXT TRIP."}},
    {"DOUBLE TAKE",
     "I DREW TWO BIRDS BY THE CRATER. ONE WAS A REFLECTION. I NEED A MODEL THAT WILL SIT ON PAPER.",
     {"THAT BIB HAS A WHITE EDGE. AROUND HERE EVEN THE GROUSE WEAR A LITTLE RIM OF SNOW.",
      "I DREW THE YELLOW BILL TIP FIRST. THIS TIME I LEFT THE WATER BLANK."},
     "FOLDED MAP",{"I FOLDED THE LAKE IN HALF.","THE TWO SHORES FIT PERFECTLY.","YOUR TRAIL MEETS MINE AT THE FOLD."}},
    {"LAST SHIFT",
     "FORTY MIGRATIONS AT THIS POST. MY NEW PARTNER STARTS TOMORROW. WHICH SHAPE SHOULD I TEACH FIRST?",
     {"THE FLAT BILL! EVEN AT DUSK I CAN PICK IT OUT. I WILL LET THE NEW KEEPER CALL THE FIRST ONE.",
      "THAT FORKED TAIL HANGS OVER THE REED LINE LIKE A SIGNPOST. EVEN I LOOK UP WHEN IT PASSES."},
     "POST KEY",{"I HANDED OVER THE COUNT TODAY.","I KEPT MY OLD PAIR OF BOOTS.","SAVE ME A PLACE ON THE BOAT."}}
};

/* The little panorama is drawn in-place. Never borrow the album's pixels
   or cache portraits in work RAM: the page only changes on input. */
static void bond_heart(int x,int y,Color edge,Color fill_color) {
    static const uint8_t heart[]={54,127,127,127,62,28,8};
    static const uint8_t center[]={0,54,62,62,28,8,0};
    for(int row=0;row<7;row++)for(int u=0;u<7;u++) {
        unsigned mask=1u<<u;
        if(heart[row]&mask)pixel(x+u,y+row,(center[row]&mask)?fill_color:edge);
    }
}
static void bond_header(unsigned m,unsigned hearts,unsigned id,int happy) {
    const TrailGuide *person=&trail_guides[m];
    static const Color sky[]={RGB(23,24,22),RGB(24,26,19),RGB(28,22,21),RGB(18,24,28)};
    static const Color far[]={RGB(13,19,18),RGB(16,21,13),RGB(20,17,21),RGB(13,19,24)};
    unsigned d=m/3;
    Color shore=district_inks[d],light=district_lights[d];
    rect(0,0,240,47,INK);
    rect(151,0,89,43,sky[d]);rect(151,16,89,21,light);
    /* Stepped sun, haze, far ridge, glints and foreground reeds. */
    rect(168,6,10,16,WHITE);rect(165,9,16,10,WHITE);
    rect(159,12,12,1,light);rect(202,7,18,1,light);rect(213,8,12,1,light);
    for(int i=0;i<30;i++) {
        int delta=((i*3+7*(int)m)&31)-16;
        int y=16+(delta<0?-delta:delta)/2;
        rect(150+i*3,y,3,30-y,far[d]);
    }
    rect(150,30,90,13,far[d]);
    for(int j=0;j<3;j++) {
        rect(164+3*j,30+3*j,12-3*j,1,light);
        rect(180+2*j,32+3*j,5,1,sky[d]);
        int x=153+4*j;
        line(x,41,x+2,23+j*5,shore);
        rect(x+1,21+j*5,2,4,shore);
    }
    rect(187,37,53,6,shore);rect(180,40,7,3,shore);
    for(int j=0;j<5;j++) {
        int x=235-j*3;
        line(x,38,x+3,18+j*4,shore);
        line(x,36,x-2,27+j*2,shore);
        rect(149-j,8*j,3,10,INK);
    }
    rect(148,40,92,7,INK);
    bird((int)id,207,25,1);
    rect(0,46,240,2,light);
    rect(8,6,38,35,light);
    map_portrait(9,7,m);
    if(happy) {
        line(24,29,26,31,INK);rect(26,31,3,1,INK);line(29,31,31,29,INK);
        rect(18,27,4,1,RGB(29,14,12));rect(33,27,4,1,RGB(29,14,12));
    }
    text(54,7,person->guide,WHITE,2);
    for(unsigned j=0;j<3;j++)bond_heart(101+12*(int)j,10,
        j<hearts?RGB(31,22,17):MUTED,j<hearts?RGB(30,11,9):INK);
    text(54,25,person->role,light,1);
    text(54,35,person->province,RGB(21,24,22),1);
}
static void bond_heading(const char *title,const char *chip,Color tag) {
    text(10,55,title,INK,2);
    int x=230-(int)text_width(chip,1);
    rect(x-4,55,238-x,13,tag);
    text(x,58,chip,WHITE,1);
}
static void bond_actions(const char *action,unsigned page) {
    rect(0,142,240,18,INK);
    rect(7,145,12,12,GOLD);text(11,148,"A",INK,1);
    text(24,148,action,WHITE,1);
    if(page)text(104,148,"TAB STORY",GOLD,1);
    text(196,148,"B BACK",PAPER,1);
}
static void bond_screen(void) {
    int archive=game_state.phase==BOND_FILE;
    unsigned m=archive?game_state.book_region:game_state.map_book;
    if(m>=REGION_COUNT)m=0;
    unsigned page=archive?(game_state.bond_page==3?3:4):game_state.bond_page;
    unsigned choice=archive?(game_state.request_alt>>m)&1u:game_state.bond_choice&1u;
    unsigned mask=1u<<m,f=game_state.friends[m]&7u,hearts=rules_count(f);
    unsigned slot=bond_target(m,choice),id=region_species(m,slot);
    const BondLetter *letter=&bond_letters[m];
    const Bird *subject=&birds[id];
    int ready=(game_state.request_ready&mask)!=0,done=(game_state.request_done&mask)!=0;
    int pending=(game_state.request_on&mask)!=0;
    Color deep=district_panels[m/3],light=PAPER,muted=CARD_NOTE;
    rect(0,48,240,94,PAPER);
    bond_header(m,hearts,id,ready || done);
    if(!page) {
        bond_heading(letter->title,done?"KEEPSAKE":ready?"READY":pending?"ON FILE":hearts?"NEW":"LOCKED",deep);
        notebook_lines_bounded(10,77,36,107,hearts?letter->opening:reward_due(&game_state)?
            "A GIFT IS WAITING. FINISH OUR FAREWELL TALK AND ACCEPT IT TO EARN A HEART. THEN ASK FOR MY STORY.":
            "STAY FOR THE WHOLE BRIEFING OR BOOK A BIRD AT THE LAST TIP WITH TAB. EARN A HEART TO HEAR MY STORY.",INK);
        rect(9,111,222,1,RGB(22,21,17));
        static const char *const steps[]={"TALK","GIFT","MEET UP"};
        for(int j=0;j<3;j++) {
            int x=13+j*72,yes=(f&(1u<<j))!=0;
            bond_heart(x,123,yes?deep:muted,yes?RGB(30,12,8):PAPER);
            text(x+12,123,steps[j],yes?INK:muted,1);
            if(yes)rect(x+12,133,(int)text_width(steps[j],1)-1,1,deep);
        }
        bond_actions(done?"READ LETTER":ready?"SHOW PHOTO":pending?"VIEW TASK":hearts?"SEE REQUEST":"TALK",page);
    } else if(page==1) {
        bond_heading("PICK A SHOT",GLYPH_LR " CHOOSE",deep);
        for(unsigned j=0;j<2;j++) {
            unsigned s=bond_target(m,j);
            const Bird *b=&birds[region_species(m,s)];
            int y=76+(int)j*32,selected=(choice==j);
            rect(8,y,224,29,selected?deep:RGB(26,25,20));
            rect(8,y,3,29,selected?GOLD:RGB(22,21,17));
            if(selected)text(15,y+5,GLYPH_RIGHT,LIGHT_GOLD,1);
            text(25,y+5,b->name,selected?WHITE:INK,1);
            Color tint=selected?light:muted;
            text(25,y+17,habitat_names[s/3],tint,1);
            text(89,y+17,b->cost==3?"ONLY":"BEST",tint,1);
            text(119,y+17,time_names[b->preferred],tint,1);
            int live=game_state.trip_region==m && game_state.region==m;
            text(158,y+17,live?"COST NOW":"BASE COST",tint,1);
            number(218,y+17,live?campaign_slot_cost(&game_state,s):b->cost,tint,1);
        }
        bond_actions("ACCEPT",page);
    } else if(page==2) {
        int live=game_state.trip_region==m && game_state.region==m;
        int later=live &&
            ((game_state.seen&(1u<<slot)) || (subject->cost==3 && game_state.time>subject->preferred));
        bond_heading("YOUR SHOT",GLYPH_LR " SWAP",deep);
        rect(8,75,224,30,deep);rect(8,75,3,30,GOLD);
        text(16,80,subject->name,WHITE,1);
        text(16,92,habitat_names[slot/3],light,1);
        text(75,92,subject->cost==3?"ONLY":"BEST",light,1);
        text(105,92,time_names[subject->preferred],light,1);
        int wait=subject->cost==3 && (live?game_state.time:0)<subject->preferred;
        unsigned price=live?campaign_slot_cost(&game_state,slot):subject->cost;
        int tired=live && price>game_state.energy;
        const char *timing=later?"NEXT TRIP":wait?(subject->preferred==1?"WAIT NOON":"WAIT DUSK"):
            tired?(game_state.day==3 || subject->cost==3?"NEXT TRIP":"REST FIRST"):"THIS STOP";
        text(164,92,timing,LIGHT_GOLD,1);
        text(10,112,"LOOKOUT CLUE",deep,1);
        if(live && !later) {
            text(109,112,"COST",muted,1);number(139,112,price,tired?RGB(19,6,4):INK,1);
            text(159,112,"ENERGY",muted,1);number(204,112,game_state.energy,INK,1);
        } else rect(90,115,140,1,RGB(22,21,17));
        text(10,126,hide_hint(m),INK,1);
        bond_actions("SURVEY",page);
    } else if(page==3) {
        bond_heading(letter->title,"THANK YOU",deep);
        notebook_lines_bounded(10,77,36,107,letter->answer[choice],INK);
        rect(8,113,224,23,deep);rect(8,113,3,23,GOLD);
        text(17,121,"PRINT",light,1);text(59,121,subject->name,WHITE,1);
        bond_actions(archive?"RETURN":"CLAIM",archive?0:page);
        if(archive)text(104,148,GLYPH_LR " LETTER",GOLD,1);
    } else {
        bond_heading(letter->token,"FOCUS +1",deep);
        text(10,75,"FIRST PHOTO HERE EACH TRIP",deep,1);
        rect(10,87,220,1,RGB(22,21,17));
        for(unsigned j=0;j<3;j++) {
            int y=94+16*(int)j;
            int open=j<hearts;
            bond_heart(10,y,open?deep:muted,open?RGB(30,12,8):PAPER);
            text(23,y,open?letter->letter[j]:j==1?"TWO HEARTS TO READ":"THREE HEARTS TO READ",open?INK:muted,1);
        }
        bond_actions("RETURN",archive?0:page);
        if(archive)text(104,148,GLYPH_LR " REPLY",GOLD,1);
    }
}
