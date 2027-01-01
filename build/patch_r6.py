from pathlib import Path

g = Path('src/game/game.c')
t = g.read_text(encoding='utf-8')

old = (
    'static void badge_banner(void) {\n'
    '    if (!game_state.badge_banner_ticks) return;\n'
    '    rect(0,98,240,11,GOLD);\n'
    '    text(7,100,"BADGE",INK,1);\n'
    '    text(48,100,campaign_badge_name(game_state.badge_banner_id),INK,1);\n'
    '}'
)
new = (
    'static void badge_banner(void) {\n'
    '    if (!game_state.badge_banner_ticks) return;\n'
    '    /* A fixed strip under the map title: it never slides over the caption\n'
    '       and never shares that strip, so the two cannot alternate and flicker. */\n'
    '    rect(0,16,240,13,INK);\n'
    '    rect(0,28,240,1,GOLD);\n'
    '    text(7,19,"NEW BADGE",GOLD,1);\n'
    '    text(66,19,campaign_badge_name(game_state.badge_banner_id),WHITE,1);\n'
    '}'
)
assert old in t, 'banner anchor'
t = t.replace(old, new, 1)

old2 = '            else if(game_state.phase==TITLE) title_frame();\n            else redraw();'
new2 = ('            else if(game_state.phase==TITLE) title_frame();\n'
        '            else if(game_state.phase==ROUTES) route_update();\n'
        '            else redraw();')
assert old2 in t, 'dispatch anchor'
t = t.replace(old2, new2, 1)
g.write_text(t, encoding='utf-8')
print('game.c patched')

r = Path('src/game/rules.c')
s = r.read_text(encoding='utf-8')
oldn = '    static const uint8_t night[16]={36,38,36,38,36,38,36,38,36,38,36,38,36,38,37,37};'
newn = ('    /* Night stations: fewer birds, and almost all petrels. The storm-petrels\n'
        '       and Bulwer\'s petrel are the regular night birds; the shearwater is\n'
        '       the odd exception, not the rule. */\n'
        '    static const uint8_t night[16]={37,37,37,37,37,37,37,36,37,37,37,37,37,37,36,38};')
assert oldn in s, 'night anchor'
s = s.replace(oldn, newn, 1)

olds = ('        else { sea_spawn(g); g->random_state=g->random_state*1664525u+1013904223u;\n'
        '               g->sea_spawn=g->sea_day==3?240+(g->random_state&127u):55+(g->random_state&63u); }')
news = ('        else { sea_spawn(g); g->random_state=g->random_state*1664525u+1013904223u;\n'
        '               /* Night is a quieter watch: about a third of the day rate. */\n'
        '               g->sea_spawn=g->sea_day==3?420+(g->random_state&255u):55+(g->random_state&63u); }')
assert olds in s, 'spawn anchor'
s = s.replace(olds, news, 1)
s = s.replace('g->sea_spawn=g->sea_day==3?180u:24u;', 'g->sea_spawn=g->sea_day==3?300u:24u;', 1)
r.write_text(s, encoding='utf-8')
print('rules.c patched')
