from pathlib import Path

def patch(path, pairs):
    p = Path(path)
    t = p.read_text(encoding="utf-8")
    for old, new in pairs:
        assert old in t, (path, old[:60])
        t = t.replace(old, new, 1)
    p.write_text(t, encoding="utf-8")
    print("patched", path)

# state + constants
patch("src/game/rules.h", [
    ("uint32_t sea_gift, sea_route;   /* 0 inner channel, 1 open water */",
     "uint32_t sea_gift, sea_route;   /* 0 inner channel, 1 open water */\n"
     "    uint32_t sea_event, sea_event_clock; /* 0 none, 3 dinghy, 4 dolphins */"),
    ("SEA_PAN_STEP=6, FINALE_TICKS=260 };",
     "SEA_PAN_STEP=6, SEA_EVENT_AT=420, SEA_EVENT_TICKS=240, FINALE_TICKS=260 };"),
])

# trigger and session reset
patch("src/game/rules.c", [
    ("        g->sea_clock=0;g->sea_count=0;g->sea_spawn=g->sea_day==3?180u:24u;",
     "        g->sea_clock=0;g->sea_count=0;g->sea_spawn=g->sea_day==3?180u:24u;\n"
     "        g->sea_event=0;g->sea_event_clock=0;"),
    ("""        g->sea_clock++;
        if((held&(KEY_LEFT|KEY_RIGHT)) && (g->sea_clock&3u)==0) {""",
     """        g->sea_clock++;
        /* One small thing every crossing: a cut-loose dinghy in the channel,
           dolphins riding the bow out on the open water. */
        if (!g->sea_event && g->sea_clock==SEA_EVENT_AT) {
            g->sea_event = g->sea_route==1 ? 4u : 3u;
            g->sea_event_clock = g->sea_clock+SEA_EVENT_TICKS;
            g->score += g->sea_event==3u ? 2u : 3u;
            if (g->sea_event==4u && g->sea_spawn>24u) g->sea_spawn-=24u;
            sound(g,FX_SURF);
        }
        if((held&(KEY_LEFT|KEY_RIGHT)) && (g->sea_clock&3u)==0) {"""),
])

# art: the dinghy and the dolphins, plus a one-line caption
patch("src/game/seawatch_art.h", [
    ("""static void sea_popup(void) {""",
     """static int sea_event_live(void) {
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
static void sea_popup(void) {"""),
    ("""        seawatch_hud();
        sea_thought();""",
     """        seawatch_hud();
        sea_event_art();
        sea_event_line();
        sea_thought();"""),
])
