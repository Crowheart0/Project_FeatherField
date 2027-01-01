from pathlib import Path

def patch(path, pairs):
    p = Path(path)
    t = p.read_text(encoding="utf-8")
    for old, new in pairs:
        assert old in t, (path, old[:50])
        t = t.replace(old, new, 1)
    p.write_text(t, encoding="utf-8")

# 1. arrow glyphs + macros
patch("src/game/font.h", [(
"""static const unsigned char font_at[7] = {14,17,23,21,23,16,14};""",
"""static const unsigned char font_at[7] = {14,17,23,21,23,16,14};
/* Direction arrows reuse four control codes, so no letter slot is spent and
   every on-screen hint can name the pad instead of the word ARROWS. */
static const unsigned char font_arrow_up[7]    = {4,14,31,4,4,4,4};
static const unsigned char font_arrow_down[7]  = {0,4,4,4,31,14,4};
static const unsigned char font_arrow_left[7]  = {0,24,28,31,28,24,0};
static const unsigned char font_arrow_right[7] = {0,3,7,31,7,3,0};
#define GLYPH_UP "\\x18"
#define GLYPH_DOWN "\\x19"
#define GLYPH_LEFT "\\x1A"
#define GLYPH_RIGHT "\\x1B"
#define GLYPH_UD "\\x18\\x19"
#define GLYPH_LR "\\x1B\\x1A"
#define GLYPH_ALL "\\x18\\x19\\x1B\\x1A\"""")])

# 2. text() dispatch
patch("src/game/game.c", [(
"""            else if(ch=='@') bits=font_at[row];""",
"""            else if(ch=='@') bits=font_at[row];
            else if(ch==0x18) bits=font_arrow_up[row];
            else if(ch==0x19) bits=font_arrow_down[row];
            else if(ch==0x1A) bits=font_arrow_left[row];
            else if(ch==0x1B) bits=font_arrow_right[row];""")])

# 3. hint strings: arrows instead of the word ARROWS
patch("src/game/gift_art.h", [(
'''notebook_footer(count>1?"ARROWS BROWSE":"","B / ESC BACK");''',
'''notebook_footer(count>1?GLYPH_LR " BROWSE":"","B / ESC BACK");''')])

patch("src/game/guide_art.h", [
 ('''   :(step==2?"ARROWS PICK  A REPLY":"A NEXT  B BACK")),''',
  '''   :(step==2?GLYPH_UD " PICK  A REPLY":"A NEXT  B BACK")),'''),
 ('''notebook_footer("UP/DOWN ROW  L/R PICK","A / ENTER WEAR");''',
  '''notebook_footer(GLYPH_UD " ROW  " GLYPH_LR " PICK","A / ENTER WEAR");'''),
 ('''notebook_footer("UP/DOWN PICK  A OPEN","B / ESC BACK");''',
  '''notebook_footer(GLYPH_UD " PICK  A OPEN","B / ESC BACK");'''),
 ('''"WALK WITH ARROWS. A TALKS TO A GUIDE OR APPROACHES A WILD BIRD AT A PERCH. Z ALSO WORKS FOR A. X ALSO WORKS FOR B.",''',
  '''"WALK WITH " GLYPH_ALL ". A TALKS TO A GUIDE OR APPROACHES A WILD BIRD AT A PERCH. Z ALSO WORKS FOR A. X ALSO WORKS FOR B.",'''),
 ('''"LEFT/RIGHT CHANGES HABITAT. UP/DOWN PICKS A BIRD. A RAISES THE GLASSES. FOLLOW THE CALL OR ACTIVITY CUE AND PAN WITH ARROWS.",''',
  '''"LEFT/RIGHT CHANGES HABITAT. UP/DOWN PICKS A BIRD. A RAISES THE GLASSES. FOLLOW THE CALL OR ACTIVITY CUE AND PAN WITH " GLYPH_ALL ".",'''),
 ('''"HALF YOUR BIRDS TAKE FLIGHT. HOLD ARROWS TO CENTER THE BIRD. PRESS A WHEN THE FRAME IS GREEN.",''',
  '''"HALF YOUR BIRDS TAKE FLIGHT. HOLD " GLYPH_ALL " TO CENTER THE BIRD. PRESS A WHEN THE FRAME IS GREEN.",'''),
])

patch("src/game/game.c", [
 ('''text(7,151,game_state.flock_ticks?"A SNAP FLOCK   B REST   SEL GUIDE":"ARROWS PICK  A WATCH  B REST  SEL GUIDE",PAPER,1);''',
  '''text(7,151,game_state.flock_ticks?"A SNAP FLOCK   B REST   SEL GUIDE":GLYPH_UD " PICK  A WATCH  B REST  SEL GUIDE",PAPER,1);'''),
 ('''text(7,116,"ARROWS MOVE - FIND THE BIRD",INK,1);''',
  '''text(7,116,GLYPH_ALL " MOVE - FIND THE BIRD",INK,1);'''),
 ('''text(7,151,burst?"ARROWS FIND  A WATCH  ENTER BURST":"ARROWS FIND   A WATCH   B BACK",PAPER,1);''',
  '''text(7,151,burst?GLYPH_ALL " FIND  A WATCH  ENTER BURST":GLYPH_ALL " FIND   A WATCH   B BACK",PAPER,1);'''),
 ('''rect(0,148,240,12,INK);text(8,151,"ARROWS AIM   A LOCK   B CANCEL",PAPER,1);''',
  '''rect(0,148,240,12,INK);text(8,151,GLYPH_ALL " AIM   A LOCK   B CANCEL",PAPER,1);'''),
 # 4. title footer must name the keys that actually work at the cover
 ('''text_center(151,"ARROWS PICK   Z GO   R LOAD",MUTED,1);''',
  '''text_center(151,GLYPH_UD " PICK   A GO   R LOAD",MUTED,1);'''),
 ('''text_center(58,"ARROWS MOVE   Z TALK   X ROUTES",PAPER,1);''',
  '''text_center(58,GLYPH_ALL " MOVE   A TALK   X ROUTES",PAPER,1);'''),
 # 5. keepsake counter and the ON chip share one right edge
 ('''                text(190,y+3,on?"ON":"OFF",on?GREEN:MUTED);''',
  '''                int w=(on?2:3)*6;
                text(226-w,y+3,on?"ON":"OFF",on?GREEN:MUTED);'''),
])

# 6. map sprite face in the route book follows the outfit
patch("src/game/overworld_art.h", [(
"""static void route_face(int x,int y) {
    static const char face[9][10]={
        "011111110",
        "111111111",
        "122222221",
        "123222321",
        "122222221",
        "122444221",
        "022222220",
        "001111100",
        "001151100",
    };
    Color palette[]={0,RGB(6,6,5),RGB(28,22,13),WHITE,RGB(12,8,5),GOLD};
    for(int row=0;row<9;row++)
        for(int col=0;col<9;col++){
            char ch=face[row][col];
            if(ch!='0') pixel(x+col,y+row,palette[ch-'0']);
        }
}""",
"""static void route_face(int x,int y) {
    static const char face[9][10]={
        "011111110",
        "111111111",
        "122222221",
        "123222321",
        "122222221",
        "122444221",
        "022222220",
        "001111100",
        "001551100",
    };
    /* The marker is a miniature of the walker, so it reads the same outfit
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
}""")])

# 7. tutorial leaves on B from the first page, and the footer says so
patch("src/game/guide_rules.h", [(
"""    if (g->phase==TUTORIAL) {
        if ((keys&KEY_START) || (g->tutorial_page==5 && (keys&(KEY_A|KEY_RIGHT)))) {
            g->tutorial_seen=1;
            g->phase=OVERWORLD;
        } else if (keys&(KEY_A|KEY_RIGHT)) g->tutorial_page++;
        else if ((keys&(KEY_B|KEY_LEFT)) && g->tutorial_page) g->tutorial_page--;
        else return 0;
        return 1;
    }""",
"""    if (g->phase==TUTORIAL) {
        if ((keys&KEY_START) || (g->tutorial_page==5 && (keys&(KEY_A|KEY_RIGHT)))) {
            g->tutorial_seen=1;
            g->phase=OVERWORLD;
        } else if ((keys&KEY_B) && !g->tutorial_page) {
            /* Leave the primer from page one without paging through it. */
            g->tutorial_seen=1;
            g->phase=OVERWORLD;
        } else if (keys&(KEY_A|KEY_RIGHT)) g->tutorial_page++;
        else if ((keys&(KEY_B|KEY_LEFT)) && g->tutorial_page) g->tutorial_page--;
        else return 0;
        return 1;
    }""")])

patch("src/game/guide_art.h", [(
'''    text(84,127,page==5?"A TO START WALKING":"LEFT BACK / RIGHT NEXT",MUTED,1);
    notebook_footer(page==5?"A FINISH":"A NEXT PAGE","ENTER SKIP");''',
'''    text(84,127,page==5?"A TO START WALKING":"LEFT BACK / RIGHT NEXT",MUTED,1);
    notebook_footer(page==5?"A FINISH":"A NEXT PAGE",page?"ENTER SKIP":"B / ENTER LEAVE");''')])

print("patched six items")
