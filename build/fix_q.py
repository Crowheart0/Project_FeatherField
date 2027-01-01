from pathlib import Path

p = Path("src/game/guide_art.h")
t = p.read_text(encoding="utf-8")
old = 'text(18,126,"OLD FEN: WHICH WATER TONIGHT?",GOLD,1);'
new = 'text(18,126,"WHICH WATER TONIGHT, BIRDER?",GOLD,1);'
assert old in t
p.write_text(t.replace(old, new, 1), encoding="utf-8")
print("question shortened")
