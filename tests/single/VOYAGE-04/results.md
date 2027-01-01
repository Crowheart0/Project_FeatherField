# Feather Field 实测记录

1/1 PASS, 0 FAIL

2026-12-31T18:46:51.242961+00:00 · QEMU emulator version 8.2.2 (Debian 1:8.2.2+ds-0ubuntu1)

内核 SHA-256 `8a901158444e110a08dfe2be7c70b39e887417d211e08e4db1d6d9b9e4a9979f`

游戏 SHA-256 `c0ddedae930f71f1596cc66f60f725730611f570a91ae04c3573165418717cb9`

开机断言在自制内核执行。操作场景用 QMP 发送键盘事件，并读取串口、屏幕、设备录音或客体状态。每项原始数据见证据目录，完整观测值见 results.json。

| 编号 | 结果 | 目的与步骤 | 预期 | 实际 | 单独运行 | 证据 |
|---|---|---|---|---|---|---|
| VOYAGE-04 | PASS | 外海三段逐段等鸟进入镜心，按 A 记录后 B 换段。 | 分段累计 1/2/3，第二段只发一次船铃，第三段点亮通关位和成就。 | legs/gift/pings/clear=[(1, 0, 0, 0), (2, 1, 1, 0), (3, 1, 1, 1)], badges=0x10001 | `python3 scripts/test.py --case VOYAGE-04` | [日志](run-20261231-184651-734250/marks/) |
