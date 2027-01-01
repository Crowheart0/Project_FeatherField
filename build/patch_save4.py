from pathlib import Path

p = Path("scripts/test.py")
t = p.read_text(encoding="utf-8")

old = """        def load_slot2():
            s.press("down"); s.press("down")
            s.until(lambda: s.state()["menu_row"] == 2)"""
new = """        def load_slot2():
            if s.state()["phase"] != 13:            # pause menu closes after every load
                s.press("esc")
                s.until(lambda: s.state()["phase"] == 13)
            for _ in range(3):                      # pin the cursor to the first row
                s.press("up")
            s.until(lambda: s.state()["menu_row"] == 0)
            s.press("down"); s.press("down")
            s.until(lambda: s.state()["menu_row"] == 2)"""
assert old in t
t = t.replace(old, new, 1)
p.write_text(t, encoding="utf-8")
print("SAVE-04 load path fixed")
