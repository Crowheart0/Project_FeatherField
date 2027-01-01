# FeatherOS 实施与验收清单

目标是让自制 ARM 内核在 QEMU VersatilePB 上执行独立 GBA 游戏，同时驱动 PL041 声卡。实现使用 C99、ARM 汇编和 Python，构建使用 arm-none-eabi 工具链。

| 模块 | 实现内容 | 验证入口 |
|---|---|---|
| 客体执行 | ARM7TDMI 指令、地址总线、立即 DMA、非法访问与工作预算 | 内核自测 CPU、BUS、DMA、SCHED |
| 内核与设备 | 裸机启动、分片显示、PS/2 队列、单槽 RAM 快照、PL011 运行计数 | QUEUE、SNAP、BOOT、DISPLAY、INPUT |
| 独立游戏 | 独立卡带头、ARM 入口、Mode 3、输入与规则 | GBA-01/02、独立 mGBA 专项 G09 |
| 十二省旅程 | 四区各三站，每站一张可步行地图和一位向导。四区分别为沪浙苏、闽赣湘、川滇黔、黑吉辽 | MAP-01、GAME-01、十二站旅程 G11 |
| 四区玩法 | 潮汐通行证、山湖免移动费与金格恢复、山地降警觉与最佳时段连拍、东北长跟焦与飞鸟护盾 | GAME-01 |
| 观察与收藏 | 飞行取景、两段跟焦、每日委托、四档稀有度、四场首领、五页共 30 种图鉴和 16 枚成就 | FOCUS、FLIGHT、TRACK、ASSIGN、上海九鸟 G10、G11 |
| 自由旅行 | 标题或成就册接收十二键秘籍，开启全图通行及无限体力；已获图鉴、通关位和成就单独维护 | ASSIST-01、GAME-01 |
| 音乐 | 首区为本地 MusicGen 原曲，另外三区各有程序原创乐谱和音色。内核按区选曲，经 PL041 输出 | AUDIO-01/02、REGION-AUDIO-01 |
| 交付 | 中文报告、按键指南、资源来源、构建与打包脚本。开发包排除试录文件 | `scripts/package.py`、`scripts/check_reproduction.py` |

统一入口 `python3 scripts/test.py` 登记 40 项 QEMU 用例，支持 `--case 编号`。G09、G10 与 G11 独立运行。实际执行结果、版本和哈希分别保存在 `tests/results/`、`tests/mgba/`、`tests/collection/`、`tests/journey/` 和 `tests/reproduction/`。

本次暂缓视频录制。交付身份与正式演示按提交要求另行核对。
