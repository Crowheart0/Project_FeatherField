from pathlib import Path

src = Path("tests/game_rules_test.c")
dst = Path("build/grt_dbg.c")
text = src.read_text(encoding="utf-8")
old = "CHECK(g.phase==PLAY && g.message==MSG_ESCAPE && g.energy==6 && !g.focus_stage);"
new = (
    'printf("DBG phase=%u msg=%u energy=%u stage=%u follow=%u\\n",'
    "g.phase,g.message,g.energy,g.focus_stage,g.follow_left); " + old
)
assert old in text, "anchor"
dst.write_text(text.replace(old, new, 1), encoding="utf-8")
print("patched", dst)
