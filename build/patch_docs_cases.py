from pathlib import Path
import re

rows = [
    ("CPU-09", "执行 SWI 编码 `0xef000000`", "解码落到软件中断未实现分支，fault=2，PC 停在故障指令"),
    ("CPU-10", "执行未对齐 LDR（`0xe5901001` 读地址 0x11223344）", "按 ARMv4 旋转语义得到 0x44112233，不产生 fault"),
    ("CPU-11", "执行协处理器指令 `0xee000010`", "未实现协处理器 → fault=2"),
    ("BUS-04", "读 0x05000000 与读 VCOUNT（0x04000006）", "越界读 fault=1；VCOUNT=(instructions/256)%228 且可读"),
    ("BUS-05", "EWRAM 边界写读：0x0203FFFC 字、0x02040000 字节、0x0203FFFE 字", "前两者可写读；末一项跨界写 → fault=1"),
    ("KEY-01", "直接写键寄存器 0x04000130，再注入一次按键", "`gba_keys()` 依次返回 0x3FF/0x3FE/0x3F7，`keys_read` 同步"),
    ("DMA-04", "控制字 `0x82000001`（置 repeat 位）发传输", "立即 fault=3，长度与 remaining 不变"),
    ("DMA-05", "目的地址 0x04000000 的传输", "立即 fault=3，不搬数据"),
    ("DMA-06", "传输长度填 0", "按 65536 解释，步进 2048 后 remaining=63488"),
    ("SCHED-03", "预算 0 tick 的调度片", "一条游戏指令也不执行"),
    ("SCHED-04", "EWRAM 未变化的调度片", "跑满 50 条后主动让出"),
    ("QUEUE-02", "36 次入队 + 6 次出队（跨环绕）", "FIFO 顺序正确、dropped=0"),
    ("SNAP-04", "快照后重新 `gba_init`，再 clear 后载入", "首次可载入恢复；clear 后载入失败"),
    ("SAVE-05", "越界槽（4 号）写入与读取（内核自测）", "写入被忽略、读取返回 0，合法槽不受影响"),
    ("SAVE-06", "摘要位域钳位（内核自测）", "score→0x7FF、day>15→0、region>255→255、seen=5→2"),
    ("INPUT-03", "注入未映射键（f13/sysrq/kp_comma/f24）", "`input_count` 不变、phase 不变、fault=0"),
    ("INPUT-04", "25 个键连打后继续操作", "仍能走路与进对话，fault=0，phase 落在正常页面"),
    ("AUDIO-05", "P 静音 1.2 s 后恢复，各录 1.2 s", "静音窗口录音 RMS<5；恢复后 RMS>200，playing 回到 1"),
    ("PAUSE-01", "Esc 连续 8 次往返暂停", "phase 13↔1，trackpos 单调不减，fault=0"),
    ("TRACK-02", "测试模式远行 3/6/0 号省", "track 依次为 2/3/1"),
    ("SAVE-03", "空槽读档", "拒绝载入，留在载入页，分数/体力/记录不变"),
    ("GUIDE-02", "首次走图自动读手册，之后用 Enter 开关成就页 5 次", "每次 B 都回地图，fault=0"),
    ("RESET-01", "连续两次退回标题再开新档", "分数归零、phase=0、无 fault"),
    ("RES-01", "边连按键边远行两次", "loops 增长、kq=0、iq=0、fault=0"),
]

doc = Path("docs/test-cases.md")
text = doc.read_text(encoding="utf-8")
text = text.replace(
    "统一入口登记 44 项 QEMU 用例（43 个 `--list` 编号 + BOOT-01 启动自检）。",
    "统一入口登记 68 项 QEMU 用例（`--list` 列出 68 个编号，含 BOOT-01 启动自检与 15 项内核机制自测）。", 1)

table = ["", "## 第二轮扩充用例（严格测试，24 项）", "",
         "新增用例同样通过统一入口运行：`python3 scripts/test.py`；单项：`python3 scripts/test.py --case 编号`。"
         "标记“内核自测”的条目由 `tests/core_test.c` 编进内核，在 QEMU 启动时执行并把 `TEST <编号> PASS` 打进串口。", "",
         "| 编号 | 目的和步骤 | 预期 |", "|---|---|---|"]
for cid, step, want in rows:
    table.append(f"| {cid} | {step} | {want} |")
text = text.rstrip("\n") + "\n" + "\n".join(table) + "\n"
doc.write_text(text, encoding="utf-8")
print("test-cases.md:", len(rows), "rows added")

for name in ("README.md", "docs/report.md"):
    p = Path(name)
    if not p.exists():
        continue
    s = p.read_text(encoding="utf-8")
    before = s
    s = s.replace("44 项", "68 项").replace("44 条", "68 条")
    s = s.replace("44/44", "68/68").replace("共 44", "共 68")
    s = s.replace("43 个", "68 个")
    if s != before:
        p.write_text(s, encoding="utf-8")
        print(name, "counts updated")
    else:
        print(name, "no 44-style counts found")
