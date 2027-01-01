"""Robustly replace field_plumage cases 22 and 25 (regex on case blocks)."""
from pathlib import Path
import re

art = Path("src/game/bird_art.h")
t = art.read_text(encoding="utf-8")

# remove the duplicate insert I added earlier (it carries the Sparrowhawk comment)
t = re.sub(r"    case 22: /\* Sparrowhawk.*?\n        break;\n", "", t, count=1, flags=re.S)
t = re.sub(r"    case 25: /\* White-tailed eagle.*?\n        break;\n", "", t, count=1, flags=re.S)

new22 = """    case 22: /* Sparrowhawk: rufous barring over a pale breast, dark cap. */
        if(y<=7) return RGB(17,12,8);
        if(y>=12 && x>=11 && x<=25 && (x+y)%4==0) return RGB(24,13,7);
        if(y>=10 && y<=20 && x>=16) return RGB(30,27,22);
        break;
"""
new25 = """    case 25: /* White-tailed eagle: dark body, pale shoulders, white wedge. */
        if(y<=6) return RGB(20,17,13);
        if(y>=17 && x>=14) return white;
        if((x>=19 && y>=9 && y<=13) || (x<=11 && y>=9 && y<=13)) return RGB(25,23,19);
        break;
"""
t = re.sub(r"    case 22:.*?\n        break;\n", new22, t, count=1, flags=re.S)
t = re.sub(r"    case 25:.*?\n        break;\n", new25, t, count=1, flags=re.S)

art.write_text(t, encoding="utf-8")
print("cases rewritten")
