# 实际测试记录

运行时间：2026-12-11T06:04:33.346705+00:00

由 `python3 scripts/test.py` 生成；设备和核心机制均在自制 ARM 内核中运行。

| 编号 | 结果 | 预期 | 实际 | 单独运行 |
|---|---|---|---|---|
| PAUSE-01 | PASS | eight pause/resume cycles keep playing and never rewind the track | trackpos=[43124, 43124, 65032, 65032, 87174, 87174, 109081, 109081] | python3 scripts/test.py --case PAUSE-01 |
