from pathlib import Path

def sub(path, pairs):
    p = Path(path)
    t = p.read_text(encoding="utf-8")
    for old, new in pairs:
        assert old in t, (path, old[:60])
        t = t.replace(old, new)
    p.write_text(t, encoding="utf-8")
    print("patched", path)

sub("docs/test-cases.md", [
    ("统一入口登记 68 项", "统一入口登记 70 项"),
    ("## 第二轮扩充用例（严格测试，24 项）", "## 第二轮扩充用例（严格测试，26 项）"),
    ("| SAVE-05 | 越界槽（4 号）写入与读取（内核自测） |",
     "| SAVE-04 | 同一存档连续读两次（真实读档路径） | 两次状态完全一致，槽位仍标记已用，无故障 |\n"
     "| SOAK-01 | 240 次伪随机按键后回图（含反复进出页面） | 内核不卡死、按键/中断队列清零、指令持续增长 |\n"
     "| SAVE-05 | 越界槽（4 号）写入与读取（内核自测） |"),
])

sub("README.md", [("统一入口，68 项", "统一入口，70 项")])
sub("report.md", [
    ("68 项 QEMU 测试", "70 项 QEMU 测试"),
    ("登记 68 项：35 项内核自测", "登记 70 项：35 项内核自测"),
    ("与 33 项 QEMU 硬件与交互用例", "与 35 项 QEMU 硬件与交互用例"),
    ("运行 68 项 QEMU 用例", "运行 70 项 QEMU 用例"),
])
print("done")
