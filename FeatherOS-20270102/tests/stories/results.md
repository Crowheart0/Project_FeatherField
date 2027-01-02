# 同行与秘境专项

整组用 `python3 scripts/test.py --stories`。下表列出单项命令和本批次的完整记录。

|编号|结果|目的|预期|实测|命令|证据|
|---|---|---|---|---|---|---|
| [STORY-01](STORY-01.json) | PASS | 在独立 ARM 测试内核枚举十二站的委托与观察点 | 24 条委托和 12 处观察点断言全部通过，内核自检无故障 | EXTRA STORY PASS checks=1202 observed=24 failed_line=0 / EXTRA HIDE PASS checks=473 observed=12 failed_line=0 | `python3 scripts/test.py --case STORY-01` | [日志](run-20270102-122553-971239/STORY-01/output.log) |
| [STORY-02](STORY-02.json) | PASS | 南汇领章、改选、拍鸭、保存、交付，三次冷启动读双槽 | 同一张优惠券只用一次，委托和回信持久化，输入和屏幕证据齐全 | PASS three boots / two slots / PL050 & PL110 / zero faults | `python3 scripts/test.py --case STORY-02` | [日志](run-20270102-122553-971239/STORY-02/output.log) |
| [STORY-03](STORY-03.json) | PASS | 选择另一条委托，回退快照，赴约、领礼并签约，重启后再调查 | 三颗心、回信、礼物及船员不丢失，F5 和 F9 恢复原目标 | PASS 3 hearts + alternate reply + F5/F9 + original gift & crew + cold reload + new trip | `python3 scripts/test.py --case STORY-03` | [日志](run-20270102-122553-971239/STORY-03/output.log) |
| [STORY-04](STORY-04.json) | PASS | 宿主调用实际游戏绘制代码，扫描标题、对话、线索和相册 | 至少检查 1710 个 240×160 画面，文字越界或重叠为零 | pages=1710 text_issues=0 | `python3 scripts/test.py --case STORY-04` | [日志](run-20270102-122553-971239/STORY-04/output.log) |
