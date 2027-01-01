"""Round AD: drop the spread-wing raptor template, paint them in the round style."""
from pathlib import Path
import re

art = Path("src/game/bird_art.h")
t = art.read_text(encoding="utf-8")

# 1) remove the template and its early return
start = t.index("static int is_raptor(int id)")
end = t.index("static void bird_pixels(Color *art,int id,int happy) {")
t = t[:start] + t[end:]
t = t.replace("    if(is_raptor(id)) { raptor_pixels(art,id); return; }\n", "", 1)

# 2) round-body marks for the two low ids
old6 = """        if(id==6) {
            if(v<=7) c=RGB(19,10,5);
            if(u>=17 && v>=8 && v<=15) c=ivory;
            if(u>=24 && v>=14 && v<=17) c=dark;
        }"""
new6 = """        if(id==6) { /* Black kite: pale streaked head, dark shoulders, forked tail. */
            if(v<=6) c=RGB(24,20,15);
            if(v>=7 && v<=9 && u>=12 && u<=24) c=RGB(28,24,18);
            if(u>=22 && v>=6 && v<=12) c=RGB(12,9,6);
            if(v>=18 && u>=14) c=RGB(13,10,7);
        }"""
assert old6 in t
t = t.replace(old6, new6, 1)

old8 = """        if(id==8) {
            if(v<=7 || (u<=17 && v<14)) c=RGB(7,11,14);
            if(u>=18 && v>=6 && v<=12) c=ivory;
            if(u>=19 && v>=13 && v<=16) c=dark;
        }"""
new8 = """        if(id==8) { /* Peregrine: slate cap and back, pale throat, barred flanks. */
            if(v<=7) c=RGB(11,15,20);
            if(v>=8 && v<=12 && u>=18) c=RGB(29,29,27);
            if(v>=9 && v<=15 && u>=10 && u<=13) c=RGB(9,12,16);
            if(v>=16 && v<=20 && (u+v)%4==0) c=RGB(13,17,22);
        }"""
assert old8 in t
t = t.replace(old8, new8, 1)

# 3) wing highlight blocks under the body: feathers instead of wagtail bars
old_b = """    if(id==6) {
        bird_block(art,8,16,2,1,s->wing_light);bird_block(art,12,17,2,1,s->wing_light);
        bird_block(art,9,18,2,1,s->wing_light);
    }"""
new_b = """    if(id==6) { /* a pale wing panel and a dark trailing edge */
        bird_block(art,8,14,3,1,s->wing_light);bird_block(art,7,15,4,1,s->wing_light);
        bird_block(art,8,18,4,1,s->edge);
    }"""
assert old_b in t
t = t.replace(old_b, new_b, 1)

old_w = "    if(id==8) {bird_block(art,9,16,6,1,ivory);bird_block(art,11,18,4,1,ivory);}"
new_w = """    if(id==8) { /* barred flanks read as a falcon's fine chevrons */
        bird_block(art,9,16,6,1,s->wing_light);bird_block(art,10,18,5,1,RGB(14,18,23));
        bird_block(art,11,20,3,1,s->wing_light);
    }"""
assert old_w in t
t = t.replace(old_w, new_w, 1)

# 4) field marks for the two high ids
anchor = "    case 9: /* Rust cap, dark eye stripe, black bib on a pale cheek. */"
extra = """    case 22: /* Sparrowhawk: rufous barring across a pale breast. */
        if(y>=12 && x>=11 && x<=25 && (x+y)%4==0) return RGB(24,13,7);
        if(y<=7) return RGB(17,12,8);
        break;
    case 25: /* White-tailed eagle: dark body, pale shoulder, white wedge. */
        if(y<=6) return RGB(20,17,13);
        if(y>=17 && x>=14) return white;
        if((x>=19 && y>=9 && y<=13) || (x<=11 && y>=9 && y<=13)) return RGB(25,23,19);
        break;
"""
assert anchor in t
t = t.replace(anchor, extra + anchor, 1)

art.write_text(t, encoding="utf-8")
print("round-style raptors written")
