from pathlib import Path

p = Path("docs/chat-log-20251201.md")
note = """
## 轮次 AA · 出海前的老船夫（六项）

- **小艇漂过是什么意思**：`rules.c` 的 `SEA_EVENT_AT` 每隔一段掷一次海上小事件，`sea_route==1`（外海）出“DOLPHINS OFF THE BOW”，内航道出“A DINGHY CUT LOOSE”——一条系缆松脱的小艇漂过航道，属氛围事件，加 2 分并把 `sea_event_clock` 推后一段时间。
- **老船夫有了完整对话**：甲板上按 Z 不再是两句话，而是和站长同构的六页访谈（问候 → 旧船 → 选航道 → 目标鸟 → 出航诀窍 → 备航），第 3 页用 ←/→ 在两套答话间切换（顺带决定 `sea_route`：内航道看小艇、外海看海豚），第 6 页 `A SET SAIL  B STAY`；页脚右侧在海上显示 `ENTER SAILS`。
- **送礼**：第 6 页确认出航时若还没收过黄铜船铃，先跳“纪念卡”（`reward_return=2`），卡片关闭后 `sea_board()` 直接放你上船；礼物仍进 `KEEPSAKE CASE`（第 14 格，`BOATMAN'S BRASS BELL`）。
- **地图形象与头像统一**：`overworld_art.h` 新增 `map_boatman()`（12×16：蓝油布帽冠与宽檐、白八字胡、烟斗、板岩蓝外套），海图的人不再借用通用行人；头像仍是那张 16×16 风霜脸。
- **看海鸟的方向指引**：HUD 底栏改为 `BINOCULAR` + `←→ PAN`（删除 `TAB SCOPE`），并在手册第 5 页补一句“← / → SWINGS THE GLASS”。
- **删除望远镜切换**：`campaign.h` 的 `seawatch_input()` 去掉 `KEY_SELECT` 分支，`scope` 恒为 0，`campaign_test.h` 的两次 SELECT 断言改为 `CHECK(g.scope==0)`。
- **出海专属 BGM**：`scripts/compose_region_music.py` 新增 `seawatch.wav`（D 大调五声、低浪铺底、拨弦点水、长笛主旋律），`resources/music/seawatch.wav` 606816 帧；`kernel/main.c` 里 `sea=(map>=REGION_COUNT||phase==14u)` 时选第 5 轨，封面/About 仍固定第 0 轨。实测码头(14) 与甲板(海图) 都是 `track=5`。
- **修正**：`guide_local_id()` 原先对海图返回 0，导致访谈面板显示成 JIU；现在返回 `SEA_MAP` 的人（OLD FEN）。对话翻页改为每页整块重绘，避免上一页文字与新选项叠在一起。
"""
p.write_text(p.read_text(encoding="utf-8").rstrip("\n") + "\n" + note, encoding="utf-8")
print("round AA appended")
