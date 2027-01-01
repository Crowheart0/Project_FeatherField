## 当前基线

- 71 项测试已注册（`python3 scripts/test.py --list`）：内核自测 35 项加 QEMU 设备/流程 36 项。最新一轮统一入口（逐项独立 QEMU 子进程）**71 PASS / 0 FAIL**，`tests/results/results.md`、`results.json` 已刷新（运行时间 2026-12-14T03:22Z）；`docs/test-cases.md`、`README.md`、`report.md` 的计数同步为 71。
- 新增三项：`SAVE-04`（重复读档一致性）、`SOAK-01`（240 次随机按键风暴）、`AUDIO-03`（音乐反复启停）。
- 本轮修掉的都属测试工具缺陷：`scripts/test.py` 曾被旧索引补丁写重复（`HARDWARE`/`summarize`/`main` 各两份，后一份覆盖前一份）；统一入口曾漏跑 4 项；串行共用一个会话会让后来的用例被前一个残留 QEMU 干扰（SNAP-03 超时、AUDIO-02 观测失败）。现已改为每项独立进程、回收残留 QEMU、项目间留间隔，复跑全绿。`dist/524030910003_王练文_Project.zip`（89.6 MB，含 `demo.mp4`）已按新计数重新打包；干净目录复现检查在后台运行中（逐项模式一轮约 1 小时，因为 71 项各启动一次 QEMU）。

## 一、还可以优化的地方

### 测试与构建流程（收益最大）
1. **统一入口耗时**：35 个 CORE 自测 + `BOOT-01` 都读同一次内核启动日志，却各启动一个 QEMU。可把 CORE 合并为单次启动批量判定（保留 `--case` 单独运行能力），预计把全量时间砍掉近一半。
2. **并发**：每个用例的 QEMU socket、临时目录独立，可并行 2–4 个实例；注意计时类断言要像 `AUDIO-03` 那样容忍延迟。
3. **清理**：`tests/results/case-*` 目录每次运行只增不减，建议加 prune 和保留策略。
4. **打包防呆**：`package.py` 缺身份/未带 `--include-video` 时只打印警告；应加 `--strict` 让 CI/复现检查直接非零退出；`check_reproduction.py` 可再加“文档计数 == `--list` 条数”和“zip 比源文件新”两项校验。
5. **demo 录制复用**：`record_demo.py` 内部还会跑 `scripts/test.py` 子进程准备素材；新版逐项模式会显著拖慢录制，可改为直接读取已有 `results.json`。

### 内核（src/kernel）
6. **`sync_map_music()` 每轮主循环都执行**（`src/kernel/main.c:40-70`）：每次读多个 GBA RAM 字并调用 `audio_select`/`audio_fx`。可缓存 `region/phase/audio_off/sound_event` 的上次值，变化才进入，减少每秒数万次的冗余读取。
7. **主循环无节奏控制**（`main.c:131-175`）：满速轮询键盘、2048 指令 VM 切片、两次 `audio_pump()`、`screen_game_present`。可加空闲/帧节奏（如 16.67 ms 上限），并让 `hud()` 每秒重绘只在 `diagnostic` 打开时发生。
8. **资源体积**：`kernel.elf` 的 `.data` ≈ 7.45 MB（PCM 音乐/音效直接内嵌），text 99 KB、bss ≈ 4.02 MB。若要压 ROM/内存，可把音乐改为 8-bit/ADPCM 或降采样率重生成 `music_pcm`（需要同步改 `scripts/compose_region_music.py` 与生成器）。
9. **音效声部**：`drivers.c:85-97` 已有 2 个 FX 声部（`fx_pos[2]`、`fx_voice^=1`），但同帧多个事件时 `sound_event` 只有一个 id，前一个会丢；可加事件队列或优先级（礼物音/徽章音同帧时的取舍）。
10. **`.data` 防护**：之所以有过 VM FAULT 教训（带初值静态变量落入 ROM 被写触发 bus fault），建议在 `src/game/link.ld` 加 `ASSERT` 让 `.data` 非空时链接失败，从机制上杜绝再犯。

### 游戏（src/game）
11. **图鉴表示混用双来源**：`rules.c:16-19` 对 `species<32` 用 `atlas_seen` 位，32 号以后回落到 `region_seen[map]`；而海鸟 id 是 30–38，其中 30/31 同时进 `atlas_seen` 后 7 只只靠 `region_seen`。目前能跑通，但既难懂也是边界高发区——建议统一成 64 位或显式集合结构。
12. **`map_people` 每帧全量重画**人物（含 4 名船员/向导/玩家），可仿照路线册的增量重绘思路只画变化精灵。
13. **物种表维护**：`species_data.h` 的 13×9 `visits` 手工表容易改错，本轮靠 `build/parse_species.py` 辅助；应加生成器或自检断言“每个栖息地恰有 cost 1/2/3 各一、区内无重复”。
14. **暂停菜单细节**：按 A 切歌后光标回 `RESUME` 行；音乐开关在内核下一次服务轮生效（实测 0.0/0.35/0.5 s）。都记录在案，可选优化保持一致性与即时反馈。
15. **存档健壮性**（先在测试项里确认再改）：`save_slot_read` 是否校验魔数/版本/长度/摘要一致性；若不校验，增加“损坏槽位拒绝加载并报错”更稳。

## 二、还可以测试的地方（建议新增）

- **内核故障与边界**：EWRAM/IWRAM 末尾精确±1 字节读写、未对齐地址、DMA 越界/零长度/重叠传输、非法指令组合、非对齐 PC；现有 `CPU-05/09-11`、`BUS-04/05` 已覆盖部分，可扩展到 DMA 与边界。
- **队列/中断**：键盘环形缓冲满（一次灌 64 键）、`keyq`/`irq` 溢出计数、空 pop、定时器 0→1→2→3 级联溢出、IRQ 禁止期间的丢失策略；`SOAK-01` 只断言“没卡死”，未断言溢出计数本身。
- **音频接缝**：单曲循环到末尾回绕两圈的 RMS 连续性（防爆音/静音）；静音→切歌→恢复；同帧多事件（礼物+徽章+出币）；`audio_select(5)` 边界与 `switches` 单调。
- **存档**：4 槽全满、篡改魔数/版本/长度/摘要、同帧重复请求、非法 `cmd=5` 应回 `result=1`、`cmd=3` 复位后按键队列为空。
- **图鉴口径**：`species=31`（进 `atlas_seen`）与 `species=32`（回落到 `region_seen`）的着色/收录差异（对应上面第 11 条风险）；39 种全收集、14 格礼物回绕。
- **游戏流程**：`FINALE` 播放中按任意键/暂停/菜单是否被忽略；观鸟 0 秒边界结算；两种 `sea_route` 事件间隔与内容差异；`SEA_PORT` 页在未满船员/满员/测试模式三条分支。
- **设备/宿主栈**：按键按住重复（repeat）、大小写/扩展键别名混用、QEMU 串口噪声下的日志解析鲁棒性；`SELFTEST failures=` 报告存在时 `BOOT-01` 的判定。
- **流程/打包**：`docs/test-cases.md` 计数与 `--list` 一致性、`package.py --include-video` 缺 `demo.mp4` 的失败码、旧 zip 被 `check_reproduction.py` 拒收、缺工具链时 `build.py` 的报错。
- **性能基准**（可固化指标）：主循环每帧耗时、2048 指令切片的帧内吞吐、音频样本生成数与 wall-clock 偏差（可挂到 `AUDIO-01` 或单独 `PERF-01`）。

以上均为“指出”未擅自改动代码；如需我按优先级实施其中某些项（例如统一入口 CORE 批量化、`atlas_seen` 统一化与测试、存档损坏校验），可以直接指定。