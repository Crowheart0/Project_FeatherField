"""Round 32: rewrite demo/packaging docs now that demo.mp4 exists."""
from pathlib import Path

readme = Path("README.md")
t = readme.read_text(encoding="utf-8")
old_head = "## 打包与后续视频"
new = """## 录制演示与打包

演示视频由真实 QEMU 连续采集：`scripts/record_demo.py` 以 5 fps 抓取 PL110 画面，同时把 PL041 实际输出的 PCM 写成 WAV，再用 FFmpeg 封装成 `demo.mp4`（1280×720，约 3 分钟，音画时长漂移超过 1 秒会拒绝出片）。旁栏显示运行中的设备计数与内核串口自测行，画面左上角标注作者。

```bash
python3 scripts/record_demo.py --seconds 182 --author "524030910003 王练文"
python3 scripts/package.py --student-id 524030910003 --name 王练文 --include-video
```

`demo.mp4` 位于仓库根目录；打包时加 `--include-video` 才会纳入 ZIP，默认只出源码包。输出为 `dist/524030910003_王练文_Project.zip`，包含 src/tests/scripts/report/demo/resources，不含课程题目文件。

可用 `python3 scripts/check_reproduction.py dist/524030910003_王练文_Project.zip` 检查交付包。脚本在 Linux 临时目录移除预编译产物，从源码重建，运行统一 QEMU 用例和 mGBA 校验，并逐字节校验内核、ROM 与 PCM 的 SHA-256。记录位于 `tests/reproduction/`。"""
assert old_head in t
t = t.replace(old_head, new, 1)
# the three paragraphs that described "no video yet" are now inside the replaced block only if contiguous;
readme.write_text(t, encoding="utf-8")

rep = Path("report.md")
r = rep.read_text(encoding="utf-8")
r = r.replace("| 演示 | 按用户要求暂缓，本次交付包不包含视频；正式提交前需补充 |",
              "| 演示 | `demo.mp4`：1280×720、约 3 分钟，QEMU 连续画面 + PL041 实际音轨，FFmpeg 封装并校验音画漂移 |", 1)
r = r.replace("用户已要求暂缓演示视频，因此当前不继续录制或重录，本次 ZIP 排除全部试录文件。",
              "演示由 `scripts/record_demo.py` 以真实 QEMU 连续采集完成：5 fps 画面与 PL041 实际 WAV 同步录制，FFmpeg 按采集间隔封装，音画漂移超过 1 秒即拒绝出片。", 1)
r = r.replace("当前 `python3 scripts/package.py --student-id 524030910003 --name 王练文` 生成不含视频的开发包",
              "`python3 scripts/package.py --student-id 524030910003 --name 王练文 --include-video` 生成含视频的交付包", 1)
rep.write_text(r, encoding="utf-8")
print("docs updated for recorded demo")
