import sys
from pathlib import Path
sys.path.insert(0, 'scripts')
import test

doc = Path('docs/test-cases.md')
lines = [
    '# 编号化测试用例', '',
    '统一入口登记 180 项 QEMU 用例（`--list` 列出 180 个编号：`BOOT-01` 与 131 项内核启动日志批量判定的自测同一次内核启动判定，另有 48 项 QEMU 设备/流程场景）。统一命令为 `python3 scripts/test.py`。单项命令：`python3 scripts/test.py --case 编号`。每次从 `build/kernel.elf` 启动真实 ARM QEMU，不将宿主 C 测试当作设备验收。预期与实际结果由脚本写入 `tests/results/results.md`。', '',
    '| 编号 | 目的和步骤 | 预期 |', '|---|---|---|']

def clean(v):
    return str(v).replace('|', '\\|').replace('\n', ' ')

for cid, (purpose, expected) in test.CATALOG.items():
    lines.append(f'| {cid} | {clean(purpose)} | {clean(expected)} |')
doc.write_text('\n'.join(lines) + '\n', encoding='utf-8')
print('wrote', len(test.CATALOG), 'rows')

r = Path('README.md')
t = r.read_text(encoding='utf-8')
t = t.replace('统一入口，71 项，失败返回非零', '统一入口，180 项，失败返回非零')
r.write_text(t, encoding='utf-8')

r = Path('report.md')
t = r.read_text(encoding='utf-8')
t = t.replace('`python3 scripts/test.py` 与 `--case 编号`，71 项 QEMU 测试',
              '`python3 scripts/test.py` 与 `--case 编号`，180 项 QEMU 测试')
t = t.replace('本版统一入口登记 71 项：35 项内核自测（CPU/BUS/KEY/DMA/SCHED/QUEUE/SNAP/SAVE/GAME，由 `BOOT-01` 汇总为 `SELFTEST failures=0`）与 35 项 QEMU 硬件与交互用例。',
              '本版统一入口登记 180 项：131 项内核自测（CPU/BUS/KEY/DMA/SCHED/QUEUE/SNAP/SAVE/GAME/STATE 等，由 `BOOT-01` 汇总为 `SELFTEST failures=0`，共 132 项共享一次内核启动）与 48 项 QEMU 硬件与交互用例。')
t = t.replace('重建后运行 71 项 QEMU 用例及 mGBA 校验', '重建后运行 180 项 QEMU 用例及 mGBA 校验')
r.write_text(t, encoding='utf-8')
print('docs updated')
for p in Path('.').rglob('*.md'):
    if any(part in ('.git', 'build') for part in p.parts):
        continue
    s = p.read_text(encoding='utf-8', errors='ignore')
    if '71 项' in s or '71项' in s:
        print('still 71:', p)
