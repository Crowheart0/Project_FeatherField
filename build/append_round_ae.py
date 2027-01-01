import re
from pathlib import Path

root = Path(__file__).resolve().parent.parent
res = (root / "tests" / "results" / "results.md").read_text(encoding="utf-8")
pass_n = res.count("| PASS |")
fail_n = res.count("| FAIL |")
m = re.search(r"运行时间：([0-9T:\-\+\.]+)", res)
when = m.group(1) if m else "?"

note = f"""
## 轮次 AE · 再补三项并修好统一入口（71 项）

- **新增用例**：`SAVE-04`（同一存档位连续读两次结果一致、槽位仍标记已用）、`SOAK-01`（一分钟 240 次随机按键、每 40 次回退，收尾仍能回地图）、`AUDIO-03`（暂停菜单连切三次音乐，`audio_off` 必须 1/0/1、`playing` 跟随、最后复位）。
- **修掉两个“测量工具”缺陷**：① `scripts/test.py` 曾被旧索引补丁写重复（`summarize`/`main`/`HARDWARE` 各两份，后者覆盖前者），导致新用例在 `--list` 里消失；已用 `build/repair_suite.py` 重建并删除重复头。② 全量模式原先只显式调用部分函数，`REGION-AUDIO-01`、`SAVE-04`、`SOAK-01`、`AUDIO-03` 在统一入口下**根本不会执行**；已在 `test_resource_storm` 之后补 `if a.case is None:` 段，四项进入统一入口。
- **行为观察（非缺陷，已记录）**：暂停菜单里按 A 切歌后光标回到 `RESUME` 行（菜单重建的既有行为）；音乐开关由内核下一次服务周期生效，实测 0.0 / 0.35 / 0.5 秒，`AUDIO-03` 因此按“轮询到目标状态”判定并记录 settle 时间。
- **统一入口结果**：`python3 scripts/test.py` 一轮运行 {pass_n} 项 PASS、{fail_n} 项 FAIL（运行时间 {when}），`tests/results/results.md` 与 `results.json` 已刷新；文档计数同步到 71（`docs/test-cases.md`、`README.md`、`report.md`）。
"""
p = root / "docs" / "chat-log-20251201.md"
p.write_text(p.read_text(encoding="utf-8").rstrip("\n") + "\n" + note, encoding="utf-8")
print("round AE appended", pass_n, "pass", fail_n, "fail")
