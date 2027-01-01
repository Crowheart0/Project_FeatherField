from pathlib import Path

p = Path("src/game/overworld_art.h")
t = p.read_text(encoding="utf-8")

old1 = "        text(47,109,guide->guide,INK,1);text(75,109,guide->role,shade,1);"
new1 = ("        text(47,109,guide->guide,INK,1);\n"
        "        { int gx=47;for(const char*q=guide->guide;*q;q++)gx+=6;\n"
        "          text(gx+4,109,guide->role,shade,1); }")

old2 = "            else {text(7,121,guide->guide,INK,1);text(34,121,guide->role,shade,1);}"
new2 = ("            else {text(7,121,guide->guide,INK,1);\n"
        "                  int gx=7;for(const char*q=guide->guide;*q;q++)gx+=6;\n"
        "                  text(gx+5,121,guide->role,shade,1);}")

assert old1 in t and old2 in t
t = t.replace(old1, new1, 1).replace(old2, new2, 1)
p.write_text(t, encoding="utf-8")
print("role offset dynamic")
