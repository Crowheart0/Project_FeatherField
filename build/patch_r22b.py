from pathlib import Path

def patch(path, pairs):
    p = Path(path)
    t = p.read_text(encoding="utf-8")
    for old, new in pairs:
        assert old in t, (path, old[:60])
        t = t.replace(old, new, 1)
    p.write_text(t, encoding="utf-8")

patch("src/game/game.c", [
 ('''text(7,151,game_state.flock_ticks?"A SNAP FLOCK   B REST   SEL GUIDE":"ARROWS PICK  A WATCH  B REST  SEL GUIDE",PAPER,1);''',
  '''text(7,151,game_state.flock_ticks?"A SNAP FLOCK   B REST   SEL GUIDE":GLYPH_UD " PICK  A WATCH  B REST  SEL GUIDE",PAPER,1);'''),
 ('''text(7,116,"ARROWS MOVE - FIND THE BIRD",INK,1);''',
  '''text(7,116,GLYPH_ALL " MOVE - FIND THE BIRD",INK,1);'''),
 ('''text(7,151,burst?"ARROWS FIND  A WATCH  ENTER BURST":"ARROWS FIND   A WATCH   B BACK",PAPER,1);''',
  '''text(7,151,burst?GLYPH_ALL " FIND  A WATCH  ENTER BURST":GLYPH_ALL " FIND   A WATCH   B BACK",PAPER,1);'''),
 ('''rect(0,148,240,12,INK);text(8,151,"ARROWS AIM   A LOCK   B CANCEL",PAPER,1);''',
  '''rect(0,148,240,12,INK);text(8,151,GLYPH_ALL " AIM   A LOCK   B CANCEL",PAPER,1);'''),
 ('''text_center(151,"ARROWS PICK   Z GO   R LOAD",MUTED,1);''',
  '''text_center(151,GLYPH_UD " PICK   A GO   R LOAD",MUTED,1);'''),
 ('''text_center(58,"ARROWS MOVE   Z TALK   X ROUTES",PAPER,1);''',
  '''text_center(58,GLYPH_ALL " MOVE   A TALK   X ROUTES",PAPER,1);'''),
])

patch("src/game/guide_art.h", [
 ('''                text(190,y+3,on?"ON":"OFF",on?GREEN:MUTED);''',
  '''                int w=(on?2:3)*6;
                text(226-w,y+3,on?"ON":"OFF",on?GREEN:MUTED);'''),
 ('''    notebook_footer(page==5?"A FINISH":"A NEXT PAGE","ENTER SKIP");''',
  '''    notebook_footer(page==5?"A FINISH":"A NEXT PAGE",page?"ENTER SKIP":"B / ENTER LEAVE");'''),
])

patch("src/game/guide_rules.h", [(
"""    if (g->phase==TUTORIAL) {
        if ((keys&KEY_START) || (g->tutorial_page==5 && (keys&(KEY_A|KEY_RIGHT)))) {
            g->tutorial_seen=1;
            g->phase=OVERWORLD;
        } else if (keys&(KEY_A|KEY_RIGHT)) g->tutorial_page++;""",
"""    if (g->phase==TUTORIAL) {
        if ((keys&KEY_START) || (g->tutorial_page==5 && (keys&(KEY_A|KEY_RIGHT)))) {
            g->tutorial_seen=1;
            g->phase=OVERWORLD;
        } else if ((keys&KEY_B) && !g->tutorial_page) {
            /* Leave the primer from page one without paging through it. */
            g->tutorial_seen=1;
            g->phase=OVERWORLD;
        } else if (keys&(KEY_A|KEY_RIGHT)) g->tutorial_page++;""")])

face_old = '''    Color palette[]={0,RGB(6,6,5),RGB(28,22,13),WHITE,RGB(12,8,5),GOLD};
    for(int row=0;row<9;row++)
        for(int col=0;col<9;col++){
            char ch=face[row][col];
            if(ch!='0') pixel(x+col,y+row,palette[ch-'0']);
        }
}'''

face_new = '''    /* The marker is a miniature of the walker, so it reads the same outfit
       slots the map sprite and the outfitter's mirror read. */
    static const Color caps[]={RGB(24,10,6),RGB(26,21,12),RGB(8,15,22)};
    static const Color bands[]={RGB(31,17,8),RGB(13,14,8),RGB(15,21,27)};
    static const Color shirts[]={RGB(8,17,20),RGB(21,9,13),RGB(13,19,9),RGB(25,16,7)};
    Color hair=game_state.hair==2?RGB(19,11,6):RGB(7,7,8);
    Color cap=caps[game_state.hat],band=bands[game_state.hat];
    Color palette[]={0,RGB(6,6,5),RGB(28,22,13),RGB(20,15,9),hair,shirts[game_state.shirt],GOLD};
    for(int row=0;row<9;row++)
        for(int col=0;col<9;col++){
            char ch=face[row][col];
            if(ch!='0') pixel(x+col,y+row,palette[ch-'0']);
        }
    if(game_state.hair==2) pixel(x+8,y+5,hair);
    else if(game_state.hair==1) { pixel(x,y+5,hair); pixel(x+8,y+5,hair); }
    if(game_state.hat==0) { rect(x,y,9,1,cap); rect(x+1,y+1,7,1,band); }
    else if(game_state.hat==1) { rect(x+2,y,5,1,cap); rect(x,y+1,9,1,band); }
    else { rect(x+1,y,7,1,band); rect(x,y+1,9,1,cap); }
    if(game_state.gender==1) pixel(x+4,y+5,RGB(29,17,14));
}'''

patch("src/game/overworld_art.h", [(face_old, face_new)])
print("second batch patched")
