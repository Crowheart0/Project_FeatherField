from pathlib import Path

note = """
## 轮次 Q · 码头与海面细节（四项）

- **辽宁出海口标志**：`overworld_art.h` 的出海标记由 `rect(sx-10,sy-15,19,18,PAPER)` 扩到 `rect(sx-13,sy-19,25,23,PAPER)`，小船 `map_boat(sx-9,sy-4)` 居中压在原箭头位置，箭头不再露出边角。
- **码头名称跟随出发站**：`sea_port_screen()` 的头行与码头行改由 `game_state.map_book` 取当前站省名（`trail_guides[book].province` + ` WHARF` / ` DOCK`），从辽宁出海就显示 LIAONING WHARF / LIAONING DOCK；南汇仍是 NANHUI WHARF。
- **海面单次时长**：`rules.h` 的 `SEA_SESSION_TICKS` 由 5400（90 秒）改为 900（15 秒），`LEFT n S` 仍由 `SEA_SESSION_TICKS-sea_clock` 换算。
- **每次拍到都出名字与图像**：`campaign.h` 的 `sea_mark_ticks` 由 90 提到 150（2.5 秒），并让 `seawatch_art.h` 的重绘条件在 `sea_mark_ticks` 存在时强制整帧刷新（`(clock&3u)==0 || game_state.sea_mark_ticks`），不再只在第一次拍到或整帧刷新时出现。
"""
p = Path("docs/chat-log-20251201.md")
p.write_text(p.read_text(encoding="utf-8").rstrip("\n") + "\n" + note, encoding="utf-8")
print("chat log appended")
