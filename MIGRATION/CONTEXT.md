# 羽野手记 · 换账号交接

[可复制的提示词](PROMPT.md) · [课程要求](../demand.txt) · [构建和按键](../README.md) · [项目报告](../report.md) · [摄影指南](../docs/photography.md) · [测试总表](../tests/verification/index.md)

## 当前目标和边界

用户是本项目的作者。交接时的请求是完成摄影升级、补测、修复和验证后，将完整工程迁移到 [Crowheart0/Project_FeatherField](https://github.com/Crowheart0/Project_FeatherField)。继续工作时以用户下一条指令为准，优先用中文，直接处理能自行判断的实现细节。除非用户另行授权，不录制新视频，不使用付费生成服务，不修改原存档，不覆盖已有提交包，不自动对外推送新改动。

课程要求在自制内核上运行 GBA 游戏并独立播放音乐，系统及设备要在 QEMU 内验证，固定功能、内核机制和扩展要有编号、目的、步骤、预期和实测。截止时间与提交格式以 demand.txt 为准。现有 demo.mp4 与较早压缩包仅保留作历史资料，视频有旧版画面和字幕错位。最新开发包在 dist/photo-playtest/，不含个人存档或视频。它可用于复验，课程提交仍需单独补齐对应版本的演示。

## 原样迁移的范围和还原

原工程根目录为 `D:\files\OS\final\524030910003_王练文_Project\524030910003_王练文_Project`，仓库根目录直接对应这一层。包含源代码、原始资源、测试脚本和历史实测、文档、编译产物、压缩包、原视频与存档。额外的 .gitattributes 禁止换行转换并指定 saves.bin 使用 Git LFS。MIGRATION 目录用于交接，original.json 逐个记录原工程文件的 SHA-256、长度、修改时间和符号链接目标。Git 不跟踪空目录或原文件时间，校验程序可重建空目录。上级目录的早期项目评审 [build_report_m06376.md](build_report_m06376.md) 作为历史附件单列。未放入工程外的会话原文、终端历史、账号配置或凭据。

建议在 Ubuntu / WSL 的 Linux 文件系统中还原。先准备 Git 与 Git LFS。在启动、编译、写入 Python 缓存或复测**之前**核对原件。

```bash
git lfs install --skip-repo
git clone https://github.com/Crowheart0/Project_FeatherField.git
cd Project_FeatherField
git lfs pull
python3 -B MIGRATION/verify.py --restore-dirs
sha256sum saves.bin build/feather.gba build/kernel.elf
```

在不支持符号链接的 Windows 工作树里，8 个来自 QEMU 依赖目录的链接可能表现为同内容文本。建议用 Linux 原生检出。完整工程包含旧的测试记录和构建缓存，不能把旧目录中的测量数字当作本轮结果。若以后修改了文件，原件校验将如实显示差异。

- saves.bin 为 134217728 字节，SHA-256 为 `2a834341996f5df151fb9badbc6e4eb384bf7fd484fb38def9ed048395f1d8f7`。
- build/feather.gba 为 `daacdcc1ee93cb49a1fee6c4de38a64f5f0da4bbefdff8e14ed8179a4e5cb90e`。
- build/kernel.elf 为 `dd0a615eff857a54cd4264981c8556c5764a23b01e19149b981bbffe2485c696`。

## 在新账号继续

1. 先读根目录 demand.txt、README.md、report.md，再读 docs/play-guide.md、docs/photography.md、docs/postbook-test-plan.md、tests/verification/index.md。task_plan.md、findings.md、progress.md 和 docs/ 下的历史评审保留当时的发现，计数以当前实测表为准。
2. 软件开发在 Windows + WSL Ubuntu 下进行。用 /usr/bin/python3，避免依赖其他工程的 Conda mc 环境。需要 arm-none-eabi-gcc、QEMU ARM、Pillow 等，依赖和补测所需工具见 README。常规环境用 ARM926 的 versatilepb、自制内核和独立 GBA 卡带，mGBA 用于交叉验证。
3. 试玩时显式使用临时存档副本。运行下面的命令不会把新的进度写回原 saves.bin。若要从空白开始，跳过复制那一行。
   
```bash
playdir="$(mktemp -d)"
cp saves.bin "$playdir/play.ram"
mkdir -p build/gui-tmp
TMPDIR="$PWD/build/gui-tmp" /usr/bin/python3 scripts/run.py --ram "$playdir/play.ram"
```

4. GTK 若出现 No space left on device，检查 Linux 临时目录空间和 inode。自动测试需要支持 Unix socket 的临时目录。复制旧存档后从 LOAD GAME 选择 IMPORT V2 JOURNAL 或 IMPORT OLD JOURNAL，只导入验证过的进度，再另存空槽。F5/F9 仅为运行中的快照，Esc 管理四个持久槽。
5. 改代码前先看对应模块和已有编号。构建用 `/usr/bin/python3 scripts/build.py`。涉及系统行为时实际运行自制内核，宿主检查只能补充。保留原断言、失败记录和复测证据，勿把不同构建的结果拼成一次通过。

## 游戏目前的设计

- 原创像素团子鸟和像素人物。上海、浙江、江苏 → 福建、江西、湖南 → 四川、云南、贵州 → 黑龙江、吉林、辽宁。四组地区各有主题曲和玩法，第三站为首领。南汇码头通往海上调查。共 39 种鸟、18 项成就、14 件纪念品，七首曲目和 18 种音效。
- 地图含角色换装、本地向导、互动回复和表情、生境、惊飞、路线册和奖励。出现名单共用省份鸟表。欧亚鸲是南汇特别来客，不能放入野外随机惊飞。季节与天气属于游戏规则，分布依据见 docs/bird-distribution-audit.md。
- Tab 打开图鉴，地图 Enter 为成就，图鉴 Enter 为礼物。A/Z/空格确认，B/X 取消。观察页的 B 会换天。成就页输入 ↑↑↓↓←←→→AABB 切换辅助。测试模式与普通进度分开验证。P 控音乐，M 控音效，F10 显示运行计数。
- FIND THE BIRD 移动镜筒，有效观察普通情况下 50% 起飞。飞行须先移框锁定，再判定对焦条。二段拍摄先 TRACK 后 SHUTTER。待机姿态、清晰度、成功表情和取景位置均参与反馈。保留向导约拍、循声、每日计划、航段、跟拍和展览。
- 最新摄影版从地图或选鸟页按 Tab → ↑ → Enter，详情按 Tab 看上一张。左右看最佳、各行为和空缺提示，A 置顶，B 返回。列表 Tab 查看全部 39 种。按可达条件统计 74 个行为格，12 种仅一格。每种行为各留一张最佳，同分留早拍，首拍信息、最近和全相册一个置顶位单独保存。
- 对焦、构图、时机、行为、追踪各 20 分。成功照从一星起，40 / 60 / 75 / 90 分升星，针对失分最多的项提示。摄影分独立于关卡分。陆地用快门位置、姿态、方向、时段、天气、滤镜重绘 160 × 92 像素，海面在叠加提示前采样 48 × 48，保存在游戏内。旧照片标为 LEGACY，无原始数据不补造分数。
- 重点文件在 src/game/photography.h、print_art.h、rules.c、rules.h、game.c、seawatch_art.h、species_data.h 和 src/kernel/journal_import.h。注意 256 KiB EWRAM 限制，地形与飞行缓存复用。改变存档布局要同步旧档导入、GameState、测试的地址读取和必要的版本识别。

## 本轮实测与遗留风险

本轮共 295 个独立编号，294 项通过，0 项失败，1 项部分验证。Q39 末轮为 PASS，4/4 版本与并发组合通过。QEMU 8.2.2 使用 1 个进程通过 245 项、QEMU 10.2.1 使用 1 个进程通过 245 项、QEMU 8.2.2 使用 3 个进程通过 245 项、QEMU 10.2.1 使用 3 个进程通过 245 项。 Q40 独立重建和 245 项回归、mGBA、四份产物对比通过，视频核验留空。

- 先跑升级前 40 项，得到 28 项通过、8 项失败、4 项部分验证。见 [原始记录](../tests/candidates/pre-upgrade/results.md)。修复了含逗号路径、过期约拍、行为格与展览显示、长按移动、最大分数等问题，补做 DMA、满音效队列和显示验证。测试端修复连续按 B 可进入路线册的遗漏，以及航段结束时重复发送按键的问题。
- [常规 245 项](../tests/results/results.md)含 164 个内核断言、1 个启动核对和 80 项操作检查。七种被破坏的证据副本均被拒绝。Q26 无辅助走完十二站并重启出海。Q34 的时钟回绕用了加速虚拟时间。Q37 的显示检查限于虚拟设备及窗口，Q38 在宿主扫描 833 页。
- [摄影专项](../tests/photography/results.md)前九项使用自制内核，第十项在宿主逐像素比对选定画面的有效区域，330 帧中 3,960,702 个像素相符。另有 14 组原生辅助检查和 mGBA 启动、DMA3 与 38,400 个 Mode 3 像素对照，不重复计入 295 项。
- Q39 每轮运行 QEMU 8.2.2 和 10.2.1，分别使用 1、3 个工作进程。两次早期运行各有一个单进程组合在 COLLECT-01 的日章检查上失败。保留 [首轮](../tests/candidates/matrix-first.json)、[第二轮](../tests/candidates/matrix-second.json)和[末轮](../tests/candidates/Q39.json)。若后续追查，记录每次框选失误、焦点位置、按键发出和客体实际消费的时刻。保持九鸟、76 分、三枚日章、无辅助、无故障的原标准。
- Q40 覆盖无视频开发包与严格提交拒绝。临时重建包 SHA-256 和加入最新报告后的开发包 SHA-256 可以不同。应比较内核、卡带、音乐和音效本身的摘要。按用户决定没有新录视频。

## 怎样核验

```bash
/usr/bin/python3 scripts/verify_all.py --list
/usr/bin/python3 scripts/verify_all.py --summary
/usr/bin/python3 scripts/test.py --case CAM-06
/usr/bin/python3 scripts/test.py --case Q13
/usr/bin/python3 scripts/test.py --case COLLECT-01
/usr/bin/python3 scripts/verify_all.py --jobs 2
```

先在原件上核验，再在工作副本运行会重写报告的命令。单项重跑可能使单项结果与原汇总不一致。常规回归、摄影、补测依次运行的命令分别为 scripts/test.py --jobs 1、--photos、--candidates。不要并行另启一整套。补测 Q39 耗时长，若未带对应 deb 包则设置 FEATHER_QEMU82。Q40 只完成部分验证时，总入口会返回非零。详细命令、实测和版本见 tests/verification/index.json。
