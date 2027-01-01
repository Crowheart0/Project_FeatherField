from pathlib import Path

p = Path("tests/campaign_test.h")
t = p.read_text(encoding="utf-8")
old = '''    rules_input(&g,KEY_DOWN);rules_input(&g,KEY_DOWN);rules_input(&g,KEY_DOWN);
    rules_input(&g,KEY_DOWN);rules_input(&g,KEY_DOWN); /* past OUTFIT and KEEPSAKES */
    CHECK(g.menu_row==5);
    rules_input(&g,KEY_A); /* quit asks the kernel to reset the ROM */'''
new = '''    for(unsigned i=0;i<7;i++) rules_input(&g,KEY_DOWN); /* past OUTFIT, KEEPSAKES, MUSIC, SOUND */
    CHECK(g.menu_row==7);
    rules_input(&g,KEY_A); /* quit asks the kernel to reset the ROM */'''
assert old in t
t = t.replace(old, new, 1)

old2 = '''    rules_input(&g,KEY_R);'''
assert old2 in t
p.write_text(t, encoding="utf-8")
print("test updated")
