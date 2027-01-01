from pathlib import Path

p = Path("src/game/seawatch_art.h")
t = p.read_text(encoding="utf-8")

old_start = t.index("    } else {                                        /* dolphins off the bow */")
old_end = t.index("    return 0;\n}", old_start)
old = t[old_start:old_end]
new = """    } else {                                        /* dolphins off the bow */
        static const char back[5][9]={
            "..###....",
            "..####...",
            ".######..",
            "#########",
            ".##...##."};
        for (int i=0;i<3;i++) {
            int ex=52+age/2+i*26,ey=96+((i&1)?6:0);
            int dx=(sx-ex)/2,dy=(sy-ey)/2;
            if (dy<0||dy>4||dx<0||dx>8) continue;
            if (back[dy][dx]!='#') continue;
            *out = dy==0 ? RGB(31,31,30) : dy==1 ? RGB(26,29,30)
                 : dy==2 ? RGB(18,22,25) : RGB(11,14,17);
            return 1;
        }
    }
"""
p.write_text(t[:old_start] + new + t[old_end:], encoding="utf-8")
print("dolphins enlarged")
