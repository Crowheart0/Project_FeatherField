# Feather Field 实测记录

1/1 PASS, 0 FAIL

2026-12-21T07:27:12.070624+00:00 · QEMU emulator version 10.2.1 (Debian 1:10.2.1+ds-1ubuntu3.3)

内核 SHA-256 `2553b190c7f8b7b7172b32e7aefbaa44d01d3c28275f28f4cd9bec2a9b249da1`

游戏 SHA-256 `40caf16bf03e6cc1113ff241af2430a577ef143f5acd4bbcd6a52831e348880d`

开机断言在自制内核执行。操作场景用 QMP 发送键盘事件，并读取串口、屏幕、设备录音或客体状态。每项原始数据见证据目录，完整观测值见 results.json。

| 编号 | 结果 | 目的与步骤 | 预期 | 实际 | 单独运行 | 证据 |
|---|---|---|---|---|---|---|
| CLOCK-01 | PASS | 第一航段三次 F5，等 2.1 秒后 F9，按恢复实际耗时校正。 | 无旧时钟追赶，每次偏差小于 24 步。 | saved, later, restored, excess=[(86, 212, 94, -4.1), (98, 224, 107, -3.1), (110, 236, 118, -4.1)] | `python3 scripts/test.py --case CLOCK-01` | [日志](run-20261221-072712-182790/clocks/) |
