# 实际测试记录

运行时间：2026-12-10T10:00:03.041164+00:00

由 `python3 scripts/test.py` 生成；设备和核心机制均在自制 ARM 内核中运行。

| 编号 | 结果 | 预期 | 实际 | 单独运行 |
|---|---|---|---|---|
| ASSIST-01 | PASS | twelve-key code toggles free travel without awarding badges | 0 | python3 scripts/test.py --case ASSIST-01 |
