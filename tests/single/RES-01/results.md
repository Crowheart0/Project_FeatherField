# 实际测试记录

运行时间：2026-12-11T06:19:42.212225+00:00

由 `python3 scripts/test.py` 生成；设备和核心机制均在自制 ARM 内核中运行。

| 编号 | 结果 | 预期 | 实际 | 单独运行 |
|---|---|---|---|---|
| RES-01 | PASS | travelling twice with a key storm leaves no fault and drains both queues | loops 6344->38964 kq=0 iq=0 phase=7 | python3 scripts/test.py --case RES-01 |
