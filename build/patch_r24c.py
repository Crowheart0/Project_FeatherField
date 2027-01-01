from pathlib import Path

p = Path("src/game/guide_art.h")
t = p.read_text(encoding="utf-8")

old = '''    } else if (step==2) {
        text(50,98,local_talk[id].question,INK,1);
        guide_reply_update();'''
new = '''    } else if (sea_talk && step==2) {
        /* The boatman's briefing keeps its reply rows below one short line,
           so the prompt never runs under the choices. */
        text(50,98,local_talk[id].question,INK,1);
        for (unsigned j=0;j<2;j++) {
            int y=112+(int)j*12;
            if (game_state.reply==j) rect(7,y-2,224,11,district_inks[id/3]);
            text(13,y,local_talk[id].choices[j],game_state.reply==j?WHITE:INK,1);
        }
        text(50,139,GLYPH_LR " PICKS   A CONFIRMS",RGB(12,14,12),1);
    } else if (step==2) {
        text(50,98,local_talk[id].question,INK,1);
        guide_reply_update();'''
assert old in t
t = t.replace(old, new, 1)

old2 = '''                             :(step==2?GLYPH_UD " PICK  A REPLY":"A NEXT  B BACK")),
                    reward?"ENTER SKIP":"ENTER SURVEY");'''
new2 = '''                             :(step==2?(sea_talk?GLYPH_LR " PICK  A REPLY":GLYPH_UD " PICK  A REPLY"):"A NEXT  B BACK")),
                    reward?"ENTER SKIP":(sea_talk?"ENTER SAILS":"ENTER SURVEY"));'''
assert old2 in t
t = t.replace(old2, new2, 1)
p.write_text(t, encoding="utf-8")
print("sea reply layout patched")
