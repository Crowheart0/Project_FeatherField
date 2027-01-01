from pathlib import Path

p = Path("src/game/gift_art.h")
t = p.read_text(encoding="utf-8")

bell = '''/* OLD FEN's crossing bell: brass, salt-polished, one ring per voyage. */
static void gift_bell(int x,int y) {
    Color brass=RGB(29,22,8),dark=RGB(12,10,6),shine=RGB(31,27,15);
    rect(x+6,y+1,8,2,dark);
    rect(x+4,y+3,12,1,brass);rect(x+3,y+4,14,8,brass);
    rect(x+2,y+12,16,4,brass);rect(x+5,y+11,10,1,shine);
    rect(x+9,y+16,2,2,dark);
    rect(x+5,y+6,2,4,shine);
}
'''
anchor = "static void gift_details(void) {"
assert anchor in t and "gift_bell(int x" not in t
t = t.replace(anchor, bell + anchor, 1)
p.write_text(t, encoding="utf-8")
print("gift_bell added")
