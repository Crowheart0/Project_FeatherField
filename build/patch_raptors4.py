"""Replace the two pre-existing field_plumage cases (22, 25) with raptor marks."""
from pathlib import Path

art = Path("src/game/bird_art.h")
t = art.read_text(encoding="utf-8")

# drop my duplicate insert first
dup = """    case 22: /* Sparrowhawk: rufous barring across a pale breast. */
        if(y>=12 && x>=11 && x<=25 && (x+y)%4==0) return RGB(24,13,7);
        if(y<=7) return RGB(17,12,8);
        break;
    case 25: /* White-tailed eagle: dark body, pale shoulder, white wedge. */
        if(y<=6) return RGB(20,17,13);
        if(y>=17 && x>=14) return white;
        if((x>=19 && y>=9 && y<=13) || (x<=11 && y>=9 && y<=13)) return RGB(25,23,19);
        break;
"""
assert dup in t
t = t.replace(dup, "", 1)

# the original id 22 body (yellow-bellied tit) -> sparrowhawk
old22 = """    case 22:
        if(x>=15 && y>=14 && y<=16) return RGB(29,24,16);
        if(x>=25 && y>=9 && y<=12) return RGB(21,19,14);
        break;"""
new22 = """    case 22: /* Sparrowhawk: rufous barring over a pale breast, dark cap. */
        if(y<=7) return RGB(17,12,8);
        if(y>=12 && x>=11 && x<=25 && (x+y)%4==0) return RGB(24,13,7);
        if(y>=10 && y<=20 && x>=16) return RGB(30,27,22);
        break;"""
assert old22 in t
t = t.replace(old22, new22, 1)

# the original id 25 body (Lady Amherst pheasant) -> white-tailed eagle
old25 = """    case 25:
        if(y<6) return RGB(5,17,12);
        if(y<13 && x<23) return y%3?white:ink;
        if(y>17) return white;
        break;"""
new25 = """    case 25: /* White-tailed eagle: dark body, pale shoulders, white wedge. */
        if(y<=6) return RGB(20,17,13);
        if(y>=17 && x>=14) return white;
        if((x>=19 && y>=9 && y<=13) || (x<=11 && y>=9 && y<=13)) return RGB(25,23,19);
        break;"""
assert old25 in t
t = t.replace(old25, new25, 1)

art.write_text(t, encoding="utf-8")
print("field marks replaced")
