"""Round AC: rebuild the raptor template and give them raptor palettes."""
from pathlib import Path
import re

art = Path("src/game/bird_art.h")
t = art.read_text(encoding="utf-8")

start = t.index("static int is_raptor(int id)")
end = t.index("static void bird_pixels(Color *art,int id,int happy) {")
new_fn = '''static int is_raptor(int id) {
    return id==6 || id==8 || id==22 || id==25;
}
/* Raptors hold their wings out and up: stepped bands, hooked bill, fan tail. */
static void raptor_pixels(Color *art,int id) {
    const BirdStyle *s=&bird_styles[id];
    const Color ink=RGB(4,6,9),gold=RGB(31,26,6),pale=RGB(31,30,26);
    for(unsigned i=0;i<BIRD_W*BIRD_H;i++) art[i]=CLEAR_PIXEL;
    for(int k=0;k<3;k++) {                       /* wings, mirrored */
        int y=13-k*2, w=11-k*2, x=4+k;
        bird_block(art,x,y,w,2,s->wing);
        bird_block(art,38-x-w,y,w,2,s->wing);
        bird_block(art,x+1,y,w-2,1,s->wing_light);
        bird_block(art,38-x-w+1,y,w-2,1,s->wing_light);
    }
    bird_block(art,16,9,6,11,s->coat);           /* body */
    bird_block(art,17,8,4,13,s->coat);
    bird_block(art,18,10,2,9,s->light);
    bird_block(art,15,19,8,1,s->shade);
    bird_block(art,16,4,6,5,s->coat);            /* head */
    bird_block(art,17,3,4,1,s->coat);
    bird_block(art,20,5,1,1,ink);                /* eye */
    bird_block(art,22,5,3,2,gold);               /* hooked bill */
    bird_block(art,25,6,1,1,ink);
    Color tail = (id==25) ? pale : s->shade;     /* eagle shows a white wedge */
    bird_block(art,16,21,6,2,tail);
    bird_block(art,17,23,4,2,tail);
    bird_block(art,18,25,2,1,s->edge);
    bird_block(art,15,20,2,1,gold);              /* talons */
    bird_block(art,21,20,2,1,gold);
}
'''
t = t[:start] + new_fn + t[end:]

styles = {
    6:  "RGB(20,14,9),RGB(13,9,7),RGB(28,24,18),RGB(16,11,7),RGB(23,18,13),RGB(5,4,4),RGB(31,26,6)",
    8:  "RGB(18,21,26),RGB(11,14,19),RGB(30,30,28),RGB(14,17,22),RGB(25,26,27),RGB(3,5,7),RGB(31,29,4)",
    22: "RGB(22,16,10),RGB(14,10,7),RGB(29,26,22),RGB(17,12,8),RGB(25,21,16),RGB(5,5,5),RGB(31,27,7)",
    25: "RGB(14,11,9),RGB(8,7,6),RGB(31,30,27),RGB(10,8,7),RGB(18,15,12),RGB(3,3,4),RGB(31,28,8)",
}

head = t.index("static const BirdStyle bird_styles[SPECIES_COUNT]")
open_brace = t.index("{", head)
close = t.index("\n};", open_brace)
body = t[open_brace + 1:close]
entries = re.findall(r"\{[^{}]*\}", body)
assert len(entries) == 39, len(entries)
entries = list(entries)
for idx, cols in styles.items():
    entries[idx] = "{%s}" % cols
new_body = "\n    " + ",\n    ".join(entries)
t = t[:open_brace + 1] + new_body + "\n" + t[close:]
art.write_text(t, encoding="utf-8")
print("raptor template + palettes written")
