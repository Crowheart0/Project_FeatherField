# 实际测试记录

运行时间：2026-12-07T11:15:57.237018+00:00

由 `python3 scripts/test.py` 生成；设备和核心机制均在自制 ARM 内核中运行。

| 编号 | 结果 | 预期 | 实际 | 单独运行 |
|---|---|---|---|---|
| FLIGHT-01 | PASS | move the frame, lock a moving bird, then use the focus meter and record once | framed at 170,34; score=6, energy=8 | python3 scripts/test.py --case FLIGHT-01 |
