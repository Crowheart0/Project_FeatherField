# Feather Field 实测记录

0/1 PASS, 1 FAIL

2026-12-21T02:03:10.616074+00:00 · QEMU emulator version 10.2.1 (Debian 1:10.2.1+ds-1ubuntu3.3)

内核 SHA-256 `e9f99280a2c082b48e7ffb894cdc0af1af2fa4275d0e60eafaedbb281bb2467f`

游戏 SHA-256 `9d76d1c7ecb06393055122a9591fe43df87ecaff2f5aac53e7fc41454d4353c5`

开机断言在自制内核执行。操作场景用 QMP 发送键盘事件，并读取串口、屏幕、设备录音或客体状态。每项原始数据见证据目录，完整观测值见 results.json。

| 编号 | 结果 | 目的与步骤 | 预期 | 实际 | 单独运行 | 证据 |
|---|---|---|---|---|---|---|
| BOOT-01 | FAIL | 启动系统，读取 PL011 | BOOT 标记，内核自测失败数 0 | 140 / 140 assertions, failures=['UPGRADE-01', 'UPGRADE-02', 'UPGRADE-03', 'UPGRADE-04'], unregistered=[] | `python3 scripts/test.py --case BOOT-01` | [日志](run-20261221-020310-723398/boot/) |
