# Feather Field 实测记录

1/1 PASS, 0 FAIL

2026-12-31T13:48:59.372857+00:00 · QEMU emulator version 10.2.1 (Debian 1:10.2.1+ds-1ubuntu3.3)

内核 SHA-256 `a1d59eeb216afdacf60bcfeb737aeace7c43df655a3e5e810c9e00dbec3a990b`

游戏 SHA-256 `9dbe1abd0d09586e4a67a164cc6efe5524089a8c4b0798a1e5d5cf34761dfe96`

开机断言在自制内核执行。操作场景用 QMP 发送键盘事件，并读取串口、屏幕、设备录音或客体状态。每项原始数据见证据目录，完整观测值见 results.json。

| 编号 | 结果 | 目的与步骤 | 预期 | 实际 | 单独运行 | 证据 |
|---|---|---|---|---|---|---|
| PERSIST-02 | PASS | 用游戏菜单存满四槽，在覆盖确认前、写入中点及提交后分别关闭并重启 QEMU | 确认前四槽不变，半写槽被拒绝，其余三槽逐字节不变，修复后重启可恢复新生境 | watchpoint=0x10c0000, stop=debug, interrupted=[2147549184, 3, 2147549184, 2147549184], unaffected=3/3, reloaded habitat=1 | `python3 scripts/test.py --case PERSIST-02` | [日志](run-20261231-134900-077890/interrupted_save/) |
