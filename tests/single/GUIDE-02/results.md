# 实际测试记录

运行时间：2026-12-11T06:12:28.500817+00:00

由 `python3 scripts/test.py` 生成；设备和核心机制均在自制 ARM 内核中运行。

| 编号 | 结果 | 预期 | 实际 | 单独运行 |
|---|---|---|---|---|
| GUIDE-02 | PASS | the badge page opens and closes five times in a row without a fault | cycles=5 phase=7 | python3 scripts/test.py --case GUIDE-02 |
