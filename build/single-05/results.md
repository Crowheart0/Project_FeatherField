# Feather Field 实测记录

1/1 PASS, 0 FAIL

2026-12-21T02:32:14.781723+00:00 · QEMU emulator version 10.2.1 (Debian 1:10.2.1+ds-1ubuntu3.3)

内核 SHA-256 `8cc2188bfbad8441a0d13158bc0012c70ec62c2fb63c1fff32e150e6f7677d68`

游戏 SHA-256 `9e850e2d24cf19c8ae266bd0aabc4c4b3299235a27240ab40894fa0be9745b1c`

开机断言在自制内核执行。操作场景用 QMP 发送键盘事件，并读取串口、屏幕、设备录音或客体状态。每项原始数据见证据目录，完整观测值见 results.json。

| 编号 | 结果 | 目的与步骤 | 预期 | 实际 | 单独运行 | 证据 |
|---|---|---|---|---|---|---|
| UPGRADE-05 | PASS | 在黑龙江按正常体力分两程拍到八种和第九种，再跨程重复拍第九种。 | 本站从 8/9 变为 9/9，本程为 1/9，当地专家仅触发一次，第十张零失误照片仍独立发奖。 | TEST UPGRADE-05 PASS | `python3 scripts/test.py --case UPGRADE-05` | [日志](run-20261221-023214-907608/boot/) |
