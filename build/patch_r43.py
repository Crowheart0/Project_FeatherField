from pathlib import Path

p = Path("src/game/world_life.h")
t = p.read_text(encoding="utf-8")

helpers = """static void world_pixel(int x,int y,Color c) {
    if(y>=16) pixel(x,y,c);
}
static void world_line(int x,int y,int x2,int y2,Color c) {
    int dx=x2>x?x2-x:x-x2, sx=x<x2?1:-1;
    int dy=y2>y?y-y2:y2-y, sy=y<y2?1:-1,err=dx+dy;
    for(;;) { int e; world_pixel(x,y,c); if(x==x2&&y==y2) break;
        e=err+err; if(e>=dy) {err+=dy;x+=sx;} if(e<=dx) {err+=dx;y+=sy;}
    }
}
"""
marker = "static void world_landmarks(unsigned map) {"
assert marker in t
t = t.replace(marker, helpers + marker, 1)

# Clip every drawing call in this file below the persistent title bar.
t = t.replace("pixel(", "world_pixel(")
t = t.replace("line(", "world_line(")
# Repair the helper bodies and names mangled by the blanket replacement.
t = t.replace("world_world_pixel(", "world_pixel(")
t = t.replace("static void world_world_line(", "static void world_line(")
t = t.replace("int e; world_pixel(x,y,c);", "int e; world_pixel(x,y,c);")

# second pass fixes line definition / calls like "world_line(" inside helpers
t = t.replace("world_world_line(", "world_line(")
t = t.replace("static void world_world_pixel(", "static void world_pixel(")
p.write_text(t, encoding="utf-8")
print("world_life clipped")
