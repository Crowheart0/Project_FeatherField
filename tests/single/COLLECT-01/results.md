# Feather Field 实测记录

1/1 PASS, 0 FAIL

2026-12-31T18:47:13.474581+00:00 · QEMU emulator version 10.2.1 (Debian 1:10.2.1+ds-1ubuntu3.3)

内核 SHA-256 `8a901158444e110a08dfe2be7c70b39e887417d211e08e4db1d6d9b9e4a9979f`

游戏 SHA-256 `c0ddedae930f71f1596cc66f60f725730611f570a91ae04c3573165418717cb9`

开机断言在自制内核执行。操作场景用 QMP 发送键盘事件，并读取串口、屏幕、设备录音或客体状态。每项原始数据见证据目录，完整观测值见 results.json。

| 编号 | 结果 | 目的与步骤 | 预期 | 实际 | 单独运行 | 证据 |
|---|---|---|---|---|---|---|
| COLLECT-01 | PASS | 无辅助键盘走完南汇三天，依次拍摄鸟位 0、4、8 / 6、1、3、7 / 2、5，每天完成委托并核对体力 | 体力依次剩 1、0、1，三枚印章，九种均收录，76 分，进入结算且无故障 | days=3, energy=1/0/1, stamps=7, seen=511, score=76, phase=2, fault=0 | `python3 scripts/test.py --case COLLECT-01` | [日志](run-20261231-184714-041123/collection/) |
