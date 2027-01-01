from pathlib import Path

p = Path("src/game/seawatch_art.h")
t = p.read_text(encoding="utf-8")

event_code = '''static int sea_event_live(void) {
    return game_state.sea_event && game_state.sea_clock<game_state.sea_event_clock;
}
static void sea_event_art(void) {
    if (!sea_event_live()) return;
    int r=sea_view_r(),cx=sea_view_x(),cy=SEA_CENTER_Y;
    if (game_state.sea_event==3u) {          /* a dinghy, cut loose */
        Color hull=RGB(19,15,10),trim=RGB(26,20,12);
        int px=cx-34,py=cy+30;
        for (int i=0;i<14;i++) sea_bird_block(px+i,py+(i&1),1,r,hull);
        for (int i=0;i<14;i++) sea_bird_block(px+i,py-1,1,r,trim);
        sea_bird_block(px+6,py-6,1,r,trim);
        sea_bird_block(px+7,py-7,1,r,hull);
        sea_bird_block(px+13,py-2,1,r,trim);  /* a rope over the side */
    } else {                                  /* dolphins off the bow */
        Color back=RGB(11,14,17),wet=RGB(24,27,28);
        for (int i=0;i<3;i++) {
            int px=cx-26+i*24,py=cy+18+((i&1)?4:0);
            sea_bird_block(px,py,1,r,back);
            sea_bird_block(px+1,py-1,1,r,wet);
            sea_bird_block(px+2,py-2,1,r,wet);
            sea_bird_block(px+3,py-1,1,r,back);
            sea_bird_block(px+4,py,1,r,back);
        }
    }
}
static void sea_event_line(void) {
    if (!sea_event_live()) return;
    text_center(124,game_state.sea_event==3u?"A DINGHY CUT LOOSE":"DOLPHINS OFF THE BOW",GOLD,1);
}
static void sea_popup(void) {'''

old_call = """    seawatch_hud();
    sea_thought();"""
new_call = """    seawatch_hud();
    sea_event_art();
    sea_event_line();
    sea_thought();"""

assert "static void sea_popup(void) {" in t
t = t.replace("static void sea_popup(void) {", event_code, 1)
assert old_call in t
t = t.replace(old_call, new_call, 1)
p.write_text(t, encoding="utf-8")
print("seawatch art patched")
