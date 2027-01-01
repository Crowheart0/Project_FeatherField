# 实际测试记录

运行时间：2026-12-11T07:04:09.829637+00:00

由 `python3 scripts/test.py` 生成；设备和核心机制均在自制 ARM 内核中运行。

| 编号 | 结果 | 预期 | 实际 | 单独运行 |
|---|---|---|---|---|
| AUDIO-03 | PASS | three pause-menu toggles stop/start the music each time and end back on | audio_off=[1, 0, 1] settle=[0.0, 0.35, 0.5]s fault=0 | python3 scripts/test.py --case AUDIO-03 |
