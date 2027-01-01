"""Round 32: align the canonical case count to 44 (43 listed + BOOT-01)."""
from pathlib import Path

pairs = [
    ("README.md", "统一入口，43 项，失败返回非零", "统一入口，44 项，失败返回非零"),
    ("report.md", "43 项 QEMU 测试", "44 项 QEMU 测试"),
    ("report.md", "运行 43 项 QEMU", "运行 44 项 QEMU"),
    ("docs/test-cases.md", "统一入口登记 43 项 QEMU 用例", "统一入口登记 44 项 QEMU 用例（43 个 `--list` 编号 + BOOT-01 启动自检）"),
    ("docs/test-cases.md", "统一 43 项以外的全程专项", "统一 44 项以外的全程专项"),
]

for path, old, new in pairs:
    p = Path(path)
    t = p.read_text(encoding="utf-8")
    if old not in t:
        print("skip (not found)", path, old[:30])
        continue
    p.write_text(t.replace(old, new, 1), encoding="utf-8")
    print("patched", path, "->", new[:32])
