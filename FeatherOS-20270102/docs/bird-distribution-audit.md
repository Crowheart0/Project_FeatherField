# 关卡鸟表与真实分布的核对范围

本轮核对的是游戏实际采用的 117 个鸟位与 [13 地名册](province-bird-catalog.json) 的一致性。原始名册按全年省域记录组织，不能据此推出某一天、某个公园必然能遇到某种鸟。项目内的三天、费用、稀有度、夜航权重都是玩法设置。本次未逐一重新审定最新保护等级或每个物种的季节性记录。

## 游戏内可复核的条件

- [鸟位表](../src/game/species_data.h) 分十二个陆地站点与一条海上航线，每张地图有九个不同 ID。图鉴全国去重，共 39 种。站点对照和 ID 见[玩家鸟表](../resources/game/birds.md)。
- 南汇的欧亚鸲是特别访客。它可以被主动拍摄，但不进随机惊飞名单。红耳鹎只排在福建。黑龙江与吉林的九个鸟位相同，均无红耳鹎。
- 鸡形目成就要求四种鸟，分别为白鹇、红腹锦鸡、白冠长尾雉、花尾榛鸡。白尾海雕不计入。
- 海上路线是由上海出发的西太平洋远航。内航日间生成 ID 31、33、37、38，外航日间可生成 30 至 38。两线夜间使用 ID 36、38 各 7/16，ID 37 占 2/16。这些是抽签表的比例，实际遭遇还取决于随机序列和空位。
- 复查可运行 `python3 scripts/check_species.py`，再用统一入口分别运行 ECO-01、ECO-02、LAND-10、SEA-07、SEA-08。宿主补充检查 `python3 scripts/check_field_native.py` 中的 ecology 检查惊飞与拍摄身份一致。

## 继续核对可用的资料

现有[选种资料](../resources/game/birds.md#选种依据与历史参考资料)保留了地方调查、保护区和名录链接。东北部分还可对照[东北林业大学](https://ls.nefu.edu.cn/info/1042/1882.htm)、[黑龙江省鸟类清单](https://avibase.bsc-eoc.org/checklist.jsp?lang=EN&list=clements&region=cnhg)、[吉林省林草局](https://jllc.jl.gov.cn/ztzl/ysdzwbh/ysdzwbh_ysdwkp/ysdzwbh_nl/202512/t20251223_3525074.html)和[辽宁省林草局](https://lyt.ln.gov.cn/lyt/xxgk/zcwj/slyhcyjbgswj/985B2EAF0E9948D1B1F911F3E7322A72/index.shtml)的公开资料。海上可另查[白额圆尾鹱](https://dlnr.hawaii.gov/wildlife/birds/bonin-petrel/)和[黑叉尾海燕](https://singaporebirds.com/species/swinhoes-storm-petrel/)资料。

后续若加入真实月份，建议给每个地点与物种组合增设月份、记录来源、记录年份和常见程度，再由地图惊飞、向导线索与摄影战共用一份筛选结果。只有保护名录条目时，仍需补观察地点与时段证据。
