# 实际测试记录

运行时间：2026-12-11T06:17:48.669552+00:00

由 `python3 scripts/test.py` 生成；设备和核心机制均在自制 ARM 内核中运行。

| 编号 | 结果 | 预期 | 实际 | 单独运行 |
|---|---|---|---|---|
| RESET-01 | PASS | two quit-to-title cycles restart cleanly into a new walk | phase=0 score=0 | python3 scripts/test.py --case RESET-01 |
