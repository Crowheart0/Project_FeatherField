# 标题、四区与甲板配乐

七份 22050 Hz 单声道 WAV 随项目分发，构建时量化为有符号 8 位 PCM。偏移表用八个边界标记七段音轨。声卡最终接收混入音效的 16 位采样。

| 串口 track ID | 地图索引（从 0 起） | 曲名与文件 | 音色与乐句 | 循环时长 |
|---|---|---|---|---|
| 0 | 标题、ABOUT | 林间初晓 · `nature-loop.wav` | 本地 MusicGen 生成的清晨树林主题 | 22.94 秒 |
| 1 | 0–2 | 湖上苇笛 · `lake-reeds.wav` | 竹笛与水滴 | 17.28 秒 |
| 2 | 3–5 | 山径回声 · `mountain-echo.wav` | 慢速四拍、拨弦与长笛，尾音衔接下一轮 | 29.92 秒 |
| 3 | 6–8 | 雪林疏钟 · `snow-bells.wav` | 钟声与持续和声 | 21.60 秒 |
| 4 | 9–11、收礼后四川 | 归羽 · `homeward.wav` | 笛声、和弦与海浪 | 33.12 秒 |
| 5 | 码头、甲板及海面计数 | `seawatch.wav` | 海浪与鸟哨 | 27.52 秒 |
| 6 | 辽宁收礼后 | 红滩潮声 · `red-tide.wav` | 6/8 拍海岸主题 | 17.76 秒 |

在辽宁领到收音机并关闭礼物卡后，曲号由 4 切换至 6。回到吉林恢复《归羽》，再返辽宁重新播放《红滩潮声》。

## 六首程序原创曲

`scripts/compose_region_music.py` 保存六份乐谱与离线合成算法，使用 Python 标准库生成。跨越末小节的尾音混回开头。

```bash
python3 scripts/compose_region_music.py
python3 tests/regional_music_test.py
```

测试逐段比较七份 WAV 量化后的字节、循环接缝、峰值和每个完整的 200 毫秒窗口。临时目录重新生成六首程序曲，逐采样对比，容许一个量化单位的差异。

## 内核中的播放

FeatherOS 按地图选择音轨。同区旅行保留乐句，跨区切换时混合前 256 帧与旧曲。P 冻结音乐读指针，M 单独开关音效。F9 按恢复地点选曲，开关保持当前设置。`STAT` 中的 `track`、`trackpos`、`switches` 分别表示曲号、采样位置和换曲次数。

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

另外六首曲目的音符、合成器与成品音频均随项目提供，制作过程完全在本机完成。
