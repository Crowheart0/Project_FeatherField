# Feather Field 实测记录

1/1 PASS, 0 FAIL

2026-12-21T02:16:57.079089+00:00 · QEMU emulator version 10.2.1 (Debian 1:10.2.1+ds-1ubuntu3.3)

内核 SHA-256 `93669f98042d8667633fc33a368a49f1b149d1cb37b39ca4e99bb4647694d616`

游戏 SHA-256 `4d72aae3f3dfbe1c0433fb118215320240017c011c6e182c3842243858942692`

开机断言在自制内核执行。操作场景用 QMP 发送键盘事件，并读取串口、屏幕、设备录音或客体状态。每项原始数据见证据目录，完整观测值见 results.json。

| 编号 | 结果 | 目的与步骤 | 预期 | 实际 | 单独运行 | 证据 |
|---|---|---|---|---|---|---|
| BOOT-01 | PASS | 启动系统，读取 PL011 | BOOT 标记，内核自测失败数 0 | 140 / 140 assertions, failures=[], unregistered=[] | `python3 scripts/test.py --case BOOT-01` | [日志](run-20261221-021657-195129/boot/) |
