from pathlib import Path
import re

src = (Path("src/game/preview.c")).read_text(encoding="utf-8")
anchor = '    game_state.phase=PAUSE;game_state.menu_row=4;game_state.menu_screen=0;redraw();save(dir,"pause-keepsakes");'
assert anchor in src
extra = anchor + '''
    game_state.phase=PLAY;game_state.badge_banner_ticks=150;game_state.badge_banner_id=0;
    redraw();save(dir,"badge-banner");'''
Path("build/prev_badge.c").write_text(src.replace(anchor, extra, 1), encoding="utf-8")
print("preview copy ready")
