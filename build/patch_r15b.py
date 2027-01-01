from pathlib import Path

def patch(path, pairs):
    p = Path(path)
    t = p.read_text(encoding="utf-8")
    for old, new in pairs:
        assert old in t, (path, old[:70])
        t = t.replace(old, new, 1)
    p.write_text(t, encoding="utf-8")
    print("patched", path)

# --- revert the risky guide-panel routing; the boatman gets his own strip ----
patch("src/game/guide_art.h", [
    ("""static unsigned guide_local_id(void) {
    /* Aboard the wharf map the boatman speaks for himself. */
    if (game_state.map_book==SEA_MAP) return REGION_COUNT;
    unsigned id=game_state.region<REGION_COUNT?game_state.region:game_state.map_book;
    return id<REGION_COUNT?id:0;
}""",
     """static unsigned guide_local_id(void) {
    unsigned id=game_state.region<REGION_COUNT?game_state.region:game_state.map_book;
    return id<REGION_COUNT?id:0;
}"""),
    ("    const TrailGuide *guide=&trail_guides[id<REGION_COUNT?id:0];",
     "    const TrailGuide *guide=&trail_guides[id];"),
    ("    map_portrait(6,71,id<REGION_COUNT?id:0);", "    map_portrait(6,71,id);"),
])

# --- the boatman himself, drawn beside his own words ------------------------
patch("src/game/guide_art.h", [
    ("""/* The Nanhui wharf shows the signed roster; four names weigh anchor. */""",
     """/* OLD FEN keeps the crossing. His own face, his own words, his own bell. */
static void wharf_boatman(int x,int y) {
    Color coat=RGB(9,14,18),skin=RGB(24,19,14),cap=RGB(11,12,14),ink=RGB(4,6,7);
    rect(x+3,y+9,10,9,coat);                 /* oilskin coat */
    rect(x+5,y+3,6,6,skin);                  /* face */
    rect(x+3,y+1,10,3,cap);                  /* sou'wester */
    rect(x+2,y+3,12,1,ink);
    rect(x+6,y+5,1,1,ink);rect(x+9,y+5,1,1,ink);
    rect(x+6,y+7,4,1,RGB(18,12,9));          /* weathered mouth */
    rect(x+1,y+11,2,4,coat);rect(x+13,y+11,2,4,coat);
}
/* The Nanhui wharf shows the signed roster; four names weigh anchor. */"""),
    ("""    rect(0,148,240,12,INK);
    text(7,151,"A OK",PAPER,1);text(48,151,"B BACK",PAPER,1);
    text(118,151,"GIFTS SIGN A CREW",GOLD,1);""",
     """    rect(0,148,240,12,INK);
    text(7,151,"A OK",PAPER,1);text(45,151,"B BACK",PAPER,1);
    wharf_boatman(96,143);
    text(116,151,"OLD FEN",INK,1);
    text(116,151,"OLD FEN",PAPER,1);
    text(166,151,"WHARF BOAT",GOLD,1);"""),
])

# --- he hands over the crossing bell the first time you sail ----------------
patch("src/game/guide_rules.h", [
    ("""        if (g->assist || rules_count(g->crew)>=SEA_CREW) {
            map_arrival(g,SEA_MAP);""",
     """        if (g->assist || rules_count(g->crew)>=SEA_CREW) {
            if (!g->sea_gift) g->sea_gift=1;   /* OLD FEN's brass bell */
            map_arrival(g,SEA_MAP);"""),
])

# --- the charm as a keepsake entry -----------------------------------------
patch("src/game/gift_art.h", [
    ("""    text(166,151,"WHARF BOAT",GOLD,1);""", """    text(166,151,"WHARF BOAT",GOLD,1);"""),
    # a little brass bell for slot REGION_COUNT+1
    ("""static void gifts_screen(void) {""",
     """static void gift_bell(int x,int y) {
    Color brass=RGB(29,22,8),dark=RGB(12,10,6),shine=RGB(31,27,15);
    rect(x+6,y+1,8,2,dark);
    rect(x+4,y+3,12,1,brass);rect(x+3,y+4,14,8,brass);
    rect(x+2,y+12,16,4,brass);rect(x+5,y+11,10,1,shine);
    rect(x+9,y+16,2,2,dark);
    rect(x+5,y+6,2,4,shine);
}
static void gifts_screen(void) {"""),
])
print("wharf boatman ready")
