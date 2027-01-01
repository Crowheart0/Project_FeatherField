#!/bin/bash
cd "/mnt/d/files/OS/final/524030910003_王练文_Project/524030910003_王练文_Project"
python3 - <<'PYEOF'
from pathlib import Path
s = Path('src/game/preview.c').read_text()
s = s.replace('if(game_state.phase!=FRAMING) exit(1);', 'if(0) exit(1);')
s = s.replace('game_state.phase=GIFTS;game_state.menu_row=0;redraw();save(dir,"gifts");',
              'game_state.phase=GIFTS;game_state.sea_gift=1;game_state.menu_row=REGION_COUNT+1;'
              'redraw();save(dir,"gifts-bell");')
Path('build/preview3.c').write_text(s)
PYEOF
gcc -std=c99 -O2 -funsigned-char -Isrc/game -Ibuild/game_assets build/preview3.c src/game/rules.c -o build/preview3.exe 2>&1 | grep -E 'error' | head -5
mkdir -p build/bellshots
./build/preview3.exe build/bellshots >/dev/null 2>&1
ls build/bellshots | grep -E 'gift|sea-port'
python3 scripts/build.py 2>&1 | tail -2
