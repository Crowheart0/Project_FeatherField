from pathlib import Path

p = Path("src/game/font.h")
t = p.read_text(encoding="utf-8")
old = "static const unsigned char font_arrow_left[7]  = {0,24,28,31,28,24,0};\nstatic const unsigned char font_arrow_right[7] = {0,3,7,31,7,3,0};"
new = "static const unsigned char font_arrow_left[7]  = {0,8,12,31,12,8,0};\nstatic const unsigned char font_arrow_right[7] = {0,2,6,31,6,2,0};"
assert old in t
p.write_text(t.replace(old, new, 1), encoding="utf-8")
print("thin left/right arrows")
