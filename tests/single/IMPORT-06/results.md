# Feather Field 实测记录

1/1 PASS, 0 FAIL

2026-12-31T14:11:22.318025+00:00 · QEMU emulator version 10.2.1 (Debian 1:10.2.1+ds-1ubuntu3.3)

内核 SHA-256 `8a901158444e110a08dfe2be7c70b39e887417d211e08e4db1d6d9b9e4a9979f`

游戏 SHA-256 `c0ddedae930f71f1596cc66f60f725730611f570a91ae04c3573165418717cb9`

开机断言在自制内核执行。操作场景用 QMP 发送键盘事件，并读取串口、屏幕、设备录音或客体状态。每项原始数据见证据目录，完整观测值见 results.json。

| 编号 | 结果 | 目的与步骤 | 预期 | 实际 | 单独运行 | 证据 |
|---|---|---|---|---|---|---|
| IMPORT-06 | PASS | 分别导入两版手记存档 | 继承照片、收藏、队伍、四季和赴约，补回交谈和礼物，清除临时操作状态 | {'friends_0': 7, 'friends_1': 2, 'squad': 30, 'favorite': 1, 'first_photo': 1, 'best_photo': 1, 'photo_0': 15, 'behavior_0': 8, 'origin_0': 1, 'visits_0': 2, 'seasonal_0': 1, 'record_count': 1, 'trail_mode': 1}, second controls=[0, 0, 0] | `python3 scripts/test.py --case IMPORT-06` | [日志](run-20261231-141122-762138/menu/) |
