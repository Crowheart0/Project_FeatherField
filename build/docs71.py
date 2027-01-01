from pathlib import Path

root = Path(__file__).resolve().parent.parent
tc = root / "docs" / "test-cases.md"
readme = root / "README.md"
report = root / "docs" / "report.md"

# 1) case table: append the AUDIO-03 row after SOAK-01
t = tc.read_text(encoding="utf-8")
row = ("| AUDIO-03 | 音乐反复启停 | 暂停菜单选 MUSIC 连按三次 A，每次等待切歌 | "
       "`audio_off` 依次 1/0/1，`playing` 跟随 0/1/0，最后停在开启，无故障 | "
       "PASS：settle=0.0/0.35/0.5s，fault=0 | `python3 scripts/test.py --case AUDIO-03` |\n")
assert "| SOAK-01 |" in t and "AUDIO-03" not in t
lines = t.splitlines(keepends=True)
idx = next(i for i, l in enumerate(lines) if l.startswith("| SOAK-01 |"))
lines.insert(idx + 1, row)
t = "".join(lines)
t = t.replace("统一入口登记 70 项", "统一入口登记 71 项", 1)
t = t.replace("26 项", "27 项", 1)
tc.write_text(t, encoding="utf-8")

# 2) README + report counts
for path, pairs in ((readme, [("统一入口，70 项", "统一入口，71 项")]),):
    s = path.read_text(encoding="utf-8")
    for a, b in pairs:
        assert a in s, (path, a)
        s = s.replace(a, b, 1)
    path.write_text(s, encoding="utf-8")

s = report.read_text(encoding="utf-8")
assert s.count("70 项") >= 2
s = s.replace("70 项", "71 项")
report.write_text(s, encoding="utf-8")
print("docs bumped to 71")
