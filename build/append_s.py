from pathlib import Path

note = """
## 轮次 S · 码头的水道选择（可交互分支）

- **新增状态**：`src/game/rules.h` 的 `GameState` 增加 `uint32_t sea_route;`（0 内航道、1 外海），与 `sea_gift` 同行声明。
- **交互**：`src/game/guide_rules.h sea_port_input()` 顶部加 `if (keys&(KEY_LEFT|KEY_RIGHT)) { g->sea_route^=1u; return 1; }`；A 键依旧出海（放行前补发船铃），B 键返回地图。
- **界面**：`src/game/guide_art.h sea_port_screen()` 的登记簿底部改为两行——`WHICH WATER TONIGHT BIRDER` 与 `> INNER CHANNEL` / `OPEN WATER` 双选项，选中项用 `GOLD` + `>`，另一项 `PAPER`（该字体无 `,`、`?` 字形，文案按纯字母处理）。
- **分支效果**：`src/game/rules.c` 的 `sea_pick(seed,day,route)` 新增两张权重表——内航道 `inshore[16]` 以 30~35 的港湾鸟为主，外海 `offshore[16]` 以 36~38 的鹱类/海燕为主；`sea_record()` 的计分改为 `2 + (first?6:0) + (sea_route==0?1:0)`，即内航道风平浪静、记录更整齐，外海鸟更稀罕。
- **验证**：`build/render_wharf.py` 用宿主预览器把两套水道各渲染一张（`build/prevshots/sea-port.ppm` 与 `build/prevopen/sea-port.ppm`，差异区域 `(19,135)-(193,142)` 正好是选项行），拼图 `build/wharf-options.png`；QEMU 走 `scripts/check_voyage.py` 的航线到码头后按 A 可正常出海（`phase=7 map_book=12`、`fault=0`）。
- **ROM**：`build/feather.gba` 524,288 B。
"""
q = Path("docs/chat-log-20251201.md")
q.write_text(q.read_text(encoding="utf-8").rstrip("\n") + "\n" + note, encoding="utf-8")
print("docs appended")
