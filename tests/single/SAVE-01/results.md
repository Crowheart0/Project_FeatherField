# 实际测试记录

运行时间：2026-12-01T10:54:45.701013+00:00

由 `python3 scripts/test.py` 生成；设备和核心机制均在自制 ARM 内核中运行。

| 编号 | 结果 | 预期 | 实际 | 单独运行 |
|---|---|---|---|---|
| SAVE-01 | PASS | the pause menu saves a used slot and loading restores the same field state | score=0->0; slot2=0x80010000 | python3 scripts/test.py --case SAVE-01 |
