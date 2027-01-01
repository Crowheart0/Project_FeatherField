"""Swap four duplicate songbirds for raptors, keeping cost/rarity/time."""
from pathlib import Path

sp = Path("src/game/species_data.h")
lines = sp.read_text(encoding="utf-8").split("\n")

# name -> (new line template with the original trailing numbers reused)
targets = {
    "TREE SPARROW": ('BLACK KITE', 'MILVUS MIGRANS',
                     'A FORKED TAIL TILTS IN THE UPDRAFT'),
    "WHITE WAGTAIL": ('PEREGRINE FALCON', 'FALCO PEREGRINUS',
                      'A SLATE BACK AND A BARBED STOOP'),
    "YELLOW-BELLIED TIT": ('EURASIAN SPARROWHAWK', 'ACCIPITER NISUS',
                           'SHORT ROUND WINGS THREAD THE WOOD'),
    "LADY AMHERST PHEASANT": ('WHITE-TAILED EAGLE', 'HALIAEETUS ALBICILLA',
                              'A WHITE WEDGE TRAILS A DARK BODY'),
}

changed = 0
for i, line in enumerate(lines):
    body = line.strip()
    if not body.startswith('{"'):
        continue
    name = body[2:].split('"')[0]
    if name not in targets:
        continue
    nums = line.rsplit(',', 3)          # keep ", cost, rarity, time},"
    tail = "," + nums[1] + "," + nums[2] + "," + nums[3]
    new_name, latin, desc = targets[name]
    lines[i] = '    {"%s", "%s", "%s"%s' % (new_name, latin, desc, tail)
    changed += 1

assert changed == 4, changed
sp.write_text("\n".join(lines), encoding="utf-8")
print("raptors swapped:", changed)
