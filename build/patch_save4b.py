from pathlib import Path

p = Path("scripts/test.py")
t = p.read_text(encoding="utf-8")

start = t.index("def test_save_repeat")
end = t.index("def test_soak")
new = '''def test_save_repeat(out, record):
    """SAVE-04: loading one slot twice restores the same session both times."""
    with Session(out) as s:
        s.until(lambda: "SELFTEST failures=" in s.log())
        s.until(lambda: s.stats().get("phase") == 0 and s.stats().get("ins", 0) > 100000)
        s.tap_to_phase("ret", 7)
        s.tap_to_phase("z", 8)
        s.tap_to_phase("ret", 1)

        def goto(target):
            cur = s.state()["menu_row"]
            for _ in range((target - cur) % 4):
                s.press("down")
            s.until(lambda: s.state()["menu_row"] == target)

        def open_pause():
            if s.state()["phase"] != 13:
                s.press("esc")
                s.until(lambda: s.state()["phase"] == 13)
            s.until(lambda: s.state()["menu_screen"] == 0)

        open_pause()
        goto(1)                                      # SAVE
        s.press("z")
        s.until(lambda: s.state()["menu_screen"] == 1)
        goto(2)                                      # slot 2
        s.press("z")
        s.until(lambda: s.state()["menu_screen"] == 0)
        summary = s.state()["save_slots_2"]

        def load_slot2():
            open_pause()
            goto(2)                                  # LOAD
            s.press("z")
            s.until(lambda: s.state()["menu_screen"] == 2)
            goto(2)                                  # slot 2
            s.press("z")
            s.until(lambda: s.state()["menu_screen"] == 0)
            s.press("z")                             # resume
            s.until(lambda: s.state()["phase"] == 1)
            return s.state()

        first = load_slot2()
        second = load_slot2()
        same = (first["score"] == second["score"] and first["energy"] == second["energy"]
                and first["seen"] == second["seen"] and first["region"] == second["region"])
        record("SAVE-04", (summary >> 31) == 1 and same and s.stats()["fault"] == 0,
               "one save slot loads twice with identical state and stays marked used",
               f"slot2={summary:#x} score={first['score']}/{second['score']} "
               f"energy={first['energy']}/{second['energy']} seen={first['seen']}/{second['seen']}")
    return None


'''
p.write_text(t[:start] + new + t[end:], encoding="utf-8")
print("SAVE-04 rewritten with modulo step helper")
