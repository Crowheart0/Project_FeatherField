from pathlib import Path
p = Path('src/game/game.c')
t = p.read_text(encoding='utf-8')
old = '            else if(game_state.phase==ROUTES) route_update();\n'
new = ('            else if(game_state.phase==ROUTES) route_update();\n'
       '            else if(game_state.phase==NPC_DIALOG) guide_page_update();\n')
assert old in t, 'anchor'
if 'guide_page_update();' not in t.split('else redraw();')[0]:
    t = t.replace(old, new, 1)
    p.write_text(t, encoding='utf-8')
    print('wired guide_page_update')
else:
    print('already wired')
