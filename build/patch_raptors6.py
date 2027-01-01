"""Polish: eagle wedge, raptor hooked bill in round style."""
from pathlib import Path
import re

art = Path("src/game/bird_art.h")
t = art.read_text(encoding="utf-8")

t = re.sub(r"    case 25: /\* White-tailed eagle.*?\n        break;\n",
"""    case 25: /* White-tailed eagle: dark body, pale shoulders, white wedge. */
        if(y<=6) return RGB(20,17,13);
        if(y>=18 && x>=12+(y-18)*2) return white;
        if(x<=11 && y>=9 && y<=13) return RGB(25,23,19);
        break;
""", t, count=1, flags=re.S)

# gold hooked bill for the four raptors, drawn over the generic bill
old = """    Color bill=id==0?RGB(26,17,9):(id==7?gold:dark);
    bird_block(art,28,11,3,2,bill);bird_block(art,28,13,2,1,s->edge);"""
new = """    Color bill=id==0?RGB(26,17,9):(id==7?gold:dark);
    if(id==6||id==8||id==22||id==25) {          /* raptors wear a hooked gold bill */
        bird_block(art,27,10,3,2,RGB(31,26,6));
        bird_block(art,30,11,1,1,RGB(31,26,6));
        bird_block(art,29,12,1,1,RGB(12,9,6));
        return;
    }
    bird_block(art,28,11,3,2,bill);bird_block(art,28,13,2,1,s->edge);"""
assert old in t
t = t.replace(old, new, 1)

art.write_text(t, encoding="utf-8")
print("bills + wedge polished")
