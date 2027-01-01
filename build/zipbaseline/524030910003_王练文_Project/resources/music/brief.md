# 四区配乐

从长三角的晨间林地到东北雪地，每组三张地图共用一首循环配乐。构建直接读取随包的四个 WAV，按下表顺序拼接成 `build/music.pcm`。音轨统一使用 22,050 Hz、单声道、有符号 16 位 PCM。四个 WAV 可直接试听。

| 串口 track ID | 地图索引（从 0 起） | 曲名与文件 | 音色与乐句 | 循环时长 |
|---|---|---|---|---|
| 0 | 0–2 | 林间初晓 · `nature-loop.wav` | 原有本地 MusicGen 音轨，清晨林间的柔和器乐 | 22.94 秒 |
| 1 | 3–5 | 湖上苇笛 · `lake-reeds.wav` | 6/8 拍，竹笛式旋律由一组组三连脉冲般的水滴声托起，句尾穿插短促的鸟哨 | 17.28 秒 |
| 2 | 6–8 | 山径回声 · `mountain-echo.wav` | 5/4 拍，低音笛穿过拨弦乐句，较弱的第二次拨弦模仿山间回声 | 18.30 秒 |
| 3 | 9–11 | 雪林疏钟 · `snow-bells.wav` | 慢速 4/4 拍，泛音钟声与轻微失谐的持续和声交错，间有一对鸟哨 | 21.60 秒 |

## 新增的三首程序原创曲

`scripts/compose_region_music.py` 保存三份完整乐谱与合成算法。旋律、节奏、和声与鸟哨都在源码中定义，音色由正弦泛音、振幅包络与调频产生。跨越末小节的音符尾音混回开头，使首尾相接。生成过程只使用 Python 标准库，可离线重复执行。曲目没有使用外部采样、录音或 AI 模型。

```bash
python3 scripts/compose_region_music.py
python3 tests/regional_music_test.py
```

测试核对四份 WAV 与内核音轨库各段的字节、循环跳变、峰值，以及每个 200 毫秒检测窗的能量。另行在临时目录重新合成三首新曲，逐采样对比，容许不同数学库之间最多一个量化单位的差异。

## 内核中的播放

游戏在模拟 GBA 的外部工作内存中公开当前位置。FeatherOS 按地图索引除以三选择音轨，经 PL041 的左右声道播放双份单声道采样。组内换图继续当前乐句，跨组时从新曲开头播放，前 256 帧与旧曲交叉混合。P 暂停时保持静音并冻结读指针。F9 恢复到其他地区时会同步选曲，保留当前静音选择。串口 `STAT` 的 `track`、`trackpos` 和 `switches` 分别记录曲目编号、当前曲目采样帧位置与累计换曲次数。

## 林间初晓的实际生成记录

- 模型 revision：`4c8334b02c6ec4e8664a91979669a501ec497792`。
- 随机种子：`20261127`；生成长度参数 24 秒，实际输出 23.94 秒、32000 Hz、单声道。
- 本次环境：Windows、Python 3.13.5、PyTorch 2.12.0+cpu、Transformers 4.49.0；CPU 六线程推理约 130 秒，不含模型下载时间。
- `musicgen-original.wav`：模型输出；`generation.json`：版本、种子、完整提示词、环境和 SHA-256。
- `generation-prompt.txt`：实际英文提示词，描述清晨树林、鸟类呼应、风与树叶、轻柔长笛、木质敲击乐与竖琴，无歌词旁白。
- `nature-loop.wav`：FFmpeg 归一化至 -22 LUFS、转为 22050 Hz/S16 单声道，再做 1 秒首尾交叉淡化，结果 22.94 秒。
- `provenance.json` 记录第一首曲目的输入输出校验值和处理参数。

## 可选的林间初晓模型重生成

课程复现无需这一步。首次重新生成需要下载约 2.36 GB 模型文件；模型缓存和 Python 推理依赖不在提交包中。以下命令使用独立虚拟环境，不改变常规构建环境：

```bash
python3 -m venv .venv-music
source .venv-music/bin/activate
python -m pip install torch numpy soundfile 'transformers==4.49.0' sentencepiece safetensors
python scripts/generate_music_local.py --seconds 24 --seed 20261127 \
  --revision 4c8334b02c6ec4e8664a91979669a501ec497792
```

GPU 可用时脚本自动使用 CUDA，否则使用 CPU。不同硬件或库版本可能得到不同波形；随包原始 WAV 与记录确保项目构建可复现，无需承诺跨平台模型推理逐字节一致。

## 林间初晓的重新导入与验证（Linux）

```bash
python3 scripts/import_music.py resources/music/musicgen-original.wav \
  --provider 'Meta MusicGen local free' --model facebook/musicgen-small \
  --prompt-file resources/music/generation-prompt.txt \
  --source-url https://huggingface.co/facebook/musicgen-small
python3 tests/music_import_test.py
python3 scripts/build.py
python3 scripts/test.py
```

输入至少 9 秒，默认截取不超过 60 秒，最大 120 秒；1 秒交叉淡化后最短循环为 8 秒。导入脚本本身只处理音频，不负责 AI 推理。

## 来源和许可

[Meta MusicGen small 模型卡](https://huggingface.co/facebook/musicgen-small)注明代码使用 MIT、模型权重使用 CC-BY-NC-4.0。此项目将生成音频用于非商业课程展示并保留模型署名；没有将音频声称为手工谱曲或附带无限制商业授权。模型权重没有随包再分发。模型开发方为 Meta FAIR，论文为 [Simple and Controllable Music Generation](https://arxiv.org/abs/2306.05284)。

另外三首曲目的音符、合成器与成品音频均随项目提供，制作过程完全在本机完成。
