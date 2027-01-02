# 羽野手记 · 历史成片与重新录制要求

以下是上版记录。旧版卡带 `db4570b8`，内核 `e09e0370`。原视频保留在旧版交付目录 · [录制摘要](course-evidence/receipt-db4570b8.json) · [采样与剪辑时间表](course-evidence/音画核对.json) · [台词 PDF](course-evidence/羽野手记-完整配音台词.pdf)

本轮卡带 c2296100 与内核 aa81c412 需要新录制。以下时间轴和原声检查数据只适用于历史成片。

| 成片时间 | 可核对的画面、按键和声音 |
|---|---|
| 00:00–00:18 | 署名王练文、学号 524030910003、操作系统与工具链、启动参数、四项调度工作。片头没有配乐 |
| 00:18–02:12.50 | 同一进程原速连续，包含启动自检、换装、地图、好感、秘境、委托、选鸟、跟焦、相册和存档。键盘由脚本通过 QMP 发送，原声由同一 QEMU 进程的 PL041 输出 |
| 01:04–01:14 | 听按 P 后的变化。音乐停止，选鸟声仍可听见，再按 P 音乐恢复。右栏同步显示输入、串口进度和波形 |
| 01:21–02:12 | F5 后故意超时。F9 恢复第二段对焦，音乐不跟着倒退。白鹭展翼 75 分，构图为零，关卡得 8 分。置顶、写入 1 号槽 |
| 02:12.50–02:51 | 新进程读回同一临时盘中的委托和印章。交付、回信、F10 监视栏 |
| 02:51–04:03 | 从自由旅行进入辽宁，剪去前置和重试等待。飞行首领、金区命中、庆祝。新一轮出海、外航三段、跟拍加分、夜航、海照复看 |
| 04:03–04:44 | 两次实录的终端输出节选。此处独立运行了 10 项，另核对 245 项记录。未把这些片段说成整套测试录像 |
| 04:44–05:00 | F8 实验前后截图。覆盖中断且恢复再次中断，重试后原槽逐字节一致。片尾说明指令集边界 |

片头、终端、F8 截图与片尾无背景配乐。没有人声配音，作者可对照台词现场讲解。时间轴 SRT 用于排练。单独提交的主 MP4 保留实机音轨。

## 证据与人工确认

视频为 H.264、1920×1080、30 帧每秒，音频为 AAC、44.1 kHz 双声道。录制前保存四份构建摘要，录制后重查。实测片长与音轨均为 300 秒。对照剪辑表检查每段编码前 PCM 与同次录音，核对连续段 114 个完整秒的编码前后偏差和 30 帧画面。对照 [终端 A](course-evidence/runner2-terminal.jsonl)、[终端 B](course-evidence/window_test-terminal.jsonl) 和 [恢复记录](course-evidence/rollback.json) 可定位每条命令与截图。

自动探测无法替人确认主观听感。请实际观看解压出的 MP4，确认署名、游戏原声、连续操作、扩展和测试命令五项。只有已核实的项目才能在 `docs/demo-evidence.json` 的 `review` 中置为 true。未签认时 Q40 保持 PARTIAL。修改画面或音轨后应重新核对录制证据和摘要，不可把旧签认用于新片。

```bash
/usr/bin/python3 scripts/verify_demo.py
/usr/bin/python3 scripts/test.py --candidates --jobs 2 --resume
/usr/bin/python3 scripts/verify_all.py --summary
out=$(mktemp -d)
/usr/bin/python3 scripts/package.py --student-id 524030910003 --name 王练文 --include-video --strict --out-dir "$out"
/usr/bin/python3 scripts/check_reproduction.py "$out/524030910003_王练文_Project.zip" --jobs 3 --out-dir "$out/recheck"
```

在独立副本中执行。单独 `--case Q40` 只新增单测档案，更新整组需用上面的 `--resume`。最后从新目录再查 ZIP 中恰有一份 MP4，且不含玩家盘。
