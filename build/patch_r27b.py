from pathlib import Path

def patch(path, pairs):
    p = Path(path)
    t = p.read_text(encoding="utf-8")
    for old, new in pairs:
        if old not in t:
            raise SystemExit("anchor missing in %s: %r" % (path, old[:70]))
        t = t.replace(old, new, 1)
    p.write_text(t, encoding="utf-8")
    print("patched", path)

# rules.c: ping on badge, two-round bell, no periodic surf under the pan.
patch("src/game/rules.c", [
    ("""    g->badge_banner_ticks=180; /* three seconds, then it drops away on its own */
    g->sound_event=((g->sound_event+256u)&~255u)|FX_BADGE;   /* a distinct fanfare */""",
     """    g->badge_banner_ticks=180; /* three seconds, then it drops away on its own */
    g->sound_event=((g->sound_event+256u)&~255u)|FX_BADGE;   /* a distinct fanfare */
    g->badge_ping++;                                        /* the kernel rings this */"""),
    ("""        /* The swell rolls under the deck in a slow four-second cycle. */
        if ((g->sea_clock&255u)==128u) sound(g,FX_SURF);
""", ""),
    ("""    g->sea_day++;
    if (g->sea_day>SEA_SESSIONS) {""",
     """    g->sea_day++;
    if (g->sea_day>=3u && !g->sea_gift) {   /* two crossings, then the bell */
        g->sea_gift=1u;
        g->gift_ping++;
    }
    if (g->sea_day>SEA_SESSIONS) {"""),
])

# campaign.h: the bell must wait for two crossings, not the first arrival.
patch("src/game/campaign.h", [
    ("""            if (map==SEA_MAP && !g->sea_gift) { g->sea_gift=1; sound(g,FX_GIFT); }   /* his brass bell */""",
     """            if (map==SEA_MAP && !g->sea_gift && g->sea_day>=3u) {
                g->sea_gift=1; g->gift_ping++;                 /* two crossings earn the bell */
            }"""),
])

# guide_rules.h: same gate on the briefing page.
patch("src/game/guide_rules.h", [
    ("""            if (!g->sea_gift) {""",
     """            if (!g->sea_gift && g->sea_day>=3u) {"""),
])

# seawatch_art.h: the event art now lives in the water, not on the glass.
patch("src/game/seawatch_art.h", [
    ("    sea_event_art();\n", ""),
    ("""static void sea_event_art(void) {""",
     """static void __attribute__((unused)) sea_event_art(void) {"""),
])

# kernel: ring the badge fanfare and the bell on their own pings, whatever the
# event channel is doing that frame.
patch("src/kernel/main.c", [
    ("""        audio_fx(gba_read(&game,state+offsetof(GameState,sound_event),4));""",
     """        static unsigned badge_seen,gift_seen;
        unsigned badge=gba_read(&game,state+offsetof(GameState,badge_ping),4);
        unsigned gift=gba_read(&game,state+offsetof(GameState,gift_ping),4);
        if(badge!=badge_seen) { badge_seen=badge; audio_fx(FX_BADGE); }
        if(gift!=gift_seen) { gift_seen=gift; audio_fx(FX_GIFT); }
        audio_fx(gba_read(&game,state+offsetof(GameState,sound_event),4));"""),
])

print("all patches applied")
