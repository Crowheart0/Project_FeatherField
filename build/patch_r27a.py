from pathlib import Path

def patch(path, pairs, quiet=False):
    p = Path(path)
    t = p.read_text(encoding="utf-8")
    for old, new in pairs:
        if old not in t:
            raise SystemExit("anchor missing in %s: %r" % (path, old[:70]))
        t = t.replace(old, new, 1)
    p.write_text(t, encoding="utf-8")
    if not quiet:
        print("patched", path)

# 1) GameState: pings so the kernel can ring the badge and the gift reliably.
patch("src/game/rules.h", [
    ("    uint32_t about_gift;",
     "    uint32_t about_gift, badge_ping, gift_ping;"),
    ("SEA_EVENT_AT=420, SEA_EVENT_TICKS=240,",
     "SEA_EVENT_AT=420, SEA_EVENT_TICKS=180,"),
])

# 2) rules.c: bump the pings; no periodic surf under the pan; two-round gift gate.
patch("src/game/rules.c", [
    ("""    g->badge_banner_ticks=180;g->badge_banner_id=id;""",
     """    g->badge_banner_ticks=180;g->badge_banner_id=id;g->badge_ping++;"""),
    ("""        /* The swell rolls under the deck in a slow four-second cycle. */
        if ((g->sea_clock&255u)==128u) sound(g,FX_SURF);
""",
     ""),
    ("""    g->sea_day++;
    if (g->sea_day>SEA_SESSIONS) {""",
     """    g->sea_day++;
    if (g->sea_day>=3u && !g->sea_gift) {   /* two crossings earn the bell */
        g->sea_gift=1u;
        g->gift_ping++;
    }
    if (g->sea_day>SEA_SESSIONS) {"""),
])

# 3) Deck briefing: hand over the bell only after two crossings.
patch("src/game/guide_rules.h", [
    ("""        if (!g->sea_gift) {""",
     """        if (!g->sea_gift && g->sea_day>=3u) {"""),
])

# 4) Sea events drift across the water instead of riding the glass.
patch("src/game/seawatch_art.h", [
    ("    sea_event_art();\n", ""),
    ("""static void sea_event_art(void) {""",
     """static void __attribute__((unused)) sea_event_art(void) {"""),
])

print("core patches done")
