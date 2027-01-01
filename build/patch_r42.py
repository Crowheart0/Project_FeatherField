from pathlib import Path

art = Path("src/game/guide_art.h")
t = art.read_text(encoding="utf-8")
old = '''    unsigned count=rules_count(game_state.crew);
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
    number(100,40,count,INK,1);text(106,40,"/ 4",INK,1);
    text(150,40,port,RGB(13,16,14),1);
    unsigned dl=150;for(const char *q=port;*q;q++)dl+=6;
    text((int)dl,40," DOCK",RGB(13,16,14),1);
    for (unsigned i=0;i<SEA_CREW;i++) {
        int y=52+(int)i*17;
        rect(12,y,216,15,i&1?RGB(25,25,20):RGB(28,27,22));
        unsigned member=REGION_COUNT,index=0;
        for (unsigned m=0;m<REGION_COUNT;m++) {
            if (!(game_state.crew&(1u<<m))) continue;
            if (index==i) { member=m; break; }
            index++;
        }
        number(20,y+3,i+1,INK,1);
        if (member<REGION_COUNT) {
            text(34,y+3,trail_guides[member].guide,INK,1);
            text(92,y+3,trail_guides[member].role,GOLD,1);
        } else text(34,y+3,"AWAITING A BIRDER",RGB(13,16,14),1);
    }
    rect(12,124,216,18,INK);
    if (count>=SEA_CREW)
        text(24,129,"A SET SAIL - THE CREW IS COMPLETE",GOLD,1);
    else if (game_state.assist)
        text(24,129,"A SET SAIL - NO CREW NEEDED",GOLD,1);
    else text(24,129,"NEED FOUR BIRDERS TO SET SAIL",PAPER,1);
    rect(0,148,240,12,INK);
    text(7,151,"A OK",PAPER,1);text(45,151,"B BACK",PAPER,1);
    text(112,151,"GIFTS SIGN A CREW",PAPER,1);'''
new = '''    unsigned count=rules_count(game_state.crew);
    unsigned pages=(count+SEA_CREW-1)/SEA_CREW;if(!pages)pages=1;
    unsigned page=game_state.crew_cursor/SEA_CREW;if(page>=pages)page=0;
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
    text(88,40,"SIGNED",RGB(13,16,14),1);
    number(134,40,count,INK,1);
    text(148,40,"/12",INK,1);
    if(pages>1){text(180,40,GLYPH_LR "PAGE",RGB(13,16,14),1);}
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
            text(92,y+3,trail_guides[member].role,GOLD,1);
        } else text(34,y+3,"AWAITING A BIRDER",RGB(13,16,14),1);
    }
    rect(12,124,216,18,INK);
    if (count>=SEA_CREW)
        text(24,129,"A SET SAIL - THE CREW IS COMPLETE",GOLD,1);
    else if (game_state.assist)
        text(24,129,"A SET SAIL - NO CREW NEEDED",GOLD,1);
    else text(24,129,"NEED FOUR BIRDERS TO SET SAIL",PAPER,1);
    rect(0,148,240,12,INK);
    text(7,151,"A OK",PAPER,1);text(45,151,"B BACK",PAPER,1);
    if(pages>1){
        text(84,151,GLYPH_LR " PAGE",GOLD,1);
        text(136,151,"GIFTS SIGN CREW",PAPER,1);
    } else text(112,151,"GIFTS SIGN A CREW",PAPER,1);'''
assert old in t
t = t.replace(old, new, 1)
art.write_text(t, encoding="utf-8")

rules = Path("src/game/guide_rules.h")
t = rules.read_text(encoding="utf-8")
old = '''static int sea_port_input(volatile GameState *g, unsigned keys) {
    if (keys&KEY_B) { g->phase=OVERWORLD; return 1; }'''
new = '''static int sea_port_input(volatile GameState *g, unsigned keys) {
    unsigned count=rules_count(g->crew);
    unsigned pages=(count+SEA_CREW-1)/SEA_CREW;if(!pages)pages=1;
    if(pages>1) {
        unsigned page=g->crew_cursor/SEA_CREW;if(page>=pages)page=0;
        if(keys&KEY_RIGHT) { page=(page+1)%pages; g->crew_cursor=page*SEA_CREW; return 1; }
        if(keys&KEY_LEFT) { page=(page+pages-1)%pages; g->crew_cursor=page*SEA_CREW; return 1; }
    }
    if (keys&KEY_B) { g->phase=OVERWORLD; return 1; }'''
assert old in t
t = t.replace(old, new, 1)
rules.write_text(t, encoding="utf-8")

over = Path("src/game/overworld_art.h")
t = over.read_text(encoding="utf-8")
old = '''            else { number(96,121,crew,INK,1);text(103,121,"/ 4 CREW",INK,1); }'''
new = '''            else { number(96,121,crew,INK,1);text(crew>=10?114:102,121,"/12 CREW",INK,1); }'''
assert old in t
t = t.replace(old, new, 1)
over.write_text(t, encoding="utf-8")
print("crew roster patched")
