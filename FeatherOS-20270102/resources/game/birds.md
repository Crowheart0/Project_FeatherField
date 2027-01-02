# 十二地观鸟手册

旅程从南汇出发，途经东南、西南，最后抵达辽宁；清关之后还可以集齐四位向导，从南汇码头出海远航。十二站每地可以观察九种鸟，出海航线另有九种远洋海鸟。不同地图会遇到同一种鸟，全程图鉴按物种去重，共收录三十九种。欧亚鸲作为特别访客，只在南汇登场。

## 地区与观察点

每格按游戏中由上到下的三个选项排列。林地包括林缘，草地包括邻近的灌木、花丛和树木。下表用于在游戏内定位鸟种。一地的名单可汇集多个季节的鸟种，例如江西的白鹤在鄱阳湖越冬，水雉在繁殖季出现。

| 地区 | 林地 | 湿地 | 草地 |
|---|---|---|---|
| 南汇 | 欧亚鸲、白头鹎、珠颈斑鸠 | 斑嘴鸭、白鹭、夜鹭 | 黑鸢、乌鸫、游隼 |
| 浙江 | 红头长尾山雀、雀鹰、红嘴蓝鹊 | 斑嘴鸭、鸳鸯、夜鹭 | 灰喜鹊、乌鸫、珠颈斑鸠 |
| 江苏 | 灰喜鹊、白头鹎、珠颈斑鸠 | 斑嘴鸭、白琵鹭、震旦鸦雀 | 黑鸢、白鹭、丹顶鹤 |
| 福建 | 红耳鹎、白头鹎、白鹇 | 斑嘴鸭、白胸翡翠、夜鹭 | 八哥、乌鸫、叉尾太阳鸟 |
| 江西 | 红嘴相思鸟、雀鹰、红嘴蓝鹊 | 斑嘴鸭、水雉、白鹤 | 八哥、乌鸫、白鹇 |
| 湖南 | 红嘴相思鸟、雀鹰、白鹇 | 斑嘴鸭、鸳鸯、夜鹭 | 黑鸢、乌鸫、白冠长尾雉 |
| 四川 | 红头长尾山雀、雀鹰、红腹锦鸡 | 斑嘴鸭、鸳鸯、夜鹭 | 红嘴相思鸟、乌鸫、红嘴蓝鹊 |
| 云南 | 红嘴相思鸟、雀鹰、白鹇 | 斑嘴鸭、白胸翡翠、夜鹭 | 红头长尾山雀、乌鸫、红嘴蓝鹊 |
| 贵州 | 红头长尾山雀、雀鹰、红腹锦鸡 | 斑嘴鸭、白鹭、夜鹭 | 红嘴相思鸟、乌鸫、白冠长尾雉 |
| 黑龙江 | 灰喜鹊、雀鹰、花尾榛鸡 | 斑嘴鸭、鸳鸯、丹顶鹤 | 黑鸢、白琵鹭、白尾海雕 |
| 吉林 | 灰喜鹊、雀鹰、花尾榛鸡 | 斑嘴鸭、鸳鸯、丹顶鹤 | 黑鸢、白琵鹭、白尾海雕 |
| 辽宁 | 灰喜鹊、雀鹰、珠颈斑鸠 | 斑嘴鸭、白琵鹭、黑脸琵鹭 | 黑鸢、白鹭、白尾海雕 |

## 出海图鉴补充

海上图鉴共有九种。内航含夜场可遇到褐鲣鸟、黑叉尾海燕、白额圆尾鹱、白额鹱与褐燕鹱。还缺鲣鸟或鹲时优先选外航。夜场用独立的三种鸟权重表。海上关卡设定为西太平洋远航，南汇是游戏中的出发地。详见[分布核对范围](../../docs/bird-distribution-audit.md)。

## 鸡形目收集成就

收录以下四种可获得 **GALLIFORM CLUB**，可跨站、跨行程累计。

| 物种编号 | 鸡形目物种 | 游戏观察点 |
|---|---|---|
| 23 | 白鹇 | 福建、湖南、云南林地或江西开阔地 |
| 24 | 红腹锦鸡 | 四川或贵州林地 |
| 26 | 白冠长尾雉 | 湖南或贵州开阔地 |
| 28 | 花尾榛鸡 | 黑龙江或吉林林地 |


## 图鉴

物种编号与地区名册见 `src/game/species_data.h`。图案用 `src/game/bird_art.h` 在 38 × 27 像素内绘制，保留贴翅的圆团轮廓。野外观察、拍摄和图鉴共用物种的基础画稿。

保护等级列转录自游戏内置标签。它与内部难度分开计算，未逐种重新核验最新评估。最佳时段列为陆地调查的游戏时段，海上按航线和航段生成。

| ID | 中文名 | 游戏英文名 | 学名 | 识别特征 | 内置标签 | 最佳时段 |
|---|---|---|---|---|---|---|
| 0 | 欧亚鸲 | EUROPEAN ROBIN | Erithacus rubecula | 一整块橙红色面胸、棕背，界面标记 GUEST | LC | 黎明 |
| 1 | 白头鹎 | LIGHT-VENTED BULBUL | Pycnonotus sinensis | 黑头、白色后颈、橄榄色背翅 | LC | 正午 |
| 2 | 珠颈斑鸠 | SPOTTED DOVE | Spilopelia chinensis | 灰头、粉褐胸、黑色白点颈斑、长尾 | LC | 黄昏 |
| 3 | 斑嘴鸭 | SPOT-BILLED DUCK | Anas zonorhyncha | 褐色斑纹、深色眼纹、黑嘴黄端 | LC | 正午 |
| 4 | 白鹭 | LITTLE EGRET | Egretta garzetta | 白色团子、小冠羽、黑嘴、黄脚 | LC | 黎明 |
| 5 | 夜鹭 | NIGHT HERON | Nycticorax nycticorax | 成鸟黑冠、灰翅、柔和红眼圈 | LC | 黄昏 |
| 6 | 黑鸢 | BLACK KITE | Milvus migrans | 飞行时展开明显的浅叉尾 | LC | 正午 |
| 7 | 乌鸫 | CHINESE BLACKBIRD | Turdus mandarinus | 采用成雄的黑色体羽、黄色嘴和眼圈 | LC | 黄昏 |
| 8 | 游隼 | PEREGRINE FALCON | Falco peregrinus | 青灰色背部与深色颊纹 | LC | 黎明 |
| 9 | 红头长尾山雀 | BLACK-THROATED TIT | Aegithalos concinnus | 栗色头顶与黑眼纹间分界清楚，白颊下露出黑喉斑 | LC | 黎明 |
| 10 | 鸳鸯 | MANDARIN DUCK | Aix galericulata | 雄鸟，橙色帆状翼羽、白眉和红嘴 | LC | 黎明 |
| 11 | 红嘴蓝鹊 | RED-BILLED BLUE MAGPIE | Urocissa erythroryncha | 红嘴黑头、白色后头斑，蓝尾末端带白 | LC | 黎明 |
| 12 | 灰喜鹊 | AZURE-WINGED MAGPIE | Cyanopica cyanus | 黑帽、浅色喉、灰褐身与天蓝色长尾 | LC | 黎明 |
| 13 | 白琵鹭 | EURASIAN SPOONBILL | Platalea leucorodia | 白色体羽、浅黄颈带，黑嘴末端膨成小匙 | LC | 黎明 |
| 14 | 震旦鸦雀 | REED PARROTBILL | Paradoxornis heudei | 黄褐色体羽、斜行黑颊纹、深而厚的黄嘴 | NT | 黄昏 |
| 15 | 红耳鹎 | RED-WHISKERED BULBUL | Pycnonotus jocosus | 竖起的黑冠、白颊上的红斑与红色尾下覆羽 | LC | 黎明 |
| 16 | 白胸翡翠 | WHITE-THROATED KINGFISHER | Halcyon smyrnensis | 栗色头、白胸、蓝绿色翼及长而直的红嘴 | LC | 黎明 |
| 17 | 叉尾太阳鸟 | FORK-TAILED SUNBIRD | Aethopyga christinae | 雄鸟，绿色顶、紫喉、红胸、分叉尾与下弯细嘴 | LC | 黎明 |
| 18 | 八哥 | CRESTED MYNA | Acridotheres cristatellus | 额羽翘起，近黑体羽上有白翼斑，嘴呈淡象牙色 | LC | 正午 |
| 19 | 水雉 | PHEASANT-TAILED JACANA | Hydrophasianus chirurgus | 繁殖羽，金色后颈连白头，尾端上翘，脚趾向两边展开 | LC | 黎明 |
| 20 | 白鹤 | SIBERIAN CRANE | Leucogeranus leucogeranus | 白羽、红色裸脸、长嘴、粉红脚，翼端一点黑 | CR | 黄昏 |
| 21 | 红嘴相思鸟 | RED-BILLED LEIOTHRIX | Leiothrix lutea | 短红嘴、黄喉橙胸，橄榄色折翼上有红黄两道羽缘 | LC | 黎明 |
| 22 | 雀鹰 | EURASIAN SPARROWHAWK | Accipiter nisus | 短圆翼与修长尾羽 | LC | 正午 |
| 23 | 白鹇 | SILVER PHEASANT | Lophura nycthemera | 雄鸟，红脸、黑冠与黑腹，银白背翅带黑纹，长尾近白 | LC | 黄昏 |
| 24 | 红腹锦鸡 | GOLDEN PHEASANT | Chrysolophus pictus | 雄鸟以金黄色冠羽、橙黑相间的披肩和鲜红色胸腹辨认 | LC | 黄昏 |
| 25 | 白尾海雕 | WHITE-TAILED EAGLE | Haliaeetus albicilla | 白色楔形尾羽与粗壮浅色喙 | LC | 黄昏 |
| 26 | 白冠长尾雉 | REEVES PHEASANT | Syrmaticus reevesii | 白色头顶与黑色面纹相连，细长尾羽带横斑 | VU | 黎明 |
| 27 | 丹顶鹤 | RED-CROWNED CRANE | Grus japonensis | 红色头顶、黑颈与白色体羽 | VU | 黄昏 |
| 28 | 花尾榛鸡 | HAZEL GROUSE | Tetrastes bonasia | 褐灰体羽散布深色斑点，雄鸟黑喉斑外缘有一圈白色 | LC | 黄昏 |
| 29 | 黑脸琵鹭 | BLACK-FACED SPOONBILL | Platalea minor | 黑脸连着黑色匙形长嘴，体羽近白 | EN | 黄昏 |
| 30 | 蒙面鲣鸟 | MASKED BOOBY | Sula dactylatra | 白色体羽、黑色面罩与飞羽，嘴蓝灰 | LC | 按航段 |
| 31 | 褐鲣鸟 | BROWN BOOBY | Sula leucogaster | 深褐头背与白腹对比鲜明，嘴黄 | LC | 按航段 |
| 32 | 红脚鲣鸟 | RED-FOOTED BOOBY | Sula sula | 白色体羽、黑翼尖，脚鲜红 | LC | 按航段 |
| 33 | 黑叉尾海燕 | SWINHOES STORM PETREL | Hydrobates monorhis | 通体暗色，尾端略分叉 | LC | 按航段 |
| 34 | 红尾鹲 | RED-TAILED TROPICBIRD | Phaethon rubricauda | 黑面罩与两条鲜红尾羽飘带 | LC | 按航段 |
| 35 | 白尾鹲 | WHITE-TAILED TROPICBIRD | Phaethon lepturus | 黑眼线与金色嘴，白色尾羽飘带 | LC | 按航段 |
| 36 | 白额圆尾鹱 | BONIN PETREL | Pterodroma hypoleuca | 额白、顶黑，背与翼有深色 M 形纹 | VU | 按航段 |
| 37 | 白额鹱 | STREAKED SHEARWATER | Calonectris leucomelas | 褐色背、白色下体，额部淡色细纹 | NT | 按航段 |
| 38 | 褐燕鹱 | BULWERS PETREL | Bulweria bulwerii | 全身烟黑，翼上有一道淡色斜带 | LC | 按航段 |

夜鹭英文名在 240 × 160 界面中缩短为 Night Heron，完整英文名为 Black-crowned Night Heron。斑嘴鸭采用东亚种 Anas zonorhyncha。乌鸫采用 Turdus mandarinus，部分早期资料使用合并分类时的 T. merula。珠颈斑鸠也见于旧名 Streptopelia chinensis。

## 选种依据与历史参考资料

以下沿用项目参考文献。部分资料还提及早期版本的候选物种，当前关卡以本页鸟位表为准。

- [上海市绿化和市容管理局：上植飞羽·六月鸟讯](https://lhsr.sh.gov.cn/shhx/20210630/069252daa6404305b53f8244f0de2d94.html)，列出上海植物园常见的白头鹎、乌鸫、珠颈斑鸠、树麻雀等。
- [上海市绿化和市容管理局：辰山植物园冬季常见鸟类](https://lhsr.sh.gov.cn/shhx/20231220/17c216ff9d40484482d41aeeead67180.html)，介绍夜鹭、白鹭及白鹡鸰等在园内的观察情况。
- [《上海常见湿地水鸟绘本》](https://www.mee.gov.cn/ywgz/xcjy/xccpzyk/dw/201903/P020190402438400957755.pdf)，上海市环境保护局指导，生态环境部网站提供，作为本地湿地鸟类参考。
- [上海市绿化和市容管理局：有重要生态、科学、社会价值的陆生野生动物名录](https://lhsr.sh.gov.cn/sydwml/)，核对斑嘴鸭 Anas zonorhyncha、白鹭 Egretta garzetta、夜鹭 Nycticorax nycticorax 等名称。名录本身不用于推断当地常见程度。

- 浙江平阳坑湿地公园附表收录红头长尾山雀和红嘴蓝鹊。杭州西湖有鸳鸯育雏记录。[瑞安市政府发布的规划附表](https://www.ruian.gov.cn/module/download/downfile.jsp?classid=0&filename=b0bcb0eaf2f548699e45b166222fe9e3.pdf) · [杭州西湖鸳鸯育雏记录](https://www.ehangzhou.gov.cn/2023-05/10/c_284733.htm)
- 江苏淮安的环境调查将灰喜鹊列入农田林带鸟类。江苏省林科院与保护区在洪泽湖湿地的鸟类专项调查收录白琵鹭与震旦鸦雀。[江苏淮安调查报告](https://www.zghaq.gov.cn/upload/2025-07/58eb4ca5-896b-4d91-8665-eddc2b24bd2d.pdf) · [江苏省林科院洪泽湖调查](https://www.jaf.ac.cn/index.php?s=%2FMobile%2FShow%2Findex%2Fcid%2F17%2Fid%2F1193.html)
- 福建可门一带的环境调查收录红耳鹎。福建省林业局名录收录白胸翡翠，省鸟类观察年报记录了叉尾太阳鸟。[福建可门鸟类调查](https://sthjt.fujian.gov.cn/zwgk/gsgg/202306/P020230612583378467063.pdf) · [福建省林业局陆生野生动物名录](https://lyj.fujian.gov.cn/bmsjk/201912/t20191216_5153315.htm) · [福建省鸟类观察年报报道](https://www.fujian.gov.cn/xwdt/fjyw/202303/t20230317_6132369.htm)
- 江西潦河流域调查列有八哥。江西省林业局记录了鄱阳湖的白鹤越冬与水雉夏季繁殖。[潦河流域规划环评](https://anyi.nc.gov.cn/ayxzf/xsljgggs2021/202411/19363be83b9346cfb37f90bad5b044ff/files/附件1%20环评征求意见稿-江西省潦河流域综合规划修编（下游河段调整）环境影响报告书-20241118094801860.pdf) · [国家林草局转江西鄱阳湖季节观察](https://www.forestry.gov.cn/lyj/1/dzbhdt/20260319/663941.html)
- 湖南高望界自然保护区记录有红嘴相思鸟和白鹇。湖南省林业局的历史名录还列有黄腹山雀，学名使用旧属名 Parus。[高望界红嘴相思鸟记录](https://www.hunan.gov.cn/topic/zyhbdc/hbdcdt/202406/t20240606_33321648.html) · [高望界红外相机监测中的白鹇](https://lyj.hunan.gov.cn/lyj/xxgk_71167/gzdt/mtkl/202605/t20260520_33980841.html) · [湖南省林业局历史名录](https://lyj.hunan.gov.cn/bsfw_71195/ggfw/ysdzw/201512/t20151229_2841425.html)

- 四川唐家河的巡护员记录了针对红腹锦鸡设置相机的监测方法，云南玉龙雪山的红外相机拍到白腹锦鸡。贵州道真大沙河的国家重要栖息地名录同时列有红腹锦鸡和白冠长尾雉。[四川唐家河监测](https://www.forestry.gov.cn/c/www/zrgjgy/674245.jhtml) · [云南玉龙雪山监测](https://lcj.yn.gov.cn/html/2021/zuixindongtai_0511/62480.html) · [国家林草局栖息地名录，第 569 项](https://www.forestry.gov.cn/u/cms/www/202312/19210325f35c.pdf)
- 吉林省林草局的丹顶鹤资料列有吉林和黑龙江的分布，吉林龙湾自然保护区记录有花尾榛鸡。[吉林省林草局丹顶鹤资料](https://jllc.jl.gov.cn/ztzl/ysdzwbh/ysdzwbh_ysdwkp/ysdzwbh_nl/202303/t20230305_2886331.html) · [吉林龙湾保护区鸟类记录](https://jllc.jl.gov.cn/xxfb/xydt/jlyw/202404/t20240408_3136711.html)
- 辽宁老秃顶子自然保护区记录有花尾榛鸡。辽宁庄河石城乡设有黑脸琵鹭保护区，形人坨岛有繁殖记录。[辽宁老秃顶子保护区](https://sthj.ln.gov.cn/sthj/hjgl/stbh/0A45131979F94B60BE174F086E4E7851/index.shtml) · [庄河石城乡黑脸琵鹭保护区](https://sthj.ln.gov.cn/sthj/hjgl/stbh/7C83AD9FD3754FB4B647FEC4873AAB12/index.shtml)

像素图案均为原创。资料用于核对记录、名称与外观。
