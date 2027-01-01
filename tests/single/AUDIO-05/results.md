# 实际测试记录

运行时间：2026-12-14T02:33:29.694820+00:00

由 `python3 scripts/test.py` 生成；设备和核心机制均在自制 ARM 内核中运行。

| 编号 | 结果 | 预期 | 实际 | 单独运行 |
|---|---|---|---|---|
| AUDIO-05 | PASS | a muted window records silence and unmuting restores audible music | rms muted=0.0 loud=1963.3; playing back at 1 | python3 scripts/test.py --case AUDIO-05 |
