"""Round AC: four raptors replace four duplicate songbirds, geographic visits."""
from pathlib import Path

art = Path("src/game/bird_art.h")
t = art.read_text(encoding="utf-8")

raptor = '''static int is_raptor(int id) {
    return id==6 || id==8 || id==22 || id==25;
}
/* Raptors get their own pose: wings held out, body upright, hooked bill. */
static void raptor_pixels(Color *art,int id) {
    const BirdStyle *s=&bird_styles[id];
    const Color ink=RGB(4,6,9),gold=RGB(31,26,6),white=RGB(31,30,26);
    for(unsigned i=0;i<BIRD_W*BIRD_H;i++) art[i]=CLEAR_PIXEL;
    /* Wings sweep out and up from the shoulders, with fingered tips. */
    for(int k=0;k<6;k++) {
        int y=9-k, w=8+k*2;
        bird_block(art,17-w/2, y, w/2, 2, s->wing);
        bird_block(art,21,      y, w/2, 2, s->wing);
        if(k<3) {
            bird_block(art,17-w/2, y, w/2-1, 1, s->wing_light);
            bird_block(art,22,      y, w/2-1, 1, s->wing_light);
        }
    }
    /* Body column, chest paler than the back. */
    bird_block(art,16,10,7,10,s->wing);
    bird_block(art,17,9,5,12,s->coat);
    bird_block(art,18,10,3,9,s->light);
    /* Head, eye, hooked bill. */
    bird_block(art,17,6,6,4,s->coat);
    bird_block(art,18,5,4,1,s->coat);
    bird_block(art,23,7,2,2,gold);
    bird_block(art,25,8,1,1,ink);
    bird_block(art,19,7,1,1,ink);
    bird_block(art,20,7,1,1,white);
    /* Tail: the eagle fans a white wedge, the others a short dark tail. */
    Color tail = id==25 ? white : s->shade;
    bird_block(art,17,19,5,2,tail);
    bird_block(art,18,21,3,2,tail);
    bird_block(art,18,23,1,1,s->edge);
    /* Talons tucked beneath. */
    bird_block(art,16,22,2,1,gold);bird_block(art,21,22,2,1,gold);
}
'''
anchor = "static void bird_pixels(Color *art,int id,int happy) {"
assert anchor in t
t = t.replace(anchor, raptor + anchor, 1)
t = t.replace("""    const Color dark=RGB(5,8,10), ivory=RGB(31,30,26), gold=RGB(31,23,5);
    for(unsigned i=0;i<BIRD_W*BIRD_H;i++) art[i]=CLEAR_PIXEL;""",
"""    const Color dark=RGB(5,8,10), ivory=RGB(31,30,26), gold=RGB(31,23,5);
    if(is_raptor(id)) { raptor_pixels(art,id); return; }
    for(unsigned i=0;i<BIRD_W*BIRD_H;i++) art[i]=CLEAR_PIXEL;""", 1)
art.write_text(t, encoding="utf-8")

# --- species rows -------------------------------------------------------
sp = Path("src/game/species_data.h")
s = sp.read_text(encoding="utf-8")
repl = {
 '    {"TREE SPARROW",':
 '    {"BLACK KITE", "MILVUS MIGRANS", "A FORKED TAIL TILTS IN THE UPDRAFT", 1,1,1},',
 '    {"WHITE WAGTAIL",':
 '    {"PEREGRINE FALCON", "FALCO PEREGRINUS", "A SLATE BACK AND A BARBED STOOP", 3,0,1},',
 '    {"YELLOW-BELLIED TIT",':
 '    {"EURASIAN SPARROWHAWK", "ACCIPITER NISUS", "SHORT ROUND WINGS THREAD THE WOOD", 2,1,1},',
 '    {"LADY AMHERST PHEASANT",':
 '    {"WHITE-TAILED EAGLE", "HALIAEETUS ALBICILLA", "A WHITE WEDGE TRAILS A DARK BODY", 3,2,1},',
}
lines = s.split("\n")
for i, line in enumerate(lines):
    for key, new in repl.items():
        if line.strip().startswith(key):
            lines[i] = new
s = "\n".join(lines)
sp.write_text(s, encoding="utf-8")
print("rows replaced")
