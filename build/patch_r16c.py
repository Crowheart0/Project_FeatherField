from pathlib import Path

p = Path("src/game/rules.c")
t = p.read_text(encoding="utf-8")
pairs = [
    ("static unsigned sea_pick(unsigned seed,unsigned day) {",
     "static unsigned sea_pick(unsigned seed,unsigned day,unsigned route) {"),
    ("    if(game_state.sea_route==1)return offshore[seed&15u];\n    if(game_state.sea_route==0)return inshore[seed&15u];",
     "    if(route==1)return offshore[seed&15u];\n    if(route==0)return inshore[seed&15u];"),
    ("sea_pick(r>>24,g->sea_day);",
     "sea_pick(r>>24,g->sea_day,g->sea_route);"),
]
for old, new in pairs:
    assert old in t, old[:50]
    t = t.replace(old, new, 1)
p.write_text(t, encoding="utf-8")
print("sea_pick now takes the route")
