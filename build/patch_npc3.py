from pathlib import Path

def patch(path, old, new):
    p = Path(path)
    t = p.read_text(encoding="utf-8")
    assert old in t, f"anchor missing: {old[:60]!r}"
    p.write_text(t.replace(old, new, 1), encoding="utf-8")

patch("src/game/overworld_art.h",
      '''        if(boss<9) {
            text(47,122,birds[region_species(id,boss)].name,INK,1);
            text(47,133,id==11?"CLEAN GOLD SHUTTER IN FLIGHT":"NO MISSES. FINISH IN GOLD.",INK,1);
        } else {
            text(47,122,guide->line1,INK,1);text(47,133,guide->line2,INK,1);
            if(id==SEA_MAP) text(47,140,game_state.sea_route?"OPEN WATER":"INNER CHANNEL",GOLD,1);
        }
        text(8,151,"Z/A START SURVEY",GOLD,1);text(138,151,"X/B LEAVE",PAPER,1);''',
      '''        if(id==SEA_MAP) {
            text(47,122,guide->line1,INK,1);text(47,133,guide->line2,INK,1);
            text(47,140,game_state.sea_route?"RUN: OPEN WATER":"RUN: INNER CHANNEL",GOLD,1);
        } else if(boss<9) {
            text(47,122,birds[region_species(id,boss)].name,INK,1);
            text(47,133,id==11?"CLEAN GOLD SHUTTER IN FLIGHT":"NO MISSES. FINISH IN GOLD.",INK,1);
        } else {
            text(47,122,guide->line1,INK,1);text(47,133,guide->line2,INK,1);
        }
        if(id==SEA_MAP) { text(8,151,"A OK",GOLD,1);text(146,151,"B LEAVE",PAPER,1); }
        else { text(8,151,"Z/A START SURVEY",GOLD,1);text(138,151,"X/B LEAVE",PAPER,1); }''')

patch("src/game/guide_rules.h",
      '''    if (g->region==SEA_MAP && (keys&(KEY_LEFT|KEY_RIGHT))) { g->sea_route^=1u; return 1; }''',
      '''    if (g->map_book==SEA_MAP) {
        /* OLD FEN: one short talk, and the run is chosen here. */
        if (keys&(KEY_LEFT|KEY_RIGHT)) { g->sea_route^=1u; return 1; }
        if (keys&(KEY_A|KEY_B|KEY_START)) { g->phase=OVERWORLD; return 1; }
        return 0;
    }''')

print("map_caption + input patched")
