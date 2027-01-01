from pathlib import Path

ROOT = Path(".")

def sub(path, pairs):
    p = Path(path)
    t = p.read_text(encoding="utf-8")
    for old, new in pairs:
        assert old in t, (path, old[:50])
        t = t.replace(old, new)
    p.write_text(t, encoding="utf-8")
    print("patched", path)

sub("docs/test-cases.md", [
    ("统一入口登记 68 项", "统一入口登记 70 项"),
    ("### 第二轮扩充用例（严格测试，24 项）", "### 第二轮扩充用例（严格测试，26 项）"),
    ("| SCHED-04 | 定时器模式、启动延迟、单次/周期、停止语义 |",
     "| SAVE-04 | 同一存档连续读两次，两次状态一致且槽位仍标记已用 |\n"
     "| SOAK-01 | 240 次伪随机按键（含 B 来回、反复进出页面）后内核不卡死、队列清零 |\n"
     "| SCHED-04 | 定时器模式、启动延迟、单次/周期、停止语义 |"),
])

sub("README.md", [("68 项测试", "70 项测试"), ("68/68", "70/70")])
sub("report.md", [("68 项", "70 项"), ("68/68", "70/70"), ("68 个用例", "70 个用例")])
print("done")
