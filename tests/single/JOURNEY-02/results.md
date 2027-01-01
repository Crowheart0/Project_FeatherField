# Feather Field 实测记录

1/1 PASS, 0 FAIL

2026-12-31T13:42:38.693887+00:00 · QEMU emulator version 10.2.1 (Debian 1:10.2.1+ds-1ubuntu3.3)

内核 SHA-256 `a1d59eeb216afdacf60bcfeb737aeace7c43df655a3e5e810c9e00dbec3a990b`

游戏 SHA-256 `9dbe1abd0d09586e4a67a164cc6efe5524089a8c4b0798a1e5d5cf34761dfe96`

开机断言在自制内核执行。操作场景用 QMP 发送键盘事件，并读取串口、屏幕、设备录音或客体状态。每项原始数据见证据目录，完整观测值见 results.json。

| 编号 | 结果 | 目的与步骤 | 预期 | 实际 | 单独运行 | 证据 |
|---|---|---|---|---|---|---|
| JOURNEY-02 | PASS | 接续同一进度，组队后完成内航、外航和定向寻找，逐个核对相册 | 39 种照片都有来源与行为，海上 9 个鸟位全收录，18 枚成就、14 件礼物和 13 个通关标志全部点亮 | TEST JOURNEY-02 PASS | `python3 scripts/test.py --case JOURNEY-02` | [日志](run-20261231-134239-568085/boot/) |
