from pathlib import Path

p = Path("scripts/test.py")
t = p.read_text(encoding="utf-8")

# --- register the two new hardware cases -------------------------------------
assert "HARDWARE=[" in t
i = t.index("HARDWARE=[")
j = t.index("]", i)
head, body, tail = t[:i], t[i:j], t[j:]
assert "SAVE-04" not in body and "SOAK-01" not in body
t = head + body.rstrip() + ",'SAVE-04','SOAK-01'" + tail

# --- add the implementations just before the KERNEL main helpers -------------
anchor = t.index("def test_flight_assignment") if "def test_flight_assignment" in t else None
new_funcs = '''def test_save_repeat(out, record):
    """SAVE-04: loading the same slot twice restores the same session both times."""
    with Session(out) as s:
        s.until(lambda: "SELFTEST failures=" in s.log())
        s.until(lambda: s.stats().get("phase") == 0 and s.stats().get("ins", 0) > 100000)
        s.tap_to_phase("ret", 7)
        s.tap_to_phase("z", 8)
        s.tap_to_phase("ret", 1)

        def save_slot2():
            s.press("esc")
            s.until(lambda: s.state()["phase"] == 13)
            s.press("down")
            s.until(lambda: s.state()["menu_row"] == 1)
            s.press("z")
            s.until(lambda: s.state()["menu_screen"] == 1)
            s.press("down"); s.press("down")
            s.until(lambda: s.state()["menu_row"] == 2)
            s.press("z")
            s.until(lambda: s.state()["menu_screen"] == 0 and s.state()["save_request"] == 0)
            return s.state()["save_slots_2"]

        def load_slot2():
            s.press("down"); s.press("down")
            s.until(lambda: s.state()["menu_row"] == 2)
            s.press("z")
            s.until(lambda: s.state()["menu_screen"] == 2)
            s.press("down"); s.press("down")
            s.until(lambda: s.state()["menu_row"] == 2)
            s.press("z")
            s.until(lambda: s.state()["menu_screen"] == 0)
            s.press("z")                            # resume
            s.until(lambda: s.state()["phase"] == 1)
            return s.state()

        summary = save_slot2()
        first = load_slot2()
        second = load_slot2()
        same = (first["score"] == second["score"] and first["energy"] == second["energy"]
                and first["seen"] == second["seen"] and first["region"] == second["region"])
        record("SAVE-04", (summary >> 31) == 1 and same and s.stats()["fault"] == 0,
               "the same save slot can be loaded twice with identical results and stays marked used",
               f"slot2={hex(summary)} score={first['score']}/{second['score']} "
               f"energy={first['energy']}/{second['energy']} seen={first['seen']}/{second['seen']}")


def test_soak(out, record):
    """SOAK-01: one minute of pseudo-random input never wedges the kernel."""
    import random
    rng = random.Random(20251211)
    keys = ("up", "down", "left", "right", "z", "x", "b", "ret", "tab", "esc")
    with Session(out) as s:
        s.until(lambda: "SELFTEST failures=" in s.log())
        s.until(lambda: s.stats().get("phase") == 0 and s.stats().get("ins", 0) > 100000)
        s.tap_to_phase("ret", 7)                    # NEW WALK -> wardrobe -> map
        if s.state()["phase"] == 12:
            s.press("b")
            s.until(lambda: s.state()["phase"] == 7)
        base = s.stats().get("ins", 0)
        for i in range(240):
            s.key(rng.choice(keys), 25)
            if i % 40 == 39:                        # unwind back to a known page
                for _ in range(3):
                    s.press("b")
                    time.sleep(.15)
            time.sleep(.02)
        for _ in range(8):
            if s.state()["phase"] in (0, 7):
                break
            s.press("b")
            time.sleep(.3)
        st = s.stats()
        record("SOAK-01", st["fault"] == 0 and st.get("kq", 0) == 0
               and st.get("iq", 0) == 0 and st["ins"] > base + 1000000
               and s.state()["phase"] in (0, 1, 7),
               "240 random key events over a minute keep the kernel alive and the queues drained",
               f"phase={s.state()['phase']} ins={base}->{st['ins']} kq={st.get('kq')} "
               f"iq={st.get('iq')} fault={st['fault']}")


'''
t = t[:anchor] + new_funcs + t[anchor:]

# --- dispatch ----------------------------------------------------------------
d = t.index("            if a.case=='RES-01':")
t = t[:d] + ("            if a.case=='SAVE-04':\n"
             "                test_save_repeat(out,record);return summarize(out,results)\n"
             "            if a.case=='SOAK-01':\n"
             "                test_soak(out,record);return summarize(out,results)\n") + t[d:]

p.write_text(t, encoding="utf-8")
print("SAVE-04 and SOAK-01 registered")
