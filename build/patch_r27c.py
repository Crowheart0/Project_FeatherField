from pathlib import Path

p = Path("src/game/seawatch_art.h")
t = p.read_text(encoding="utf-8")

old_hook = """    int cx=sea_view_x(),cy=SEA_CENTER_Y,r=sea_view_r();
    if (!sea_in_circle(sx-cx,sy-cy,r)) return INK;"""
new_hook = """    int cx=sea_view_x(),cy=SEA_CENTER_Y,r=sea_view_r();
    if (!sea_in_circle(sx-cx,sy-cy,r)) return INK;
    Color ev; if (sea_event_at(sx,sy,&ev)) return ev;"""
assert old_hook in t
t = t.replace(old_hook, new_hook, 1)

helper = """
/* A dinghy drifting down the channel or dolphins breaking the surface: both
   live in the water itself, at plate coordinates, so they belong to the sea
   instead of riding along with the scope. */
static int sea_event_at(int sx,int sy,Color *out) {
    if (!game_state.sea_event || game_state.sea_clock>=game_state.sea_event_clock) return 0;
    int age=(int)game_state.sea_clock
           -(int)(game_state.sea_event_clock-SEA_EVENT_TICKS);
    if (age<0) return 0;
    if (game_state.sea_event==3u) {                 /* a dinghy, cut loose */
        static const char hull[5][11]={
            ".....#....",
            "....##..##",
            "..2222222.",
            "..1222221.",
            "...11111.."};
        int ex=214-age/2,ey=103;
        for (int j=0;j<5;j++) for (int i=0;i<10;i++) {
            char ch=hull[j][i];
            if (ch=='.'||ch==' ') continue;
            if (sx==ex+i && sy==ey+j) {
                *out = ch=='#' ? RGB(28,21,11) : ch=='2' ? RGB(16,11,7) : RGB(8,7,5);
                return 1;
            }
        }
        if (sx>=ex+2 && sx<=ex+9 && sy==ey+3) { *out=RGB(21,25,26); }
    } else {                                        /* dolphins off the bow */
        for (int i=0;i<3;i++) {
            int ex=40+age/3+i*34,ey=104+((i&1)?4:0);
            int dx=sx-ex,dy=sy-ey;
            if (dy<0||dy>2) continue;
            int arc = dy==0 ? 2 : dy==1 ? 5 : 8;
            if (dx<0||dx>7) continue;
            int bit=(1<<(7-dx));
            if (arc&bit) { *out = dy==0 ? RGB(26,29,30) : RGB(9,12,14); return 1; }
        }
    }
    return 0;
}
"""
anchor = "static int sea_event_live(void) {"
assert anchor in t
t = t.replace(anchor, helper + anchor, 1)
p.write_text(t, encoding="utf-8")
print("sea events now live in the water")
