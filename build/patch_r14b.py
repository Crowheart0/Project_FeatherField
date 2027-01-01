from pathlib import Path

p = Path("src/game/guide_art.h")
t = p.read_text(encoding="utf-8")

old1 = "    unsigned pl=8;while(*port++){pl+=6;}"
new1 = "    unsigned pl=8;for(const char *q=port;*q;q++)pl+=6;"
old2 = "    unsigned dl=150;while(*port++){dl+=6;}"
new2 = "    unsigned dl=150;for(const char *q=port;*q;q++)dl+=6;"

assert old1 in t and old2 in t
t = t.replace(old1, new1, 1).replace(old2, new2, 1)
p.write_text(t, encoding="utf-8")
print("fixed pointer reuse in sea_port_screen")
