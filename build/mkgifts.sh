#!/bin/bash
cd "/mnt/d/files/OS/final/524030910003_王练文_Project/524030910003_王练文_Project"
python3 - <<'PYEOF'
from pathlib import Path
s = Path('src/game/preview.c').read_text()
s = s.replace('if(game_state.phase!=FRAMING) exit(1);', 'if(0) exit(1);')
Path('build/preview2.c').write_text(s)
print('patched preview')
PYEOF
gcc -std=c99 -O2 -funsigned-char -Isrc/game -Ibuild/game_assets build/preview2.c src/game/rules.c -o build/preview2.exe 2>&1 | grep -E 'error' | head -5
mkdir -p build/prevshots
./build/preview2.exe build/prevshots 2>&1 | tail -3
ls build/prevshots | head -20
