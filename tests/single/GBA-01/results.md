# 实际测试记录

运行时间：2026-12-01T13:28:03.612581+00:00

由 `python3 scripts/test.py` 生成；设备和核心机制均在自制 ARM 内核中运行。

| 编号 | 结果 | 预期 | 实际 | 单独运行 |
|---|---|---|---|---|
| GBA-01 | PASS | GBA observation changes score and seen mask | {'us': 6036187, 'ins': 23835291, 'audio': 133370, 'loops': 12055, 'frames': 602, 'playing': 1, 'track': 0, 'trackpos': 133370, 'effects': 8, 'switches': 0, 'snapshot': 0, 'fault': 0, 'kq': 0, 'iq': 0, 'krd': 1, 'kmask': 0, 'phase': 5, 'habitat': 0, 'energy': 8, 'day': 1, 'score': 6, 'seen': 1} | python3 scripts/test.py --case GBA-01 |
