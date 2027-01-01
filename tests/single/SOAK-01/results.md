# 实际测试记录

运行时间：2026-12-11T06:56:24.173871+00:00

由 `python3 scripts/test.py` 生成；设备和核心机制均在自制 ARM 内核中运行。

| 编号 | 结果 | 预期 | 实际 | 单独运行 |
|---|---|---|---|---|
| SOAK-01 | PASS | 240 random key events over a minute keep the kernel alive and the queues drained | phase=7 ins=6191117->41673981 kq=0 iq=0 fault=0 | python3 scripts/test.py --case SOAK-01 |
