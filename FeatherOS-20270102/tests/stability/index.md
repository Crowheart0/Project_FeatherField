# 羽野手记 · 文字与调试断点复核

2027 年 1 月 2 日。对应 [项目说明](../../README.md) 与 [课程报告](../../report.md)。[菜单实图](contrast/final/menus.png) · [对焦标记](contrast/final/focus-edges.png) · [调试器原始记录](phase/README.md) · [旧流程复现](replay/README.md)

**结论**　测到的浅色小字已全部达到本项目的对比度要求。重新按原顺序运行早期脚本，13 组里有 2 组在写盘调试期间再次启动。只修改调试器处理暂停应答的步骤后，同一内核 13 组均通过。当前发布版 42 次 QEMU 启动中，未出现二次启动或 ARM 数据访问异常。

## 怎样看这些数字

- 测试环境为 Windows、WSL2 Ubuntu 24.04、ARM GCC 14.2.1、Python 3.12.3、QEMU 10.2.1。内核在 VersatilePB 上执行，显示、输入、音频、快照和写盘由自制内核驱动。断点应答修复只在宿主调试脚本中。游戏画面与旧档兼容更新分别编入卡带和内核。
- 内核 SHA-256 为 `aa81c4128c31f27261b96f825e3d2343a44b139b412a1bc20243c1c3666ca5f7`，卡带为 `c229610090c15431686a9af6342140ba63cbaf9b5e53109e338c58059773405a`。完整构建信息见 [run.json](../results/run.json)。
- 本轮从[统一入口登记的 299 项](registry.txt)中运行 **264 项，264 项通过**。其中 [245 项常规](../results/results.md)、[10 项摄影](../photography/results.md)、[4 项剧情与探索](../stories/results.md)、[5 项补测](selected/tests/single/) 分别计数。补测为 [Q13](logs/target/Q13.log)、[Q27](logs/target/Q27.log)、[Q30](logs/target/Q30.log)、[Q37](logs/target/Q37.log)、[Q38](logs/target/Q38.log)。日志中的 tests/single 路径从本目录下的 selected 起算。其余 35 项没有在本轮重跑。Q39 跨版本和 Q40 视频验收也未计入。
- [证据检查](logs/verify.log)核对 48 个证据组、57 份串口记录和 4 个构建摘要。[七次故意破坏副本](logs/challenge.log)均被拒绝。另做 [mGBA 交叉验证](logs/mgba.log)和 [14 组宿主测试](../field-update/native.json)。mGBA 只验证卡带入口及菜单。以下专项与重复启动均不叠加到 264 项中。
- [Windows 启动器](logs/check-20270102-202435-424.log)使用隔离测试盘和真实 GTK 窗口，音频输出约 125.09 秒，程序正常退出。[串口](logs/win-check-20270102-202435-8103.log)记录 123 次统计。该检查验证播放链路，不评价听感。
- 原始迁移盘、已有试玩盘、旧演示和旧包都不参与覆盖。单独启动时用新版专属盘。旧档导入仅承接可识别的长期进度，建议另存空槽。[实拍迁移记录](course-import/summary.json)覆盖上一版陆地与海上照片、曝光、委托未完成与已交付、另存和冷启动。[手记检查](logs/station.log)核对 72 种状态及两份旧记录、一份新记录，拒绝错卡带和损坏记录。参阅[迁移说明](../../docs/photo-migration.md)。

## 文字从哪里变清楚了

旧版的锁定说明、提示、角色职业和地图文字在浅底上太淡。现在浅底使用深棕、深绿和深灰，深底保留浅字。选中箭头、勾、空心框和底线保留。图鉴缩略图与换装标签有独立空间。对焦提示上移一像素，字脚与三角之间留出整行空白。对焦区域和计分规则不变。

| 检查 | 旧版 | 发布版 |
|---|---:|---:|
| 最差笔画与底色亮度比 | 1.0394∶1 | 4.6007∶1 |
| 任一模拟视图低于 4.5 的可见绘字 | 14,650 | 0 |
| 存在低于 4.5 的笔画边缘 | 14,662 | 0 |
| 委托箭头最低亮度比 | 2.028∶1 | 5.480∶1 |

[测量说明与旧版对照](contrast/README.md)和[严格复跑](strict.json)覆盖 3,261 个渲染状态、51,925 次可见绘字和 6,636,244 个笔画像素。包含原色、灰度及三种模拟色觉。原先报告中原色低于 3 的 2,858 次绘字均按位置和内容对齐复查。152 个对焦状态的 y=120 全行留白。[实机选择页](contrast/final/play/09-choice.png)核对两张委托卡固定区域，56,240 个 PL110 像素全部相同。大规模样本由宿主调用实际绘图代码构造，不能据此保证每个状态均能通过按键到达，也不能替代不同屏幕和玩家的阅读体验。

### 复查中遇到的失败

- [旧颜色检查](logs/world-original.log)与[路线页检查](logs/native.log)分别依赖原有浅绿、浅棕。展览标题仍按固定 RGB 复核，路线文字从仅检查至少一个旧色像素改为逐像素比对整个地名和底色。现行 [T79](logs/world.log) 218 个状态、773 项断言和[界面回归](logs/native-retest.log) 1,636 帧均通过。
- 初次 [STORY-02 路径错误](logs/check-final.log)已改用随现场状态保存的原图。[通用检测](logs/initial-palette.json)曾标出声迹、每日计划两页不足八色。两页本来只有六色。[专项复核](logs/book-final.log)对两页分开指定参照，要求六色、每页 600×400 像素全部相符，仍校验色深、缩放和外框。互换页面差 81,066 个像素，单独改动四个像素也被检出。通用路径的八色门槛保留。辅助绘制入口已移至 nanhui_book.c，避免旧版分析器误读两个 C 入口。[最终 10 张实机帧](vision/summary.json)及[严格检查](logs/book-strict.log)通过。

## 混合断点为什么会影响调试

测试需要先在写到存档中段时暂停，再在发布有效标记的指令前暂停。原脚本让 QEMU 管理接口继续运行，只检查是否停下，随后就撤掉写监视点。它没收到调试器报告的具体停止地址。现在从调试连接继续，核对写监视点停止原因、地址、校验和及程序位置，向 QEMU 确认收到应答，再撤旧点、设下一处执行断点。构建摘要、符号和指令不符就停止测试，不套用过去的地址。

| 观察方式 | 结果 | 说明 |
|---|---|---|
| [早期三份异常](phase/observations/) | 3 份失败原样保留 | 其中两份有处理器异常跟踪 |
| [旧版分组对照](phase/baseline/summary.json) | 原流程和修复流程各 12 次，均未重启 | 收到并确认正确地址分别为 0 次、12 次 |
| [同序复跑](replay/README.md) | 原流程 11/13，最小改动 13/13 | 同一旧版内核和卡带，主槽 F9 后 F5、备份 F5 后 F9 两组复现异常 |
| [三个原始异常组合](replay/index.json) | 单独重跑原流程 0/3，最小改动 3/3 | 三次均捕获 ARM 数据访问异常和二次启动，使用各自新生成的测试盘 |
| [最终版](phase/check.log) | 17 组主检查、6 组对照、12 组重复验证全部通过 | 共 42 次启动，16 次混合切换均确认应答，0 次二次启动 |

本轮在旧流程共复现五次。旧版同序实验中，两次数据访问异常后都出现第二次启动，发生在两个按键事件打印前。仅更换[监视点应答处理](replay/stop-reply.patch)即可通过这一对照。该证据支持调试流程与异常有关。试验具有时序敏感性，尚不能把三份早期日志的全部原因唯一归到 QEMU 内部某行代码。普通游戏无需开启调试连接，测试时不向来宾写入寄存器或存档字节。

## 复核命令

从已构建的工程根目录运行。现场测试请使用独立副本，`d` 是新临时目录。需要新建环境时先按 README 安装依赖和构建。

```bash
set -e
s=tests/stability
d=$(mktemp -d)
python3 -B scripts/verify_results.py
python3 -B scripts/verify_results.py --challenge
python3 -B "$s/phase/check_phase.py"
python3 -B "$s/phase/check_phase.py" --only-mixed "$s/phase/baseline"
python3 -B "$s/replay/check_replay.py"
python3 -B "$s/phase/run_all.py" --out "$d/phase"
python3 -B scripts/qa/vision.py "$d/vision" \
  --story "$s/contrast/final/play/evidence/STORY-02/play" \
  --pl110 "$s"/inputs/{overworld,birder,page0,page2,page4}.png \
  --nanhui-book "$s"/inputs/{page1,page3}.png
python3 -B "$s/contrast/compare.py" "$d/check" --vision "$d/vision" \
  --before "$s/contrast/baseline" --story "$s/contrast/final/play" --strict
python3 -B scripts/check_field_native.py
python3 -B scripts/test.py --jobs 3
python3 -B scripts/test.py --stories
python3 -B scripts/test.py --photos
for c in Q13 Q27 Q30 Q37 Q38
do
  python3 -B scripts/test.py --case "$c"
done
```

其中 vision.py 使用随包的原始实机截图，不再启动 QEMU。新增现场拍摄方法见[画面验证](contrast/README.md)。旧版导入须另备同版工程，使用 `python3 -B scripts/qa/course_import.py --old 旧版工程绝对路径 --out "$d/import"`。原有演示对应 db4570b8，未作为本版的课程验收依据。
