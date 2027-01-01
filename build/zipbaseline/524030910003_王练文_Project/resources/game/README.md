# 羽野手记 · 游戏资源与运行说明

《羽野手记》是本项目自制的 ARM-only GBA 游戏。鸟类、角色、十二张步行地图、观察场景和像素字形均由项目代码绘制。题材借鉴 Wingspan 中鸟类与栖息地的关系。栖息地、稀有度、体力成本和最佳时段是游戏规则。鸟种中英文名、学名、特征与来源另列在[鸟类说明](birds.md)。

## 游戏规则与资源

| 区域 | 地图与向导所在省市 | 特有机制 | 区域首领 |
|---|---|---|---|
| 长三角 | 上海、浙江、江苏 | 在步道潮汐牌领取一次跨栖息地通行证 | 震旦鸦雀 |
| 东南山湖 | 福建、江西、湖南 | 跨栖息地免费，零失误中央金格快门恢复 1 体力 | 白鹇 |
| 西南山地 | 四川、云南、贵州 | 本地警觉费减 1，连续两次最佳时段拍摄恢复 2 体力 | 白冠长尾雉 |
| 东北雪林 | 黑龙江、吉林、辽宁 | 跟焦多 16 步，零失误飞行照片提供一次罚费护盾 | 黑脸琵鹭 |

每站在三种栖息地安排九个当地位置。各省出现的同一种鸟共用一个全局物种编号，五页图鉴共 30 种。首区和第二区各站需记录 3、4、5 种；第三区和第四区各需 4、5、6 种。每区第三站另须零失误拍中首领金格，辽宁还须在飞行时完成。地图旁的向导会指出首领品种。图鉴标明四档游戏稀有度 COMMON、UNCOMMON、RARE、EPIC。

按 Enter 从标题进入地图，方向键沿步道移动，按 Z 与向导对话，再按 Z 开始调查。地图按 X 选站，按 Enter 查看 16 枚成就（13 枚公开、3 枚隐藏）。右 Shift 打开图鉴，X 从图鉴返回地图。三天行程可以重开，累计收集和成就留在当前运行内。其余按键、区域效果与自由旅行秘籍见[玩家指南](../../docs/play-guide.md)。

`src/game/bird_art.h` 记录各物种的羽色、嘴形和特征斑纹。`src/game/overworld_art.h` 绘制省级场景、人物及图鉴。`src/game/campaign_rules_data.h` 的道路与角色位置同时供移动碰撞和地图渲染使用。`src/game/species_data.h` 保存全局物种索引和十二张当地名录。每次有效举机以 50% 概率遇到飞鸟。按方向键追踪并在入框后按 Z，然后操作对焦条。BASE 1 拍一段，BASE 2/3 需先锁定跟焦再按最终快门。

## 构建与检查

在项目根目录运行：

```sh
python3 scripts/build_game.py
gcc -std=c99 -O2 -Wall -Wextra -Werror tests/game_rules_test.c src/game/rules.c -o build/game_rules_test
build/game_rules_test
gcc -std=c99 -O2 -Ibuild/game_assets src/game/preview.c src/game/rules.c -o build/game_preview
build/game_preview build/game_assets
python3 src/game/check_mgba.py
```

构建生成 `build/feather.gba`、`build/game.elf`、`build/game.map` 和背景预览。ROM 至少填充至 512 KiB，用于 mGBA 卡带识别。G09 通过独立 mGBA 检查卡带启动地址、固定状态以及全部 38,400 个 Mode 3 标题像素。原生预览与 ROM 使用同一渲染器。项目同时提供 40 项 QEMU 统一用例，G10 单独验证上海九鸟、三枚印章与 76 分路线，G11 单独验证从上海到辽宁、四个首领及完整图鉴。[设备用例](../../docs/test-cases.md)

## 兼容范围与音乐

游戏使用 ARM7TDMI ARM 指令、GBA Mode 3、VRAM、KEYINPUT 与立即 DMA3，运行环境为自制解释器或可跳过 BIOS 的 mGBA。卡带头的 Nintendo logo 区域置零。当前实现省略 Thumb、GBA 音频、IRQ 与 BIOS 调用。独立内核负责播放四首区域音乐，首曲使用 MusicGen，后三首按原创程序乐谱合成。[音乐说明](../music/brief.md)

客体状态位于 `0x02000000`。字段顺序以 `src/game/rules.h` 的 `GameState` 为准，QEMU 工具按同一布局只读解码。游戏阶段 0 至 10 依次为标题、观察、结算、图鉴、对焦、成功动画、飞行取景、地图、NPC 对话、成就册、路线册。快照会连同地图、调查、朝向、图鉴、成就、对焦和飞行状态一起保存在 RAM，关闭模拟器后结束本次记录。
