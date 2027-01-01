from pathlib import Path

def patch(path, pairs):
    p = Path(path)
    t = p.read_text(encoding="utf-8")
    for old, new in pairs:
        assert old in t, (path, old[:60])
        t = t.replace(old, new, 1)
    p.write_text(t, encoding="utf-8")
    print("patched", path)

patch("src/game/guide_art.h", [
    ("""        text(24,129,"OLD FEN: THE TIDE IS WITH YOU.",GOLD,1);""",
     """        int inner=game_state.sea_route==0;
        text(18,126,"OLD FEN: WHICH WATER TONIGHT?",GOLD,1);
        text(18,135,inner?"> INNER CHANNEL":"  INNER CHANNEL",inner?GOLD:PAPER,1);
        text(122,135,inner?"  OPEN WATER":"> OPEN WATER",inner?PAPER:GOLD,1);"""),
])

patch("src/game/rules.c", [
    ("""    static const uint8_t night[16]={37,36,37,38,37,30,37,31,37,32,37,33,37,34,37,35};""",
     """    static const uint8_t night[16]={37,36,37,38,37,30,37,31,37,32,37,33,37,34,37,35};
    /* OLD FEN's two waters: the inner channel keeps the inshore birds close,
       the open water brings the seabirds in. */
    static const uint8_t inshore[16]={30,31,32,30,33,31,32,30,34,31,33,30,35,32,30,31};
    static const uint8_t offshore[16]={37,36,38,37,36,33,37,36,34,37,38,36,32,37,35,36};"""),
    ("""    if(day==3)return night[seed&15u];
    return table[seed&15u];""",
     """    if(day==3)return night[seed&15u];
    if(game_state.sea_route==1)return offshore[seed&15u];
    if(game_state.sea_route==0)return inshore[seed&15u];
    return table[seed&15u];"""),
    ("""    g->score+=2+(first?6:0);""",
     """    g->score+=2+(first?6:0)+(g->sea_route==0?1u:0u);   /* calm water, tidy notes */"""),
])
