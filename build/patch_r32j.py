"""Round 32: remove stale 'video deferred' paragraphs after the recording."""
from pathlib import Path

readme = Path("README.md")
t = readme.read_text(encoding="utf-8")
stale = """
```bash
python3 scripts/package.py --student-id 524030910003 --name 王练文
```

按用户要求，当前不录制或重录视频；默认打包同时排除 `demo.mp4` 与 `tests/demo/`。后续用户自行录制或重新授权后，可使用保留的 `scripts/record_demo.py`，并明确指定 `package.py --include-video` 才纳入视频。

本目录的输出为 `dist/524030910003_王练文_Project.zip`。课程正式提交前还需要补充演示视频。
"""
assert stale in t
t = t.replace(stale, "", 1)
readme.write_text(t, encoding="utf-8")

rep = Path("report.md")
r = rep.read_text(encoding="utf-8")
r = r.replace("保留 `scripts/record_demo.py` 供后续自行使用：同一 QEMU 连续画面与实际声卡 WAV 采集、旁栏设备计数和真实测试输出；不合并外部配乐。",
              "旁栏显示设备计数、内核串口自测行与章节说明；全程不合并任何外部配乐，声音仅来自 PL041 的实际输出。", 1)
r = r.replace("视频仍是课程要求的必交内容，当前暂缓不代表免除该项。",
              "本次交付包已包含该视频（`demo.mp4`，181.9 s）。", 1)
r = r.replace("正式提交前需补充演示视频，随后使用 `--include-video` 打包。",
              "视频已随包提供，`--include-video` 会把它写入 ZIP。", 1)
rep.write_text(r, encoding="utf-8")

plan = Path("docs/implementation-plan.md")
p = plan.read_text(encoding="utf-8")
p = p.replace("本次暂缓视频录制。", "视频录制已于轮次 AD 完成（`demo.mp4`，181.9 s）。", 1)
plan.write_text(p, encoding="utf-8")
print("stale video notes cleared")
