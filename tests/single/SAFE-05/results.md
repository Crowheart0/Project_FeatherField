# Feather Field 实测记录

1/1 PASS, 0 FAIL

2026-12-21T08:36:40.192506+00:00 · QEMU emulator version 10.2.1 (Debian 1:10.2.1+ds-1ubuntu3.3)

内核 SHA-256 `61836e6e440ca06343d9058c6ec5a231c9882618e66a093fe00db9432792301f`

游戏 SHA-256 `9dbe1abd0d09586e4a67a164cc6efe5524089a8c4b0798a1e5d5cf34761dfe96`

开机断言在自制内核执行。操作场景用 QMP 发送键盘事件，并读取串口、屏幕、设备录音或客体状态。每项原始数据见证据目录，完整观测值见 results.json。

| 编号 | 结果 | 目的与步骤 | 预期 | 实际 | 单独运行 | 证据 |
|---|---|---|---|---|---|---|
| SAFE-05 | PASS | 拍摄后取消退出，再保存退出并重启读档 | 取消保留两次拍摄，重启后恢复分数、相片和调查进度 | {'score': (10, 10), 'seen': (3, 3), 'energy': (5, 5), 'photo_0': (6, 6), 'record_count': (2, 2)} | `python3 scripts/test.py --case SAFE-05` | [日志](run-20261221-083640-255717/quit/) |
