# 实际测试记录

运行时间：2026-12-11T06:01:26.424312+00:00

由 `python3 scripts/test.py` 生成；设备和核心机制均在自制 ARM 内核中运行。

| 编号 | 结果 | 预期 | 实际 | 单独运行 |
|---|---|---|---|---|
| SAVE-05 | PASS | kernel self-test assertion passes | TEST SAVE-05 PASS | python3 scripts/test.py --case SAVE-05 |
