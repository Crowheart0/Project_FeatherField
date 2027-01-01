# Feather Field 实测记录

1/1 PASS, 0 FAIL

2026-12-21T02:21:58.818172+00:00 · QEMU emulator version 10.2.1 (Debian 1:10.2.1+ds-1ubuntu3.3)

内核 SHA-256 `634ec777d20fccef0b3f446aa8ef46a5eec58fd2fb6bee3fadd75bfa248efed7`

游戏 SHA-256 `6386759142a003b490ee22e90094b84adba7d1c93b5dabef77b29914f2c4605e`

开机断言在自制内核执行。操作场景用 QMP 发送键盘事件，并读取串口、屏幕、设备录音或客体状态。每项原始数据见证据目录，完整观测值见 results.json。

| 编号 | 结果 | 目的与步骤 | 预期 | 实际 | 单独运行 | 证据 |
|---|---|---|---|---|---|---|
| VOYAGE-04 | PASS | 外海三段逐段等鸟进入镜心，按 A 记录后 B 换段。 | 分段累计 1/2/3，第二段只发一次船铃，第三段点亮通关位和成就。 | legs/gift/pings/clear=[(1, 0, 0, 0), (2, 1, 1, 0), (3, 1, 1, 1)], badges=0x10001 | `python3 scripts/test.py --case VOYAGE-04` | [日志](run-20261221-022158-970421/marks/) |
