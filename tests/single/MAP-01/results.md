# 实际测试记录

运行时间：2026-12-07T12:14:16.079630+00:00

由 `python3 scripts/test.py` 生成；设备和核心机制均在自制 ARM 内核中运行。

| 编号 | 结果 | 预期 | 实际 | 单独运行 |
|---|---|---|---|---|
| MAP-01 | PASS | walk to the Nanhui watcher, talk, enter the field, turn an atlas page and return to the map | player 2,4 -> 3,4; region 0 | python3 scripts/test.py --case MAP-01 |
