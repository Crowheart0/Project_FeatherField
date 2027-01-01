# Feather Field 实测记录

1/1 PASS, 0 FAIL

2027-01-01T12:27:19.699802+00:00 · QEMU emulator version 10.2.1 (Debian 1:10.2.1+ds-1ubuntu3.3)

内核 SHA-256 `dd0a615eff857a54cd4264981c8556c5764a23b01e19149b981bbffe2485c696`

游戏 SHA-256 `daacdcc1ee93cb49a1fee6c4de38a64f5f0da4bbefdff8e14ed8179a4e5cb90e`

开机断言在自制内核执行。操作场景用 QMP 发送键盘事件，并读取串口、屏幕、设备录音或客体状态。每项原始数据见证据目录，完整观测值见 results.json。

| 编号 | 结果 | 目的与步骤 | 预期 | 实际 | 单独运行 | 证据 |
|---|---|---|---|---|---|---|
| BOOT-01 | PASS | 启动系统，读取 PL011 | BOOT 标记，内核自测失败数 0 | 164 / 164 assertions, failures=[], unregistered=[] | `python3 scripts/test.py --case BOOT-01` | [日志](run-20270101-122720-302112/boot/) |
