"""Fix the raptor rows with the original cost/rarity/time values."""
from pathlib import Path

sp = Path("src/game/species_data.h")
text = sp.read_text(encoding="utf-8")

rows = {
 'BLACK KITE': '    {"BLACK KITE", "MILVUS MIGRANS", "A FORKED TAIL TILTS IN THE UPDRAFT", 1,2,1},',
 'PEREGRINE FALCON': '    {"PEREGRINE FALCON", "FALCO PEREGRINUS", "A SLATE BACK AND A BARBED STOOP", 3,7,0},',
 'EURASIAN SPARROWHAWK': '    {"EURASIAN SPARROWHAWK", "ACCIPITER NISUS", "SHORT ROUND WINGS THREAD THE WOOD", 2,4,1},',
 'WHITE-TAILED EAGLE': '    {"WHITE-TAILED EAGLE", "HALIAEETUS ALBICILLA", "A WHITE WEDGE TRAILS A DARK BODY", 3,7,2},',
}

lines = text.split("\n")
for i, line in enumerate(lines):
    body = line.strip()
    if not body.startswith('{"'):
        continue
    name = body[2:].split('"')[0]
    if name in rows:
        lines[i] = rows[name]
sp.write_text("\n".join(lines), encoding="utf-8")
for name in rows:
    print(name, "ok")
