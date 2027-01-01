from pathlib import Path

p = Path("scripts/test.py")
t = p.read_text(encoding="utf-8")
a = t.index("def test_track_edges(")
b = t.index("def test_save_edges(")
new = '''def test_track_edges(out, record):
    """TRACK-02: travelling reselects the track that belongs to the province."""
    with Session(out) as s:
        s.until(lambda: "SELFTEST failures=" in s.log())
        s.until(lambda: s.stats().get("phase") == 0 and s.stats().get("ins", 0) > 100000)
        s.tap_to_phase("ret", 7)
        s.press("ret")                              # badge page
        s.until(lambda: s.state()["phase"] == 9)
        for key in ("up", "up", "down", "down", "left", "left", "right", "right",
                    "a", "a", "b", "b"):
            s.press(key)                            # the same cheat as REGION-AUDIO-01
        s.until(lambda: s.state()["assist"] == 1)
        s.press("x")                                # back to the map
        s.until(lambda: s.state()["phase"] == 7)
        seen = {}
        for map_id in (3, 6, 0):
            s.travel(map_id)
            target = 1 + map_id // 3
            s.until(lambda: s.stats().get("track") == target, timeout=40)
            seen[map_id] = s.stats()["track"]
        record("TRACK-02", seen == {3: 2, 6: 3, 0: 1} and s.stats()["fault"] == 0,
               "each province selects its own track (3->2, 6->3, 0->1)",
               f"tracks={seen}")


'''
p.write_text(t[:a] + new + t[b:], encoding="utf-8")
print("TRACK-02 uses the cheat code after the badge page")
