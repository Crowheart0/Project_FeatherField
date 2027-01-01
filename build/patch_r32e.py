"""Round 32: document SCHED-02, align counts, drop demand.txt from the package."""
from pathlib import Path

doc = Path("docs/test-cases.md")
t = doc.read_text(encoding="utf-8")
row = "| SCHED-01 | 客体执行无限分支循环 | 1000 指令预算后返回内核 |\n"
assert row in t
t = t.replace(row, row + "| SCHED-02 | 先发布一个 EWRAM 字、紧接着写入清除值 | 首次写入立即让出（仅执行 1 条指令），发布值可读且无故障 |\n", 1)
t = t.replace("统一 41 项以外的全程专项", "统一 43 项以外的全程专项", 1)
doc.write_text(t, encoding="utf-8")

pkg = Path("scripts/package.py")
p = pkg.read_text(encoding="utf-8")
p = p.replace("'README.md','report.md','demand.txt','Makefile'", "'README.md','report.md','Makefile'", 1)
pkg.write_text(p, encoding="utf-8")
print("docs and package patched")
