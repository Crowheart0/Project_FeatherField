# FeatherOS 实施与验收清单

目标是让自制 ARM 内核在 QEMU VersatilePB 上执行独立 GBA 游戏，同时驱动 PL041 声卡。实现使用 C99、ARM 汇编和 Python，构建使用 arm-none-eabi 工具链。

| 模块 | 实现内容 | 验证入口 |
|---|---|---|
| 客体执行 | ARM7TDMI 指令、地址总线、立即 DMA、非法访问与工作预算 | 内核自测 CPU、BUS、DMA、SCHED |
| 内核与设备 | 裸机启动、分片显示、PS/2 队列、单槽 RAM 快照、PL011 运行计数 | QUEUE、SNAP、BOOT、DISPLAY、INPUT |
| 独立游戏 | 独立卡带头、ARM 入口、Mode 3、输入与规则 | GBA-01/02、独立 mGBA 专项 G09 |
| 十二省旅程 | 四区各三站，每站一张可步行地图和一位向导。四区分别为沪浙苏、闽赣湘、川滇黔、黑吉辽 | MAP-01、GAME-01、十二站旅程 G11 |
| 四区玩法 | 潮汐通行证、山湖免移动费与金格恢复、山地降警觉与最佳时段连拍、东北长跟焦与飞鸟护盾 | GAME-01 |
| 观察与收藏 | 飞行取景、两段跟焦、每日委托、四档稀有度、四场首领、五页共 30 种图鉴和 16 枚成就 | FOCUS、FLIGHT、TRACK、ASSIGN、南汇九鸟 G10、G11 |
| 自由旅行 | 标题或成就册接收十二键秘籍，开启全图通行及无限体力；已获图鉴、通关位和成就单独维护 | ASSIST-01、GAME-01 |
| 开场与向导 | 换装（性别、发型、遮阳帽、衣裤）、六页新手手册、十二位向导的六回合双选项对话与表情 | GUIDE-01、GAME-01 |
| 地图生态与音效 | 水波、远鸟、惊飞与感叹号、生境栖息点、望远镜圆形视窗、待机动画、16 种现场音效 | GUIDE-01、GAME-01 |
| 礼物收藏与赠礼 | 暂停菜单、图鉴与路线册均可打开已收礼物；短领奖动画自动恢复地图。清站后八回合道别长谈，十二件纪念品（胸针、滤镜、衣料、秘籍、赠礼曲《归羽》）与第四面墙自省 | GAME-01、G12 |
| 找鸟与快速拍摄 | 鸟的活动/方向线索、本地熟悉栖息点、BURST 耗体力换单段快门、原位拍摄、圆形遮罩合成 | G15、field-flow、watch-compositor |
| 出海远航 | 四人船员签名、南汇码头起航、第十三张甲板地图、九种远洋海鸟（三鲣鸟三鹲白额圆尾鹱等）与两枚海上成就 | GAME-01、G13 |
| 开始界面与多存档 | 标题开始菜单、Esc 暂停菜单、四槽持久存档（QEMU 内存文件后端）、回到标题 | SAVE-01/02、GAME-01、G14 |
| 音乐 | 首区为本地 MusicGen 原曲，另外三区各有程序原创乐谱和音色。内核按区选曲，经 PL041 输出 | AUDIO-01/02、REGION-AUDIO-01 |
| 交付 | 中文报告、按键指南、资源来源、构建与打包脚本。开发包排除试录文件 | `scripts/package.py`、`scripts/check_reproduction.py` |

统一入口 `python3 scripts/test.py` 登记 43 项 QEMU 用例，支持 `--case 编号`。G09–G15 独立运行；本轮礼物入口验收为 `python3 scripts/check_rewards.py`，快速拍摄为 `python3 scripts/check_field_update.py`，原生规则与渲染回归为 `python3 scripts/check_field_native.py`。实际执行结果、版本和哈希分别保存在 `tests/results/`、`tests/mgba/`、`tests/collection/`、`tests/journey/` 和 `tests/reproduction/`。

视频录制已于轮次 AD 完成（`demo.mp4`，181.9 s）。交付身份与正式演示按提交要求另行核对。
