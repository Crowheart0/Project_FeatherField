# 羽野手记 · FeatherOS

**同行与秘境 · 配色与调试修复版**　卡带 `c2296100`，内核 `aa81c412`。请先阅读[存档和版本说明](docs/release-status.md)。[查看本版核验范围与截图](tests/stability/index.md)。演示与[配音稿](docs/course-evidence/羽野手记-完整配音台词.pdf)对应旧卡带 db4570b8。

**同行与秘境**　十二位陆地向导各有一段故事和一件二选一的摄影委托。获得一颗心后，在对话第一句按 Tab 进入。沿脚印寻找每站的一处隐蔽观察点。详见[操作与奖励规则](docs/field-stories.md)和[剧情版历史实测](docs/field-stories-checks.md)。

在**自行实现的 ARM 裸机内核**上运行原创 GBA 观鸟游戏，同时通过虚拟声卡播放独立音乐。游戏借鉴 Wingspan 的栖息地与鸟类收集主题，规则与美术为本项目原创。

从上海南汇出发，走过十二个陆地站点，再到甲板上数海鸟。全程有 39 种鸟、18 枚成就和 14 件纪念品。每组三站共享地区配乐和一项野外优势，第三站需要完成首领摄影。首先找到鸟，如果它起飞就移动取景框锁定，最后等指针进入绿区再按快门。

十二站的开放条件、区域优势、四只首领鸟和路线见[玩家指南](docs/play-guide.md)。新机复验另见[接管记录](docs/continuation-review.md)、[摄影档迁移](docs/photo-migration.md)和[系统边界检查](docs/system-edges.md)。

## 快速开始（Linux）

本次的[文字与写盘断点记录](tests/stability/index.md)单列。内存余量、设备边界和长测等专项可另行执行。用 `python3 scripts/verify_all.py --extra-list` 查看 60 个入口，按 `--extra 编号 --out 工程外的新目录` 单跑，不改变常规清单。

本次开发环境为 Ubuntu 24.04.5 LTS / WSL2、QEMU 10.2.1 和 8.2.2、arm-none-eabi-gcc 14.2.1、系统 Python 3.12.3。要求 QEMU **8.2 及以上**，带图形和音频后端。构建不需要网络、商业 ROM、Nintendo BIOS 或 SDK。

```bash
sudo apt-get update
sudo apt-get install --no-install-recommends gcc-arm-none-eabi binutils-arm-none-eabi \
  qemu-system-arm qemu-system-gui build-essential python3 python3-pil ffmpeg fonts-dejavu-core xvfb xauth x11-utils libxtst6 mgba-sdl
/usr/bin/python3 scripts/build.py
mkdir -p "$HOME/FeatherField-saves" build/gui-tmp
hash=$(sha256sum build/feather.gba)
disk="$HOME/FeatherField-saves/play-${hash%% *}.ram"
TMPDIR="$PWD/build/gui-tmp" /usr/bin/python3 scripts/run.py --ram "$disk"
```

开新盘时上面的命令创建空白存档，下次同一卡带复用。若要继承旧档，请先退出旧窗口，按[玩家指南](docs/play-guide.md)用旧盘副本启动，另存到空槽。后面的音频示例沿用同一终端里的 `disk`。

默认 GTK 窗口 + PulseAudio。点击 QEMU 画面后操作，关闭窗口退出。WSLg 中需要保持 `DISPLAY`、`WAYLAND_DISPLAY` 和 `PULSE_SERVER` 环境变量；直接在 Ubuntu 的用户终端运行，不要用 `sudo` 启动游戏。

其他后端可选：

```bash
python3 scripts/run.py --ram "$disk" --audio alsa      # Linux ALSA
python3 scripts/run.py --ram "$disk" --audio sdl       # SDL 音频
python3 scripts/run.py --ram "$disk" --wav /tmp/feather.wav  # 声卡输出到 WAV，退出后文件头完整
```

`--audio none` 仅用于静默调试，**不能作为声音验收**。测试的无窗口模式仍包含 PL110、键盘与 PL041 设备，只是由 QMP 获取画面、发送按键、记录实际声卡输出。

如果 GTK 报 `No space left on device`，可在项目目录运行 `mkdir -p build/gui-tmp`，再用 `TMPDIR="$PWD/build/gui-tmp" /usr/bin/python3 scripts/run.py --ram "$disk"` 启动。这只为游戏指定临时目录。自动测试需要支持 Unix socket 的 Linux 临时目录，例如 `mkdir -p /var/tmp/feather-feedback` 后使用 `TMPDIR=/var/tmp/feather-feedback python3 scripts/test.py`。

Windows 可从 WSL2 Ubuntu 进入解压目录。推荐把工程放在 Linux 文件系统中，从包含 Makefile 的目录执行上述命令。

## 玩法与按键

**下一站拍什么**　点开[离线随行手记](docs/station-notes.html)即可查看十二站地方章线索。退出游戏后，可在页面里选择 128 MiB 试玩盘副本，再选一个槽。它只在本地读取进度，按当前缺少的行为、个人委托和四季飞行记录推荐路线。页面不会写存档或上传数据。

**看照片和分数**　在地图或选鸟页按 **Tab → ↑ → Enter**，再按 Tab 查看最近一张。左右键查看不同姿态和补拍提示，A 固定当前照片，B 退回列表。相册列表中用 Tab 切换全部物种。39 种鸟共 74 个可收集行为，对焦、构图、时机、行为、追踪各 20 分。详见[实拍示例与计分规则](docs/photography.md)。

**新手记**　在地图或选鸟页按 Tab 再按 ↑，可看个人照片，开启循声寻鸟，检查向导预约，接当天计划，追踪四季与十二站地方章。满四人后在码头按 Tab 组队。外海平移跟住同一只鸟，提示 A TRACK SHOT 时按 A。详见[玩法指南](docs/play-guide.md)。

**存档与快照**　写入中断且有备份时，进入 LOAD GAME，选中提示对应的 DAMAGED 槽，按 F8 恢复上次完整记录。F9 返回存读档菜单时，内核重新读取实际磁盘，作废之前的覆盖确认。旧确认页返回槽位列表，必须重新选中，再按 Enter 确认覆盖。先在独立试玩盘操作并保留完整备份。切勿让不同进程写入同一存档。

在 NEW WALK 按 Enter 换装，首次开始可阅读六页手册。进入南汇后按 A 与 JIU 交谈。第三页用方向键选回复，谈完进入观察页。左右选生境，上下选鸟。按 A 进入 FIND THE BIRD，按方向提示移动镜筒。鸟的中心进镜后按 A，遇到 IN FLIGHT 先追到框变绿再按 A 锁定。BASE 1 的鸟在绿区按一次 A 即可。BASE 2、3 的鸟先在 TRACK 绿区按 A，松键后在 SHUTTER 倒计时结束前再次按中移动后的绿区。

**更快的拍摄选择：**在 FIND THE BIRD 中找到基础费用 2/3 的鸟后，按 Enter 选择 BURST：成功多耗 1 点体力，跳过第一段跟焦，最终绿区再缩窄两格（最低三格）。按 A/Z 则保持普通流程；飞鸟仍需先框住。找鸟会提示觅食、鸣唱、小憩或扇翼及方向，第一段光标更快接近绿区。调查开始时偶尔有经过的鸟群，看到 PASSING FLOCK 后及时按 A 可获 3 分额外奖励。

停栖的鸟在等待时自己活动：觅食、鸣唱、小憩和短飞循环，直到开始判定。地图是活的：湿地有水波，天空有远鸟飞过，走近栖息点会把小鸟惊飞、主角头顶冒出感叹号，小鸟过一会儿才飞回。观察画面是**双筒望远镜圆形视窗**；行走、翻页、对话、锁定、快门、失误、奖章与鸟鸣都有对应音效。

通关后找向导完成八轮告别，按 A 收礼，再按 A 或 B 关卡片。**查看已收礼物**可以从 Esc → KEEPSAKES、图鉴 → Enter 或路线册 → KEEPSAKES 进入。十二件地方赠礼之外还有 ABOUT 首次赠送的火尾绿鹛，以及同一航程两段各有记录时获得的船铃。收礼后再与四位不同向导签约，返回南汇登船。甲板上和船长选航线，每段约 15 秒，左右平移，A 计数，B 提前结束该段。选线页显示内航 5 种、外航 9 种和各自还缺的种数。三段各记到至少一只才算海上通关并获得 SEA LEGS。

地图或观察选鸟页按 **Esc** 可暂停、存读档、换装、查看礼物、控制音乐与音效。标题选择 **LOAD GAME** 读档。当前 `--ram` 指定的磁盘保存四个持久槽，省略该参数会打开项目根目录的 `saves.bin`。同一 ROM 的有效 v3 存档可直接恢复。遇到 `IMPORT V2 JOURNAL` 或 `IMPORT OLD JOURNAL` 时，按 A 查看说明，再按 A 确认导入。回到地图后另存到空槽即可保留新进度。旧版仅恢复可确认的长期进度，无法原地续拍。建议保留旧文件与配套程序。详见[存档说明](docs/play-guide.md)。F5/F9 快照关机即失效。

结算时 **TRIP** 显示本程记录的不同鸟种，**SITE** 显示本站跨程累计。陆地缺种时会提示下一种鸟和推荐时段。观察页金色鸟名代表全国图鉴还缺，右侧小金点代表本站已有记录。

每局三天，黎明、正午、黄昏各有九点体力。常规地区的 `TOTAL` 等于 `BASE`（1–3）加上换栖息地的 `TRAVEL`（1）或留在原地的 `ALERT`（连续观察第二只加 1、第三只加 2）。方向键浏览免费，换天恢复体力、清除警觉、保留地点。一次观察中失误三次、快门超时，或在失误或锁定跟焦后按 X 放弃，通常扣 1 点且没有新记录。东北的护盾可以抵消一次罚费。黑龙江完成每日委托可得一层护盾，吉林完成委托加 4 分，辽宁领到收音机后播放《红滩潮声》。普通观察尚未失误也未锁定跟焦时取消免费。选定 BURST 后即使还在移动飞行取景框，取消也通常扣 1 点，辅助或东北护盾可免罚。

BASE 3 的鸟只在最佳时段出现。第一次进入一个栖息地取得记录、收齐当地三种鸟或集齐九种都有奖励。三天结束或全收集进入结算。南汇站的每日指定鸟依次为白鹭、斑嘴鸭、珠颈斑鸠。在指定日零失误，把最终快门按在目标中央两格金区，可得一枚印章。按在金区外的绿色部分仍能记录，但已记录的物种本局不能重拍。下列攻略可兼顾九鸟、76 分和三枚印章。[玩法与路线](docs/play-guide.md)

| 游戏栖息地 | 鸟种 |
|---|---|
| 林地 | 欧亚鸲（特别访客）、白头鹎、珠颈斑鸠 |
| 湿地 | 斑嘴鸭、白鹭、夜鹭 |
| 开阔地 | 黑鸢、乌鸫、游隼 |

欧亚鸲在南汇观察页标为特别来客，随机惊飞不选它。中英文名、学名、站点与时段见[鸟类说明](resources/game/birds.md)。

| 键盘 | GBA / 系统动作 |
|---|---|
| Enter | 标题进入换装，地图打开成就册，图鉴打开礼物；找鸟时可选 BURST，在观察、拍照成功和海上打开重开确认，A 重开、B 或 Esc 取消，结算页直接重玩，对话中直接开始调查 |
| 左右 | 地图行走、观察页切换栖息地、空中移动取景框、图鉴、路线册及成就册翻页，换装与对话中选择 |
| 上下 | 地图行走、观察页选鸟、空中移动取景框、在各册选择条目或翻页，换装中切换行 |
| Z、空格或键盘 A | A，与 NPC 交谈、框住飞鸟、进入对焦、锁定 TRACK、按下最终快门，每次需先松键 |
| X 或键盘 B | B，在地图打开路线册，用方向键选站、Z 确认旅行，图鉴或结算页返回地图，观察页休息，拍摄时取消 |
| Tab 或右 Shift | Select，从地图或观察页打开图鉴，再按返回原界面，路线册中重开换装 |
| Esc | GBA R，打开暂停与存档菜单，再按返回 |
| P / M | 分别暂停或恢复音乐、开关音效 |
| F5 | 保存完整 GBA 虚拟机 RAM 快照 |
| F8 / F9 | F8 在读档列表恢复提示中的中断槽。F9 恢复本次开机的快照，空快照不改变游戏 |
| F10 | 显示或关闭内核监视栏。开启后约每 200 毫秒刷新，串口有更详细的音效和队列统计 |

路线册显示十二站和礼物入口。南汇旁的船表示可以出海。图鉴共七页，成就共五页。建议在成就页逐键输入 `↑ ↑ ↓ ↓ ← ← → → A A B B` 切换自由旅行与无限体力，相邻键间隔最多 30 个游戏计时步。切换本身不授予成就。

标题选 **TEST MODE** 可自由选站，码头免船员要求。拍照和领奖都会写入当前进度，建议另选存档槽。

拍成后有短暂的开心反馈，第一拍后可按 A/Z 或 B/X 提前继续；动画与模糊缓存也随 F5/F9 快照恢复。

快照是单槽内存快照，含对焦阶段、剩余快门步数、失误次数和已获印章。关闭 QEMU 后失效，F9 恢复游戏时，内核按恢复后的区域选曲并保留播放或静音状态。对焦时方向键和图鉴键不生效。P 只控制音乐，不能暂停倒计时。画面底部的 VM、PCM、TICKS 是内核实际计数。

## 构建与模块

`python3 scripts/build.py` 从源码生成 ROM、字体和 PCM，再构建内核：

- `build/feather.gba`：独立 ARM7TDMI GBA 游戏，512 KiB。
- `build/game.elf`：游戏调试符号，固定状态 ABI 位于 `0x02000000`。
- `build/kernel.elf` / `kernel.bin`：ARM926 自制内核。
- `build/music.pcm` 内含七首 22050 Hz 有符号 8 位单声道音乐。`build/effects.pcm` 内含 18 种 16 位音效，混合后送至 PL041。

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

统一入口登记 299 项。本次为针对性回归，详见[实际运行范围](tests/stability/index.md)。Q40 分开核对实际视频、重新构建和作者人工复核。常规 245 项，摄影 10 项，剧情与探索 4 项，补充 40 项。`python3 scripts/verify_all.py --jobs 2` 依次运行四组，`--list` 列出编号，`--summary` 重核已有报告。未运行、失败、部分验证或受阻均不会返回全绿。新增的[修复专项与证据](tests/stability/index.md)单列，重复试验不重复计数。

请先在原始解压目录查看随包结果。重跑整组时复制到新目录，并确认有足够的 Linux 临时空间。单项结果写到 `tests/single/`，与整组分开。`make clean` 遇到已有构建时会先改名留存。

```bash
python3 scripts/verify_all.py --summary  # 有 PARTIAL 时按设计返回非零
python3 scripts/build.py
python3 scripts/test.py --jobs 3         # 常规入口，245 项，失败返回非零
python3 scripts/verify_results.py         # 复核证据与构建一致性
python3 scripts/verify_all.py --list
python3 scripts/test.py --photos         # 摄影专项 CAM-01 至 CAM-10
python3 scripts/test.py --case CAM-06    # 实拍、置顶、写盘及重启
python3 scripts/test.py --stories        # STORY-01 至 STORY-04
python3 scripts/verify_all.py --case STORY-02
python3 scripts/qa/stability.py --list   # 另列的修复专项
python3 scripts/test.py --candidates --jobs 2   # 40 项补测，包括跨版本、长时、重建
python3 scripts/test.py --case Q13       # 单测 39 种鸟的可达行为
python3 scripts/test.py --candidates --summary  # 核对版本后汇总，部分验证也返回非零
python3 scripts/test.py --case DMA-03     # 单独运行一个编号
python3 scripts/test.py --case AUDIO-08   # 用声卡输出核对七首原曲
python3 scripts/verify_results.py --case AUDIO-08
python3 scripts/verify_results.py --challenge   # 只在副本上验证损坏证据会被拒绝
```

相机专项和扩展补测也使用同一入口。可查看[摄影专项表](tests/photography/results.md)及[本版补测记录](tests/stability/index.md)。运行补测前先跑常规全套。窗口测试需 Xvfb、xauth、xwininfo、libXtst 和 QEMU GTK。跨版本测试需设置 `FEATHER_QEMU82` 指向独立的 8.2 版 qemu-system-arm，或把该版本及依赖的 Ubuntu deb 文件放在 `build/qa/apt82/pkgs/`。Q40 检查开发包复建与缺片拒绝。有演示片时，还要核对编码、音轨、构建及人工确认记录。未附新版视频时保留 PARTIAL。请勿同时启动两套完整回归。

统一入口会检查源码和构建摘要，版本不一致时自动重建。完整结果见 [逐项报告](tests/results/results.md)、[JSON](tests/results/results.json) 和 [JUnit](tests/results/junit.xml)。每轮的串口、按键事件、截图和音轨放在单独的证据目录中。单项 CAM、Q、STORY 在各自编号下新建一轮目录，保存各自的日志与摘要。内核单项随整批开机断言执行，设备单项运行所需操作路径，均只汇总指定编号。

测试细节见 [测试用例](docs/test-cases.md)，实际结果见 [结果记录](tests/results/results.md)。算法可另在宿主验证，但不会代替 QEMU 验证：

```bash
gcc -std=c99 -O2 -Wall -Wextra -Werror -DHOST_TEST -Isrc/gba -Isrc/kernel \
  tests/core_test.c src/gba/cpu.c src/gba/bus.c src/kernel/services.c -o build/core-test
build/core-test
gcc -std=c99 -O2 tests/game_rules_test.c src/game/rules.c -o build/game-test
build/game-test
```

补充检查可独立运行。mGBA 只用于额外的启动对照。

```bash
sudo apt-get install --no-install-recommends mgba-sdl
python3 src/game/check_mgba.py
python3 scripts/check_field_native.py  # 宿主规则与逐帧画面比较
python3 tests/regional_music_test.py   # 七曲资源与六首程序曲再生成
python3 scripts/test.py --case COLLECT-01  # 南汇真实键盘九鸟、76 分、三枚印章
python3 scripts/test.py --case CASE-01     # 南汇领奖、收藏与换装
python3 scripts/test.py --case PERSIST-01  # 四槽跨进程恢复
python3 scripts/test.py --case PERSIST-02  # 覆盖写入中断、重启拒读和修复
python3 scripts/test.py --case JOURNEY-02  # 内核中按游戏规则连续完成十二站和出海
```

## 四区配乐

封面用本地 MusicGen 生成的《林间初晓》。四区依次播放《湖上苇笛》《山径回声》《雪林疏钟》《归羽》，甲板单独播放含海浪声的 `seawatch.wav`。程序谱曲可离线生成，构建直接读取随附 WAV。来源、生成参数及非商业使用说明见[音乐说明](resources/music/brief.md)。

此前修复、对应测试编号及额外的约拍、计划与跟拍组合检查见[修复复测记录](docs/repair-checks/README.md)。

## 演示、已知问题与打包

[本版修复与证据](tests/stability/index.md) · [演示验收步骤](docs/demo-checklist.md) · [上一版配音稿 PDF，仅供参考](docs/showcase/羽野手记-完整配音台词.pdf)

`docs/showcase/` 对应上一版卡带和旧片的时间轴。不要复用旧片作为当前构建的证据。`make demo` 只检查现有材料，不会录制。旧脚本 `scripts/record_demo.py` 依赖早期时序，请勿在保留历史文件的目录中运行。

本目录可直接制作开发包，使用新目录以保护历史证据。当前没有同版视频。正式提交时需另行准备与本版一致的演示及录制证据，再在打包命令加上 `--strict --include-video` 并复核。

~~~bash
release_dir=$(mktemp -d)
/usr/bin/python3 scripts/package.py --student-id 524030910003 --name 王练文 --out-dir "$release_dir"
/usr/bin/python3 scripts/check_reproduction.py "$release_dir/524030910003_王练文_Project.zip" --jobs 3 --out-dir "$release_dir/checks"
~~~

复验包含常规 245 项、mGBA 交叉验证及内核、卡带、两份 PCM 的摘要比较。它不代表统一入口的全部 299 项均已复测。
## 兼容范围与限制

- 这是为本项目 ROM 实现的 ARM-only GBA 子集：Mode 3、KEYINPUT、近似 VCOUNT、立即 DMA3、有限内存区。不是通用商业游戏模拟器，不支持 Thumb、BIOS、GBA 音频、图块/精灵硬件或精确时序。
- ROM 不含 Nintendo logo，已验证 mGBA 的 BIOS-free 卡带启动，不保证原装 GBA 的 BIOS 校验。
- 内核采用单核有界协作调度，没有抢占、MMU、用户态隔离或文件系统。四个槽位通过 QEMU 的 `memory-backend-file` 跨重启保存，F8 只恢复已验证的中断写入。不能保证宿主机物理断电时的数据落盘顺序。
- 正常运行音乐由内核提交到 PL041；游戏 ROM 本身没有音频功能。
- WSL 共享盘上的逐字节串口写入会拖慢 QEMU。测试和录制已在原生 Linux 临时目录 运行 I/O，结束后复制证据；交互启动则直接输出终端。

来源、Agent 参与范围、实现取舍与实测解释见 [项目报告](report.md)。
