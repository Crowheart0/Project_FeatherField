# 羽野手记修复复测

[原始复查](../postbook-audit.md)记录了改动前的现象。[正式用例](../test-cases.md)与[实测表](../../tests/results/results.md)列出自制内核中的验证步骤与实际结果。操作说明见[玩法指南](../play-guide.md)。

| 问题 | 修复后的行为 | 验证 |
|---|---|---|
| F01 旧档向导关系 | 交谈和礼物各自恢复，有证据的赴约记录保留。两版手记的照片、收藏、行为、队伍与四季记录均可导入。 | IMPORT-05、IMPORT-06、IMPORT-07 |
| F02 退出丢失进度 | 确认页用 B 继续、A 保存退出、Enter 放弃。保存失败留在当前游戏。退回暂停菜单会清除空槽读档错误。 | SAFE-04、SAFE-05、SAVE-02、SAVE-03、RESET-01 |
| F03 约拍目标不一致 | 名称、时段与预约均使用可拍的候补。提前拍只收照片，可以另约。无候选时不覆盖其他预约。 | GUIDE-04、GUIDE-05 |
| F04 计划体力 | 预览扣除通行证并计入地区返还。靠首拍金区返还的计划显示 FIRST SHOT GOLD。 | PLAN-01、PLAN-02 |
| F05 回看改变航线 | 回看保留航线和目标，改选或取消时才清除目标。 | STATE-08、VOYAGE-06 |
| F06 跟拍提示与快门偏差 | 选同一只可见鸟，平移后还需连续保持至少六步。 | DECK-01 至 DECK-04 |
| F07 临时菜单切歌、长按连触发 | 标题和码头菜单沿用来源曲目，系统热键释放后才能再次触发。 | TRACK-03、INPUT-06 |
| F08 证据损坏未被识别 | 检查音频采样、按键、截图、串口、报告与构建文件。启动组先等待真实音频输出。 | BOOT-01 和 `python3 scripts/verify_results.py --challenge` |
| F09 工程与旧包不一致 | 单独打包，验证清单与压缩内容，解压到临时目录重建后复测。 | [打包与复验命令](../../README.md) |

## 规则补充检查

以下是宿主机上的组合检查，不另计入 QEMU 通过数。请在 Ubuntu 工程根目录运行。两个检查共用当前游戏规则，判断日计划时用真实按键处理函数依次尝试两次快门，与预览计算的可选集合比较。枚举的路径最多包含四次前置拍摄，有重复状态。

```bash
mkdir -p build
gcc -std=c99 -O2 -Isrc/game docs/review-evidence/logic.c src/game/rules.c -o build/check-pairs
build/check-pairs
gcc -std=c99 -O2 -Isrc/game docs/repair-checks/repaired_edges.c src/game/rules.c -o build/check-edges
build/check-edges
```

| 目的 | 预期 | 本次结果 |
|---|---|---|
| PLAN-02 对照两拍计划 | 可连续完成的计划无误报、无漏报 | [31,208 条路径，误报 0、漏报 0](repair-logic-final.log) |
| GUIDE-04 检查 12 站、两种回复、三个时段、512 种已拍组合 | A 选择和 Tab 预约一致，无候选时保留旧预约 | [36,864 组，含 1,816 组空名单、23,784 组候补，差异 0](repaired-edges.log) |
| DECK-04 两只海鸟完全重叠，在普通和 LAN 模式下逐步改变移镜时机 | 可见目标和快门一致，移镜前后计时均符合条件才授章 | [44 种时机，差异 0](repaired-edges.log) |

修复包不含个人存档与演示视频。旧档导入后回到地图，当前行程的分数和取景位置不继承。请保留旧槽，另外保存到空槽。
