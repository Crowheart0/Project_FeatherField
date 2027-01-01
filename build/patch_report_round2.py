from pathlib import Path

p = Path("report.md")
t = p.read_text(encoding="utf-8")

old = "本版统一入口登记 43 项，最终运行状态、时间和每项观测值记录在实测表。"
new = ("本版统一入口登记 68 项：35 项内核自测（CPU/BUS/KEY/DMA/SCHED/QUEUE/SNAP/SAVE/GAME，"
       "由 `BOOT-01` 汇总为 `SELFTEST failures=0`）与 33 项 QEMU 硬件与交互用例。"
       "最终运行状态、时间和每项观测值记录在实测表。")
assert old in t
t = t.replace(old, new, 1)

old2 = ("测试不仅包含正常路径，也包含内存末尾越界、ROM 写保护、未支持指令、无效 DMA 源、"
        "超长 DMA 的预算、队列耗尽、无效键、空恢复、重复覆盖、错误时段、体力不足、重复观察与结算重开。")
new2 = ("测试不仅包含正常路径，也包含内存末尾越界、ROM 写保护、未支持指令（含 SWI 与协处理器编码）、"
        "未对齐访问的 ARMv4 旋转语义、EWRAM 末字节与跨界字、DMA 的 repeat 位/非法目的/零长度、"
        "调度预算为 0 与“无进展即让出”、事件队列跨环绕、越界存档槽与摘要位域钳位、未映射按键、"
        "静音窗口录音、暂停反复进出、空槽读档、手册与成就页反复开关、连续两次退回标题、"
        "以及边连打按键边远行的输入风暴。")
assert old2 in t
t = t.replace(old2, new2, 1)

p.write_text(t, encoding="utf-8")
print("report §7 updated")

r = Path("README.md")
s = r.read_text(encoding="utf-8")
if "tests/results/results.md" in s and "68" in s:
    print("README already references the 68-case table")
