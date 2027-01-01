from pathlib import Path

def patch(path, pairs):
    p = Path(path)
    t = p.read_text(encoding="utf-8")
    for old, new in pairs:
        assert old in t, (path, old[:60])
        t = t.replace(old, new, 1)
    p.write_text(t, encoding="utf-8")
    print("patched", path)

# 1. a voyage session is 15 seconds, not 90
patch("src/game/rules.h", [
    ("SEA_SESSION_TICKS=5400", "SEA_SESSION_TICKS=900"),
])

# 2. every capture pops its name and portrait, and the frame repaints at once
patch("src/game/campaign.h", [
    ("g->sea_mark_ticks=90;", "g->sea_mark_ticks=150;"),
])
patch("src/game/seawatch_art.h", [
    ("(clock&3u)==0 || !game_state.sea_mark_ticks)",
     "(clock&3u)==0 || game_state.sea_mark_ticks)"),
])

# 3. the wharf boat must sit on top of the exit sign, not beside it
patch("src/game/overworld_art.h", [
    ("""        rect(sx-10,sy-15,19,18,PAPER);map_boat(sx-7,sy-3);""",
     """        rect(sx-13,sy-19,25,23,PAPER);map_boat(sx-9,sy-4);"""),
])

# 4. the wharf names the station you actually sail from
patch("src/game/guide_art.h", [
    ("""    unsigned count=rules_count(game_state.crew);
    rect(0,0,240,160,PAPER);
    rect(0,0,240,22,INK);
    text(8,7,"SHANGHAI WHARF",WHITE,1);
    text(146,7,"SEA VOYAGE",GOLD,1);""",
     """    unsigned count=rules_count(game_state.crew);
    unsigned book=game_state.map_book<REGION_COUNT?game_state.map_book:0;
    const char *port=trail_guides[book].province;
    rect(0,0,240,160,PAPER);
    rect(0,0,240,22,INK);
    text(8,7,port,WHITE,1);
    unsigned pl=8;while(*port++){pl+=6;}
    text((int)pl,7," WHARF",WHITE,1);
    text(146,7,"SEA VOYAGE",GOLD,1);"""),
    ("""    text(150,40,"NANHUI DOCK",RGB(13,16,14),1);""",
     """    text(150,40,port,RGB(13,16,14),1);
    unsigned dl=150;while(*port++){dl+=6;}
    text((int)dl,40," DOCK",RGB(13,16,14),1);"""),
])
