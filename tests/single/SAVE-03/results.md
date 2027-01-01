# Feather Field 实测记录

1/1 PASS, 0 FAIL

2026-12-31T14:11:13.482228+00:00 · QEMU emulator version 10.2.1 (Debian 1:10.2.1+ds-1ubuntu3.3)

内核 SHA-256 `8a901158444e110a08dfe2be7c70b39e887417d211e08e4db1d6d9b9e4a9979f`

游戏 SHA-256 `c0ddedae930f71f1596cc66f60f725730611f570a91ae04c3573165418717cb9`

开机断言在自制内核执行。操作场景用 QMP 发送键盘事件，并读取串口、屏幕、设备录音或客体状态。每项原始数据见证据目录，完整观测值见 results.json。

| 编号 | 结果 | 目的与步骤 | 预期 | 实际 | 单独运行 | 证据 |
|---|---|---|---|---|---|---|
| SAVE-03 | PASS | 空槽读档 | 拒绝载入，分数、体力和记录不变，返回暂停菜单后清除读档错误 | error=1->0 screen=2 score=0->0 energy=9->9 | `python3 scripts/test.py --case SAVE-03` | [日志](run-20261231-141114-160493/save_edges/) |
