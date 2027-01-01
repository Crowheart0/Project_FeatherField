# Feather Field 实测记录

1/1 PASS, 0 FAIL

2026-12-21T07:28:58.981393+00:00 · QEMU emulator version 10.2.1 (Debian 1:10.2.1+ds-1ubuntu3.3)

内核 SHA-256 `2553b190c7f8b7b7172b32e7aefbaa44d01d3c28275f28f4cd9bec2a9b249da1`

游戏 SHA-256 `40caf16bf03e6cc1113ff241af2430a577ef143f5acd4bbcd6a52831e348880d`

开机断言在自制内核执行。操作场景用 QMP 发送键盘事件，并读取串口、屏幕、设备录音或客体状态。每项原始数据见证据目录，完整观测值见 results.json。

| 编号 | 结果 | 目的与步骤 | 预期 | 实际 | 单独运行 | 证据 |
|---|---|---|---|---|---|---|
| TRAIL-02 | PASS | 读回循声存档，选择未拍鸟，尝试直接按 A，再校准方向。 | 初始不能跳过，移动后可观察。 | phase=4, solved=1 | `python3 scripts/test.py --case TRAIL-02` | [日志](run-20261221-072859-068578/prints/) |
