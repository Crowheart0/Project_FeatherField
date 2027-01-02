# 资源和来源

| 资源 | 来源 / 生成方式 | 使用范围 |
|---|---|---|
| GBA 游戏 | `src/game/` 原创 C 与 ARM 汇编 | 内核解释执行；同一 ROM 可独立在 mGBA 运行 |
| 三栖息地像素背景 | `resources/game/make_backgrounds.py` 原创程序绘制 | ROM 内静态位图 |
| 39 种团子鸟形、图鉴和游戏字体 | `src/game/bird_art.h`、`game.c`、`font.h` 原创像素绘制 | 标题、游玩、图鉴与结算画面 |
| 内核字体 | `scripts/generate_resources.py` 中手工 5×7 字模 | 内核边框与状态栏 |
| 《林间初晓》音乐 | 免费本地 Meta MusicGen small，提示词/模型版本/种子/校验值见 `music/generation.json` | 原始 23.94 秒，经 `scripts/import_music.py` 处理为 22.94 秒循环 |
| 视频与配音稿字体 | 微软雅黑、等线与 Consolas | 用于现有 MP4 与 PDF 的排版，游戏构建无需安装 |

音乐资源与生成脚本见 [音乐说明](music/brief.md) 和 [项目报告](../report.md)。build/music.pcm 为七曲 8 位单声道曲库。内核对音乐和效果音进行混合，通过 PL041 输出。本片采集到的 WAV 为 16 位双声道、44100 Hz。构建不需要下载模型权重。

前版演示的声音直接采自 QEMU 虚拟声卡。本开发包没有新版视频。音乐与音效仍由内核混合并送入 PL041，构建与播放都不需要联网。

本项目未下载或包含商业 ROM、游戏截图、Nintendo BIOS 或 Nintendo logo。Wingspan 只作为生态收集主题参考，没有复用其规则文本、卡牌、美术或音乐。鸟类栖息地和时段是简化的游戏设定，不是野外观鸟的精确生态模型。

南汇有八种当地鸟与特别来客欧亚鸲。十二站共有 30 种陆鸟，另有 9 种海鸟。详见[玩家指南](../docs/play-guide.md)。

硬件接口参考 QEMU 源码及 ARM/GBA 文档，完整链接见 `report.md`。未将 QEMU、mGBA 或其他开源内核/模拟器代码移植为主体。工具链的 libgcc 提供裸机所需整数运算辅助例程，遵循 GCC Runtime Library Exception。
