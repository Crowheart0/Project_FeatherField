from pathlib import Path

def patch(path, old, new):
    p = Path(path)
    t = p.read_text(encoding="utf-8")
    assert old in t, f"anchor missing: {old[:60]!r}"
    p.write_text(t.replace(old, new, 1), encoding="utf-8")

patch("src/game/guide_rules.h",
      '''    if (g->map_book==SEA_MAP) {
        /* OLD FEN: one short talk, and the run is chosen here. */
        if (keys&(KEY_LEFT|KEY_RIGHT)) { g->sea_route^=1u; return 1; }
        if (keys&(KEY_A|KEY_B|KEY_START)) { g->phase=OVERWORLD; return 1; }
        return 0;
    }''',
      '''    if (g->map_book==SEA_MAP) {
        /* OLD FEN: one short talk; A boards, B stays on the pier. */
        if (keys&(KEY_LEFT|KEY_RIGHT)) { g->sea_route^=1u; return 1; }
        if (keys&(KEY_A|KEY_START)) { g->region=SEA_MAP; reset_trip(g); start_trip(g); return 1; }
        if (keys&KEY_B) { g->phase=OVERWORLD; return 1; }
        return 0;
    }''')

patch("src/game/overworld_art.h",
      '''        if(id==SEA_MAP) { text(8,151,"A OK",GOLD,1);text(146,151,"B LEAVE",PAPER,1); }''',
      '''        if(id==SEA_MAP) { text(8,151,"A START RUN",GOLD,1);text(140,151,"B LEAVE",PAPER,1); }''')

print("boatman boards with A")
