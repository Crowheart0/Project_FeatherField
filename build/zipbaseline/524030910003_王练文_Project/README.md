# 羽野手记 · FeatherOS

在**自行实现的 ARM 裸机内核**上运行原创 GBA 观鸟游戏，同时通过虚拟声卡播放独立音乐。游戏借鉴 Wingspan 的栖息地与鸟类收集主题，规则与美术为本项目原创。

十二站从上海出发，经过东南山湖、西南山地和东北雪林。每站都有自己的步道、向导和九个当地观测位置。四个区域各有一首配乐、一种野外优势和一场首领摄影任务。全程可收录 30 种鸟，争取 13 枚公开成就和 3 枚隐藏成就。每次有效举机有 50% 概率遇到飞鸟，需先追踪取景，再按下快门。

十二站的开放条件、区域优势、四只首领鸟和路线见[玩家指南](docs/play-guide.md)。

## 快速开始（Linux）

已实测：Ubuntu 26.04.1 LTS / WSL2，QEMU 10.2.1，arm-none-eabi-gcc 14.2.1，Python 3.14。要求 QEMU **8.2 及以上**，带图形和音频后端。构建不需要网络、商业 ROM、Nintendo BIOS 或 SDK。

```bash
sudo apt-get update
sudo apt-get install --no-install-recommends gcc-arm-none-eabi binutils-arm-none-eabi \
  qemu-system-arm qemu-system-gui build-essential python3 python3-pil ffmpeg fonts-dejavu-core
python3 scripts/build.py
python3 scripts/run.py
```

默认 GTK 窗口 + PulseAudio。点击 QEMU 画面后操作，关闭窗口退出。WSLg 中需要保持 `DISPLAY`、`WAYLAND_DISPLAY` 和 `PULSE_SERVER` 环境变量；直接在 Ubuntu 的用户终端运行，不要用 `sudo` 启动游戏。

其他后端可选：

```bash
python3 scripts/run.py --audio alsa      # Linux ALSA
python3 scripts/run.py --audio sdl       # SDL 音频
python3 scripts/run.py --wav /tmp/feather.wav  # 声卡输出到 WAV，退出后文件头完整
```

`--audio none` 仅用于静默调试，**不能作为声音验收**。测试的无窗口模式仍包含 PL110、键盘与 PL041 设备，只是由 QMP 获取画面、发送按键、记录实际声卡输出。

如果 GTK 报 `No space left on device`，可在项目目录运行 `mkdir -p build/gui-tmp`，再用 `TMPDIR="$PWD/build/gui-tmp" /usr/bin/python3 scripts/run.py` 启动。这只为游戏指定临时目录。自动测试需要支持 Unix socket 的 Linux 临时目录，例如 `mkdir -p /var/tmp/feather-feedback` 后使用 `TMPDIR=/var/tmp/feather-feedback python3 scripts/test.py`。

Windows 用户可在 WSL Ubuntu 进入本目录：`cd /mnt/d/files/OS/final/524030910003_王练文_Project/524030910003_王练文_Project`，执行上述 Linux 命令。不要使用 Windows MinGW 编译 ARM 内核。

## 玩法与按键

开局按 Enter 上地图，按 Z 与身边的观鸟人交谈，再按 Z 开始本站调查。观察页按 Z 或空格举起相机并松键。若显示 IN FLIGHT，用方向键框住鸟，框绿后按 Z 锁定，然后进入对焦条。看白色光标和下方目标带：**BASE 1** 的鸟只需在绿区按一次 Z。**BASE 2、3** 的鸟先在 `TRACK` 绿区按 Z，随后松键，追踪移到新位置的窄绿区，在 `SHUTTER` 的倒计时结束前再按 Z。第一次跟焦锁定免费，最终拍成扣除 `TOTAL`、记录鸟种。鸟随光标靠近绿区变清晰，拍成后眯眼轻跳。

每局三天，黎明、正午、黄昏各有九点体力。常规地区的 `TOTAL` 等于 `BASE`（1–3）加上换栖息地的 `TRAVEL`（1）或留在原地的 `ALERT`（连续观察第二只加 1、第三只加 2）。方向键浏览免费，换天恢复体力、清除警觉、保留地点。一次观察中失误三次、快门超时，或在失误或锁定跟焦后按 X 放弃，通常扣 1 点且没有新记录。东北的护盾可以抵消一次罚费。尚未失误也未锁定跟焦时取消免费。

BASE 3 的鸟只在最佳时段出现。第一次进入一个栖息地取得记录、收齐当地三种鸟或集齐九种都有奖励。三天结束或全收集进入结算。上海站的每日指定鸟依次为白鹭、斑嘴鸭、珠颈斑鸠。在指定日零失误，把最终快门按在目标中央两格金区，可得一枚印章。按在金区外的绿色部分仍能记录，但已记录的物种本局不能重拍。下列攻略可兼顾九鸟、76 分和三枚印章。[玩法与路线](docs/play-guide.md)

| 游戏栖息地 | 鸟种 |
|---|---|
| 林地 | 欧亚鸲（特别访客）、白头鹎、珠颈斑鸠 |
| 湿地 | 斑嘴鸭、白鹭、夜鹭 |
| 草甸 | 麻雀、乌鸫、白鹡鸰 |

欧亚鸲在上海观察页标记为 `GUEST`。中英文名、学名、像素特征与选种来源见[鸟类说明](resources/game/birds.md)。

| 键盘 | GBA / 系统动作 |
|---|---|
| Enter | 标题进入地图，地图打开成就册，在观察或结算页重玩本站 |
| 左右 | 地图行走、观察页切换栖息地、空中移动取景框、图鉴、路线册及成就册翻页 |
| 上下 | 地图行走、观察页选鸟、空中移动取景框、在各册选择条目或翻页 |
| Z 或空格 | A，与 NPC 交谈、框住飞鸟、进入对焦、锁定 TRACK、按下最终快门，每次需先松键 |
| X | B，在地图打开路线册，用方向键选站、Z 确认旅行，图鉴或结算页返回地图，观察页休息，拍摄时取消 |
| 右 Shift | Select，从地图或观察页打开图鉴，再按返回原界面 |
| P | 暂停 / 恢复独立音乐 |
| F5 | 保存完整 GBA 虚拟机 RAM 快照 |
| F9 | 恢复快照；空槽不改变游戏 |
| F10 | 开关内核运行计数显示 |

路线册可查看全部十二站；正常模式下需先完成前一站。图鉴共五页，每页六种。成就册共四页，左右翻页，按 X 或右 Shift 返回地图。标题或成就册逐键输入 `↑ ↑ ↓ ↓ ← → ← → Z Z X X`，可切换自由旅行与无限体力。该操作本身不计入通关或成就。

成功动画期间普通操作暂不生效，Enter 仍可重开；动画与模糊缓存也随 F5/F9 快照恢复。

快照是单槽内存快照，含对焦阶段、剩余快门步数、失误次数和已获印章。关闭 QEMU 后失效，F9 恢复游戏时，内核按恢复后的区域选曲并保留播放或静音状态。对焦时方向键和图鉴键不生效。P 只控制音乐，不能暂停倒计时。画面底部的 VM、PCM、TICKS 是内核实际计数。

## 构建与模块

`python3 scripts/build.py` 从源码生成 ROM、字体和 PCM，再构建内核：

- `build/feather.gba`：独立 ARM7TDMI GBA 游戏，512 KiB。
- `build/game.elf`：游戏调试符号，固定状态 ABI 位于 `0x02000000`。
- `build/kernel.elf` / `kernel.bin`：ARM926 自制内核。
- `build/music.pcm`：四首区域循环曲库，22050 Hz、S16LE 单声道。

```text
src/kernel/   裸机启动、驱动、调度循环、队列和快照
src/gba/      ARM 解释器、内存总线和 DMA
src/game/     GBA 启动、游戏逻辑、美术与交叉验证
resources/    原创游戏素材、已生成的 AI 音乐及来源说明
scripts/      构建、运行、测试、录制、打包
tests/        内核自测、游戏规则测试、实测记录
docs/         玩法指南、实施清单、编号测试及历次设计笔记
report.md     中文项目报告
```

`docs/design.md`、`docs/difficulty-design.md`、`docs/focus-feedback-design.md` 和 `docs/bird-dumpling-design.md` 保存早期设计与当时实测记录。现行操作以玩家指南为准，本版设备验收项目见编号测试表。

## 自动测试

```bash
python3 scripts/build.py
python3 scripts/test.py                  # 统一入口，40 项，失败返回非零
python3 scripts/test.py --list
python3 scripts/test.py --case DMA-03     # 单独运行一个编号
python3 scripts/test.py --case AUDIO-02
```

完整结果在 `tests/results/results.md` / `results.json`，原始串口、按键事件、截图和音轨在同目录。单项测试输出到 `tests/single/<编号>/`，不覆盖完整结果。核心单项只启动内核自测；设备单项运行所需集成场景，只汇总选定编号。

测试细节见 [测试用例](docs/test-cases.md)，实际结果见 [结果记录](tests/results/results.md)。算法可另在宿主验证，但不会代替 QEMU 验证：

```bash
gcc -std=c99 -O2 -Wall -Wextra -Werror -DHOST_TEST -Isrc/gba -Isrc/kernel \
  tests/core_test.c src/gba/cpu.c src/gba/bus.c src/kernel/services.c -o build/core-test
build/core-test
gcc -std=c99 -O2 tests/game_rules_test.c src/game/rules.c -o build/game-test
build/game-test
```

可选独立 mGBA 交叉验证（已实测 mGBA 0.10.5）：

```bash
sudo apt-get install --no-install-recommends mgba-sdl
python3 src/game/check_mgba.py
python3 scripts/check_collection.py    # G10 上海站九鸟、76 分、三枚印章
python3 scripts/check_journey.py       # G11 十二站、四场首领摄影任务与 30 鸟全图鉴
```

## 四区配乐

四区依次播放《林间初晓》《湖上苇笛》《山径回声》《雪林疏钟》。后三首由项目乐谱和程序合成器离线生成，同一区域内旅行时曲子继续播放。第一首《林间初晓 / Dawn in the Canopy》由 `facebook/musicgen-small` 在本机 CPU 上生成，没有付费服务调用。原始音轨、提示词、模型版本、随机种子和校验值位于 `resources/music/`；生成与导入说明见 [音乐说明](resources/music/brief.md)。普通构建直接使用随包 WAV，无需下载模型、联网或安装 PyTorch。模型权重标注为 CC-BY-NC-4.0，来源与非商业使用范围已记录。

## 打包与后续视频

```bash
python3 scripts/package.py --student-id 524030910003 --name 王练文
```

按用户要求，当前不录制或重录视频；默认打包同时排除 `demo.mp4` 与 `tests/demo/`。后续用户自行录制或重新授权后，可使用保留的 `scripts/record_demo.py`，并明确指定 `package.py --include-video` 才纳入视频。

本目录的输出为 `dist/524030910003_王练文_Project.zip`。课程正式提交前还需要补充演示视频。

可用 `python3 scripts/check_reproduction.py dist/524030910003_王练文_Project.zip` 检查交付包。脚本在 Linux 临时目录移除预编译产物，从源码重建，运行统一 QEMU 用例和 mGBA 校验，并逐字节校验内核、ROM 与 PCM 的 SHA-256。记录位于 `tests/reproduction/`。

## 兼容范围与限制

- 这是为本项目 ROM 实现的 ARM-only GBA 子集：Mode 3、KEYINPUT、近似 VCOUNT、立即 DMA3、有限内存区。不是通用商业游戏模拟器，不支持 Thumb、BIOS、GBA 音频、图块/精灵硬件或精确时序。
- ROM 不含 Nintendo logo，已验证 mGBA 的 BIOS-free 卡带启动，不保证原装 GBA 的 BIOS 校验。
- 内核采用单核有界协作调度，没有抢占、MMU、用户态隔离、文件系统或永久存档。内核镜像内嵌资源并不等于文件系统。
- 正常运行音乐由内核提交到 PL041；游戏 ROM 本身没有音频功能。
- WSL 共享盘上的逐字节串口写入会拖慢 QEMU。测试和录制已在 Linux `/tmp` 运行 I/O，结束后复制证据；交互启动则直接输出终端。

来源、Agent 参与范围、实现取舍与实测解释见 [项目报告](report.md)。
