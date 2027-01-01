# 实际测试记录

运行时间：2026-12-14T02:32:36.717965+00:00

由 `python3 scripts/test.py` 生成；设备和核心机制均在自制 ARM 内核中运行。

| 编号 | 结果 | 预期 | 实际 | 单独运行 |
|---|---|---|---|---|
| AUDIO-02 | PASS | pause produces silence, resume produces sound, game keeps executing | mute_rms=0.00, resumed_rms=2685.6, game_progress=True | python3 scripts/test.py --case AUDIO-02 |
