from pathlib import Path

p = Path("docs/chat-log-20251201.md")
note = """
## 轮次 AD · 严格测试扩充（68 项）

- **三层测试**：35 项内核自测（`tests/core_test.c`，随内核启动执行，`BOOT-01` 汇总为 `SELFTEST failures=0`）+ 33 项 QEMU 硬件/交互用例（`scripts/test.py`）+ 4 套 Linux 主机单元测试（`game_rules_test`、`field_flow_test`、`watch_render_test`、`field_activity_test`）。
- **新增 24 项**：CPU-09/10/11（SWI、未对齐 LDR、协处理器）、BUS-04/05（未映射读、EWRAM 边界）、KEY-01（键寄存器）、DMA-04/05/06（repeat 位、非法目的、零长度）、SCHED-03/04（零预算、无进展让出）、QUEUE-02（跨环绕）、SNAP-04（快照跨 init、clear 后拒绝）、SAVE-05/06（越界槽、摘要钳位）、INPUT-03/04（未映射键、连打）、AUDIO-05（静音窗口 RMS）、PAUSE-01（暂停往返）、TRACK-02（按省选曲）、SAVE-03（空槽读档）、GUIDE-02（成就页反复开关）、RESET-01（两次退回标题）、RES-01（边走边连打）。
- **机制修复**：`services.c` 的 `save_slot_write()` 增加越界槽保护；`drivers.c` 补 `0x5a→START`；`campaign.h` 地图上 Enter 真正打开手册。
- **记录**：`tests/results/results.md`/`results.json` 逐条给出编号、结果、预期、实际与单跑命令；`docs/test-cases.md` 增补 24 行目的与步骤；`report.md`/`README.md` 计数改为 68。
- **结果**：统一入口 68/68 PASS；`check_reproduction.py` 在干净目录重建后同样 68/68，`kernel.elf`/`feather.gba`/`music.pcm` 字节一致；交付包 `dist/524030910003_王练文_Project.zip`（288 文件）。
"""
p.write_text(p.read_text(encoding="utf-8").rstrip("\n") + "\n" + note, encoding="utf-8")
print("round AD appended")
