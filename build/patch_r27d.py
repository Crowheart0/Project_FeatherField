from pathlib import Path

p = Path("src/game/seawatch_art.h")
t = p.read_text(encoding="utf-8")

old = """    } else {                                        /* dolphins off the bow */
        for (int i=0;i<3;i++) {
            int ex=50+age/2+i*30,ey=104+((i&1)?4:0);
            int dx=sx-ex,dy=sy-ey;
            if (dy<0||dy>2) continue;
            int arc = dy==0 ? 2 : dy==1 ? 5 : 8;
            if (dx<0||dx>7) continue;
            int bit=(1<<(7-dx));
            if (arc&bit) { *out = dy==0 ? RGB(26,29,30) : RGB(9,12,14); return 1; }
        }
    }"""
new = """    } else {                                        /* dolphins off the bow */
        static const char fin[4][10]={
            "...##.....",
            "..####....",
            ".######...",
            "########.."};
        for (int i=0;i<3;i++) {
            int ex=48+age/2+i*28,ey=100+((i&1)?5:0);
            int dx=sx-ex,dy=sy-ey;
            if (dy<0||dy>3||dx<0||dx>9) continue;
            if (fin[dy][dx]!='#') continue;
            *out = dy==0 ? RGB(24,28,30) : dy==1 ? RGB(18,22,25) : RGB(12,16,18);
            return 1;
        }
    }"""
assert old in t
p.write_text(t.replace(old, new, 1), encoding="utf-8")
print("dolphin fins redrawn")
