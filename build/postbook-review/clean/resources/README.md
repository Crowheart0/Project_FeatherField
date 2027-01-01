# 资源和来源

| 资源 | 来源 / 生成方式 | 使用范围 |
|---|---|---|
| GBA 游戏 | `src/game/` 原创 C 与 ARM 汇编 | 内核解释执行；同一 ROM 可独立在 mGBA 运行 |
| 三栖息地像素背景 | `resources/game/make_backgrounds.py` 原创程序绘制 | ROM 内静态位图 |
| 九种团子鸟形、图鉴和游戏字体 | `src/game/bird_art.h`、`game.c`、`font.h` 原创像素绘制 | 标题、游玩、图鉴与结算画面 |
| 内核字体 | `scripts/generate_resources.py` 中手工 5×7 字模 | 内核边框与状态栏 |
| 《林间初晓》音乐 | 免费本地 Meta MusicGen small，提示词/模型版本/种子/校验值见 `music/generation.json` | 原始 23.94 秒，经 `scripts/import_music.py` 处理为 22.94 秒循环 |
| 视频字幕字体 | 系统 DejaVu Sans（`fonts-dejavu-core`） | 仅宿主录制字幕，不进入内核/ROM |

构建输出 `build/music.pcm` 来自 `music/nature-loop.wav`，是 22050 Hz、16-bit little-endian、有符号、单声道裸 PCM。PL041 驱动复制为左右两声道。音乐的生成、许可证和重新导入方法见 [音乐说明](music/brief.md)。MusicGen 权重与本机推理缓存不随包提供，也不是常规构建依赖。原有数学合成《Quiet Canopy》只作开发回退。

`tests/results/audio.wav` 是 QEMU 声卡输出的重新采集结果，不是生成器输出的 PCM 换封装。按用户要求不继续录制演示视频，早期试录文件不进入 ZIP。

本项目未下载或包含商业 ROM、游戏截图、Nintendo BIOS 或 Nintendo logo。Wingspan 只作为生态收集主题参考，没有复用其规则文本、卡牌、美术或音乐。鸟类栖息地和时段是简化的游戏设定，不是野外观鸟的精确生态模型。

鸟种为八种上海常见鸟与特别保留的欧亚鸲，名称、像素特征和地方资料见 [鸟类说明](game/birds.md)。

硬件接口参考 QEMU 源码及 ARM/GBA 文档，完整链接见 `report.md`。未将 QEMU、mGBA 或其他开源内核/模拟器代码移植为主体。工具链的 libgcc 提供裸机所需整数运算辅助例程，遵循 GCC Runtime Library Exception。
