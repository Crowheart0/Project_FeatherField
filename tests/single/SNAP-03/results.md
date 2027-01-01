# 实际测试记录

运行时间：2026-12-14T02:29:03.140393+00:00

由 `python3 scripts/test.py` 生成；设备和核心机制均在自制 ARM 内核中运行。

| 编号 | 结果 | 预期 | 实际 | 单独运行 |
|---|---|---|---|---|
| SNAP-03 | PASS | save, observe, restore recovers prior score | {'us': 11058339, 'ins': 52119197, 'audio': 243483, 'loops': 37283, 'frames': 171, 'playing': 1, 'track': 1, 'trackpos': 217008, 'effects': 23, 'switches': 1, 'snapshot': 1, 'fault': 0, 'kq': 0, 'iq': 0, 'krd': 1, 'kmask': 0, 'phase': 1, 'habitat': 1, 'energy': 8, 'day': 1, 'score': 6, 'seen': 1} | python3 scripts/test.py --case SNAP-03 |
