# Feather Field 实测记录

1/1 PASS, 0 FAIL

2026-12-20T15:46:03.887816+00:00 · QEMU emulator version 10.2.1 (Debian 1:10.2.1+ds-1ubuntu3.3)

内核 SHA-256 `e9325516c59923bf51f2caceb43db92c15f55d4b445788f14e368273b4bae105`

游戏 SHA-256 `9d76d1c7ecb06393055122a9591fe43df87ecaff2f5aac53e7fc41454d4353c5`

开机断言在自制内核执行。操作场景用 QMP 发送键盘事件，并读取串口、屏幕、设备录音或客体状态。每项原始数据见证据目录，完整观测值见 results.json。

| 编号 | 结果 | 目的与步骤 | 预期 | 实际 | 单独运行 | 证据 |
|---|---|---|---|---|---|---|
| STATE-06 | PASS | 用 512 个种子进入找鸟，比较初始坐标和第六步的首次跳动 | 目标可出现在视野外，初始横纵偏移分别不超过 96、40，每轴首次移动在 −3 至 4 像素内 | TEST STATE-06 PASS | `python3 scripts/test.py --case STATE-06` | [日志](run-20261220-154603-945327/boot/) |
