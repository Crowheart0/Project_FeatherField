from pathlib import Path

def patch(path, pairs):
    p = Path(path)
    t = p.read_text(encoding="utf-8")
    for old, new in pairs:
        assert old in t, (path, old[:70])
        t = t.replace(old, new, 1)
    p.write_text(t, encoding="utf-8")
    print("patched", path)

# 1. the open-sea guide is now the boatman himself
patch("src/game/overworld_art.h", [
    ('    {"OPEN SEA","FAN","SEA CAPTAIN","THE CREW IS ABOARD.","THE NIGHT RUN STARTS AT DUSK.",RGB(9,14,22),RGB(27,28,30),RGB(8,9,12)}',
     '    {"OPEN SEA","OLD FEN","BOATMAN","WHICH WATER TONIGHT BIRDER?","LEFT-RIGHT PICKS THE RUN.",RGB(9,14,19),RGB(27,24,14),RGB(11,9,8)}'),
    # his current pick, under the two talk lines
    ("            text(47,122,guide->line1,INK,1);text(47,133,guide->line2,INK,1);",
     "            text(47,122,guide->line1,INK,1);text(47,133,guide->line2,INK,1);\n"
     "            if(id==SEA_MAP) text(47,143,game_state.sea_route?\"OPEN WATER\":\"INNER CHANNEL\",GOLD,1);"),
    # a sou'wester so he reads as the boatman on deck
    ("    map_character(x,y,(int)id,0,0);\n    if(campaign_boss_slot(id)<9){",
     "    map_character(x,y,(int)id,0,0);\n"
     "    if(id==SEA_MAP){rect(x+3,y+2,10,2,RGB(11,12,14));rect(x+2,y+4,12,1,RGB(5,7,8));}\n"
     "    if(campaign_boss_slot(id)<9){"),
])

# 2. he hands the bell over the first time you speak with him
patch("src/game/campaign.h", [
    ("            g->guide_step = g->reply = g->branch = 0;\n            g->phase = NPC_DIALOG;",
     "            g->guide_step = g->reply = g->branch = 0;\n"
     "            if (map==SEA_MAP && !g->sea_gift) g->sea_gift=1;   /* his brass bell */\n"
     "            g->phase = NPC_DIALOG;"),
])

# 3. left/right in his talk sets the water
patch("src/game/guide_rules.h", [
    ("    if (keys&KEY_B) {\n        if (g->guide_step==6) finish_briefing(g,1); /* survey without signing */",
     "    if (g->region==SEA_MAP && (keys&(KEY_LEFT|KEY_RIGHT))) { g->sea_route^=1u; return 1; }\n"
     "    if (keys&KEY_B) {\n        if (g->guide_step==6) finish_briefing(g,1); /* survey without signing */"),
    # the wharf no longer carries the choice or the gift
    ("    if (keys&(KEY_LEFT|KEY_RIGHT)) { g->sea_route^=1u; return 1; }\n    if (keys&KEY_B) { g->phase=OVERWORLD; return 1; }",
     "    if (keys&KEY_B) { g->phase=OVERWORLD; return 1; }"),
    ("            if (!g->sea_gift) g->sea_gift=1;   /* OLD FEN's brass bell */\n", ""),
])

# 4. the wharf page goes back to the roster it had
patch("src/game/guide_art.h", [
    ("""    if (count>=SEA_CREW) {
        int inner=game_state.sea_route==0;
        text(18,126,"WHICH WATER TONIGHT BIRDER",GOLD,1);
        text(18,135,inner?"> INNER CHANNEL":"  INNER CHANNEL",inner?GOLD:PAPER,1);
        text(122,135,inner?"  OPEN WATER":"> OPEN WATER",inner?PAPER:GOLD,1);
    } else if (game_state.assist)""",
     """    if (count>=SEA_CREW)
        text(24,129,"A SET SAIL - THE CREW IS COMPLETE",GOLD,1);
    else if (game_state.assist)"""),
    ("""    text(7,151,"A OK",PAPER,1);text(45,151,"B BACK",PAPER,1);
    wharf_boatman(92,144);
    text(112,151,"OLD FEN  WHARF BOAT",GOLD,1);""",
     """    text(7,151,"A OK",PAPER,1);text(45,151,"B BACK",PAPER,1);
    text(112,151,"GIFTS SIGN A CREW",PAPER,1);"""),
    ("static void wharf_boatman(int x,int y) {",
     "static void __attribute__((unused)) wharf_boatman(int x,int y) {"),
])

# 5. the bell now comes from the open sea
patch("src/game/gift_art.h", [
    ('(id==REGION_COUNT?"FEATHER FIELD":"WHARF BOAT")',
     '(id==REGION_COUNT?"FEATHER FIELD":"OPEN SEA")'),
])
