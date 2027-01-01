from pathlib import Path

def patch(path, pairs):
    p = Path(path)
    t = p.read_text(encoding="utf-8")
    for old, new in pairs:
        assert old in t, (path, old[:70])
        t = t.replace(old, new, 1)
    p.write_text(t, encoding="utf-8")
    print("patched", path)

# --- 1. a keepsake flag for the boatman's charm -----------------------------
patch("src/game/rules.h", [
    ("uint32_t sea_mark_ticks, sea_mark_id;",
     "uint32_t sea_mark_ticks, sea_mark_id;\n    uint32_t sea_gift;"),
])

# --- 2. the 13th guide: the wharf boatman, with his own lines ---------------
patch("src/game/reward.h", [
    # his keepsake is slot REGION_COUNT+1; the cover bird keeps REGION_COUNT
    ("""static __attribute__((unused)) unsigned gift_owned(const volatile GameState *g, unsigned slot) {
    if (slot==REGION_COUNT) return g->about_gift?1u:0u;""",
     """static __attribute__((unused)) unsigned gift_owned(const volatile GameState *g, unsigned slot) {
    if (slot==REGION_COUNT+1) return g->sea_gift?1u:0u;
    if (slot==REGION_COUNT) return g->about_gift?1u:0u;"""),
    ("""    return n+(g->about_gift?1u:0u);""",
     """    return n+(g->about_gift?1u:0u)+(g->sea_gift?1u:0u);"""),
    ("""    if (cursor>=REGION_COUNT+1) cursor=REGION_COUNT;
    for (unsigned i=0;i<REGION_COUNT+1;i++) {
        if (backwards) cursor=cursor ? cursor-1 : REGION_COUNT;
        else cursor=cursor+1<REGION_COUNT+1 ? cursor+1 : 0;""",
     """    if (cursor>=REGION_COUNT+2) cursor=REGION_COUNT;
    for (unsigned i=0;i<REGION_COUNT+2;i++) {
        if (backwards) cursor=cursor ? cursor-1 : REGION_COUNT+1;
        else cursor=cursor+1<REGION_COUNT+2 ? cursor+1 : 0;"""),
    # name + note for the charm
    ("""    if (map>=REGION_COUNT) return "FIRE-TAILED MYZORNIS";""",
     """    if (map==REGION_COUNT+1) return "BOATMAN'S BRASS BELL";
    if (map>=REGION_COUNT) return "FIRE-TAILED MYZORNIS";"""),
    ("""    if (map>=REGION_COUNT)
        return "THE COVER KEPT ONE BIRD OUT OF EVERY NOTEBOOK.""",
     """    if (map==REGION_COUNT+1)
        return "A DECK BELL POLISHED BY SALT. RINGS ONCE FOR EVERY CROSSING IT HAS KEPT.";
    if (map>=REGION_COUNT)
        return "THE COVER KEPT ONE BIRD OUT OF EVERY NOTEBOOK."""),
])

# --- 3. the wharf NPC is his own person -------------------------------------
patch("src/game/guide_art.h", [
    ("""static unsigned guide_local_id(void) {
    unsigned id=game_state.region<REGION_COUNT?game_state.region:game_state.map_book;
    return id<REGION_COUNT?id:0;
}""",
     """static unsigned guide_local_id(void) {
    /* Aboard the wharf map the boatman speaks for himself. */
    if (game_state.map_book==SEA_MAP) return REGION_COUNT;
    unsigned id=game_state.region<REGION_COUNT?game_state.region:game_state.map_book;
    return id<REGION_COUNT?id:0;
}"""),
    # portrait and guide record are 12 wide: keep them in range
    ("""    const TrailGuide *guide=&trail_guides[id];""",
     """    const TrailGuide *guide=&trail_guides[id<REGION_COUNT?id:0];"""),
    ("""    map_portrait(6,71,id);""",
     """    map_portrait(6,71,id<REGION_COUNT?id:0);"""),
])
