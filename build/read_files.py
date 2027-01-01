from pathlib import Path

for f, rng in [('scripts/package.py', None), ('scripts/check_reproduction.py', None),
               ('src/kernel/main.c', None), ('src/game/rules.h', None),
               ('src/game/guide_rules.h', (60, 125)), ('src/game/rules.c', (1, 60)),
               ('src/game/overworld_art.h', (395, 560)),
               ('scripts/generate_resources.py', None), ('scripts/build.py', None)]:
    p = Path(f)
    lines = p.read_text(encoding='utf-8').splitlines()
    print('=' * 20, f, len(lines))
    if rng:
        for i in range(rng[0] - 1, min(rng[1], len(lines))):
            print(f'{i+1}: {lines[i]}')
    else:
        for i, l in enumerate(lines, 1):
            print(f'{i}: {l}')
