from pathlib import Path

p = Path("src/game/seawatch_art.h")
t = p.read_text(encoding="utf-8")

start = t.index("static void sea_event_art(void) {")
end = t.index("static void sea_event_line(void) {")

new = '''static void sea_event_art(void) {
    if (!sea_event_live()) return;
    int r=sea_view_r(),cx=sea_view_x(),cy=SEA_CENTER_Y;
    /* Little masks, drawn two pixels a block so they read at 240x160. */
    static const char (*dinghy)[15]=0;
    if (game_state.sea_event==3u) {          /* a dinghy, cut loose */
        static const char hull[7][15]={
            "..............",
            "......#.......",
            "......#...#...",
            "......#..###..",
            "..2222222222..",
            "..1222222221..",
            "...11111111..."};
        Color trim=RGB(28,21,11),hullc=RGB(16,11,7),shadow=RGB(8,7,5);
        int px=cx-14,py=cy+14;
        for (int j=0;j<7;j++) for (int i=0;i<14;i++) {
            char ch=hull[j][i];
            if (ch==' ') continue;
            Color c = ch=='#' ? trim : ch=='2' ? hullc : shadow;
            sea_bird_block(px+i*2,py+j*2,2,r,c);
        }
        (void)dinghy;
    } else {                                  /* dolphins off the bow */
        static const char arc[3][6]={
            "..##..",
            ".####.",
            "##..##"};
        Color back=RGB(9,12,14),wet=RGB(26,29,30);
        for (int i=0;i<3;i++) {
            int px=cx-27+i*26,py=cy+14+((i&1)?6:0);
            for (int j=0;j<3;j++) for (int k=0;k<6;k++) {
                if (arc[j][k]!='#') continue;
                Color c = (j==0)?wet:back;
                sea_bird_block(px+k*2,py+j*2,2,r,c);
            }
            sea_bird_block(px,py+7,2,r,RGB(21,25,26));   /* a wet wake */
            sea_bird_block(px+6,py+7,2,r,RGB(21,25,26));
        }
    }
}
'''

t = t[:start] + new + t[end:]
p.write_text(t, encoding="utf-8")
print("event art redrawn")
