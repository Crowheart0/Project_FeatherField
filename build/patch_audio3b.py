from pathlib import Path

p = Path("scripts/test.py")
t = p.read_text(encoding="utf-8")

old_start = t.index("def test_audio_toggle(out, record):")
old_end = t.index("def test_save_repeat", old_start)
new = '''def test_audio_toggle(out, record):
    """AUDIO-03: music can be stopped and started repeatedly from the pause menu."""
    with Session(out) as s:
        s.until(lambda: "SELFTEST failures=" in s.log())
        s.until(lambda: s.stats().get("phase") == 0 and s.stats().get("ins", 0) > 100000)
        s.tap_to_phase("ret", 7)
        s.tap_to_phase("z", 8)
        s.tap_to_phase("ret", 1)

        def music_row():
            if s.state()["phase"] != 13:
                s.press("esc")
                s.until(lambda: s.state()["phase"] == 13)
            cur = s.state()["menu_row"]
            for _ in range((5 - cur) % 8):          # MUSIC sits on row 5
                s.press("down")
            s.until(lambda: s.state()["menu_row"] == 5)

        def settle(expect, limit=3.0):
            """The kernel applies the toggle on its next service pass: poll for it."""
            t0 = time.time()
            while time.time() - t0 < limit:
                if s.stats().get("playing") == expect:
                    return round(time.time() - t0, 2)
                time.sleep(.05)
            return None

        seq, waits = [], []
        for expect in (0, 1, 0):
            music_row()
            s.press("z")
            waits.append(settle(expect))
            seq.append(s.state()["audio_off"] & 1)
        music_row()
        s.press("z")
        final = settle(1) is not None and (s.state()["audio_off"] & 1) == 0
        ok = (seq == [1, 0, 1] and all(w is not None for w in waits) and final
              and s.stats()["fault"] == 0)
        record("AUDIO-03", ok,
               "three pause-menu toggles stop/start the music each time and end back on",
               f"audio_off={seq} settle={waits}s fault={s.stats()['fault']}")


'''
t = t[:old_start] + new + t[old_end:]
p.write_text(t, encoding="utf-8")
import ast
ast.parse(t)
print("AUDIO-03 made latency-tolerant; lines", len(t.splitlines()))
