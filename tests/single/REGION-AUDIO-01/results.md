# 实际测试记录

运行时间：2026-11-30T14:16:47.617584+00:00

由 `python3 scripts/test.py` 生成；设备和核心机制均在自制 ARM 内核中运行。

| 编号 | 结果 | 预期 | 实际 | 单独运行 |
|---|---|---|---|---|
| REGION-AUDIO-01 | PASS | four tracks, same-area continuity, muted position frozen after restore | [0, 1, 2, 3] | python3 scripts/test.py --case REGION-AUDIO-01 |
