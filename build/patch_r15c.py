from pathlib import Path

def patch(path, pairs):
    p = Path(path)
    t = p.read_text(encoding="utf-8")
    for old, new in pairs:
        assert old in t, (path, old[:70])
        t = t.replace(old, new, 1)
    p.write_text(t, encoding="utf-8")
    print("patched", path)

# footer: portrait + name, no duplicate label
patch("src/game/guide_art.h", [
    ("""    text(7,151,"A OK",PAPER,1);text(45,151,"B BACK",PAPER,1);
    wharf_boatman(96,143);
    text(116,151,"OLD FEN",INK,1);
    text(116,151,"OLD FEN",PAPER,1);
    text(166,151,"WHARF BOAT",GOLD,1);""",
     """    text(7,151,"A OK",PAPER,1);text(45,151,"B BACK",PAPER,1);
    wharf_boatman(92,144);
    text(112,151,"OLD FEN  WHARF BOAT",GOLD,1);"""),
])

# keepsake case: room for the bell, and its own picture
patch("src/game/gift_art.h", [
    ("number(count<10?181:175,8,count,GOLD,1);text(189,8,\"/ 13\",PAPER,1);",
     "number(count<10?181:175,8,count,GOLD,1);text(189,8,\"/ 14\",PAPER,1);"),
    ("if (id>REGION_COUNT || !gift_owned(&game_state,id)) id=gift_next(&game_state,REGION_COUNT,0);",
     "if (id>REGION_COUNT+1 || !gift_owned(&game_state,id)) id=gift_next(&game_state,REGION_COUNT,0);"),
    ("""    if (id<REGION_COUNT) gift_icon(21,43,3,id);
    else myzornis_portrait(22,42);""",
     """    if (id<REGION_COUNT) gift_icon(21,43,3,id);
    else if (id==REGION_COUNT) myzornis_portrait(22,42);
    else gift_bell(22,40);"""),
    ("""    text(108,58,id<REGION_COUNT?trail_guides[id].guide:"THE COVER",INK,1);""",
     """    text(108,58,id<REGION_COUNT?trail_guides[id].guide:(id==REGION_COUNT?"THE COVER":"OLD FEN"),INK,1);"""),
    ("""    text(78,73,id<REGION_COUNT?trail_guides[id].province:"FEATHER FIELD",district_inks[district],1);""",
     """    text(78,73,id<REGION_COUNT?trail_guides[id].province:(id==REGION_COUNT?"FEATHER FIELD":"WHARF BOAT"),district_inks[district],1);"""),
    ("    for (unsigned i=0;i<REGION_COUNT+1;i++) {\n        int x=10+(int)i*17;",
     "    for (unsigned i=0;i<REGION_COUNT+2;i++) {\n        int x=4+(int)i*17;"),
])
