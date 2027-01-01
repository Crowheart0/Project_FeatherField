from pathlib import Path

note = """
## 轮次 U · 船夫回到海上（修正误放到码头的 NPC）

- **误放修正**：上一轮把 OLD FEN 画进了上海码头的登记簿页（`guide_art.h` 的 `wharf_boatman(92,144)` 与问答选项），本轮全部撤回，码头页恢复为 `A SET SAIL - THE CREW IS COMPLETE` + `GIFTS SIGN A CREW` 的原样。
- **他真正的位置**：`src/game/overworld_art.h` 的 `trail_guides[12]`（OPEN SEA）由 `{"OPEN SEA","FAN","SEA CAPTAIN",…}` 改为 `{"OPEN SEA","OLD FEN","BOATMAN","WHICH WATER TONIGHT BIRDER","LEFT-RIGHT PICKS THE RUN.",RGB(9,14,19),RGB(27,24,14),RGB(11,9,8)}`，于是海图上的 NPC、名字条、对话台词、HUD 同时变成他；`map_people()` 再给他补一顶深色雨帽（`rect(x+3,y+2,10,2)` + 帽檐），站姿沿用海图的油布外套配色。
- **水道的选择搬到他对话里**：`guide_rules.h` 的 `guide_input()` 增加 `if (g->region==SEA_MAP && (keys&(KEY_LEFT|KEY_RIGHT))) { g->sea_route^=1u; return 1; }`；对话面板在 `overworld_art.h:309` 用 `text(47,140,…)` 直接显示当前选择（`INNER CHANNEL` / `OPEN WATER`），不再借码头那三个选项。
- **礼物入口**：`src/game/campaign.h` 的 `map_input()` 在第一次与他搭话时 `if (map==SEA_MAP && !g->sea_gift) g->sea_gift=1;`，黄铜船铃改由他本人交给你（`gift_art.h` 的来源改为 `OPEN SEA`）。
- **顺带修掉的重叠**：名字条原来把职位写死在 `x=34`（对话面板是 `x=75`），`OLD FEN` 比 `FAN` 宽，会压在一起；现在按名字实际宽度计算（`for(const char*q=…;*q;q++)gx+=6;`）。
- **验证**：四件套 PASS；`build/prevshots/map-12-sea.png` 显示 `OPEN SEA / PELAGIC RUN` 与 `OLD FEN BOATMAN`；`build/prevshots/sea-port.png` 显示码头页已无船夫；`build/pier-zoom.png` 是 6 倍放大的雨帽特写。
"""
q = Path("docs/chat-log-20251201.md")
q.write_text(q.read_text(encoding="utf-8").rstrip("\n") + "\n" + note, encoding="utf-8")
print("docs appended")
