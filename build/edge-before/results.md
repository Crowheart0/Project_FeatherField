# Feather Field 实测记录

0/1 PASS, 1 FAIL

2026-12-20T15:33:03.502470+00:00 · QEMU emulator version 10.2.1 (Debian 1:10.2.1+ds-1ubuntu3.3)

内核 SHA-256 `864dbd9f5a1081718948fc2e41759c1701896d2f3514b613d232f53cf1051a36`

游戏 SHA-256 `e2a32fdc79a71fa25c326c8e521f1922c2ad5cc4e482644e19e1796ba568be52`

开机断言在自制内核执行。操作场景用 QMP 发送键盘事件，并读取串口、屏幕、设备录音或客体状态。每项原始数据见证据目录，完整观测值见 results.json。

| 编号 | 结果 | 目的与步骤 | 预期 | 实际 | 单独运行 | 证据 |
|---|---|---|---|---|---|---|
| BOOT-01 | FAIL | 启动系统，读取 PL011 | BOOT 标记，内核自测失败数 0 | 134 / 134 assertions, failures=['STATE-06', 'STATE-07', 'STATE-08'], unregistered=[] | `python3 scripts/test.py --case BOOT-01` | [日志](run-20261220-153303-811062/boot/) |
