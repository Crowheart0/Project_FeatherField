from pathlib import Path

note = """
## 轮次 T · 每次出海的一件小事（内航道的小艇 / 外海的海豚）

- **状态**：`src/game/rules.h` 的 `GameState` 增加 `sea_event`（0 无、3 小艇、4 海豚）与 `sea_event_clock`；同处枚举加 `SEA_EVENT_AT=420`、`SEA_EVENT_TICKS=240`（15 秒航程里第 7 秒出现，持续 4 秒）。
- **触发**：`src/game/rules.c` 的 SEAWATCH 分支在 `g->sea_clock++` 后判断 `!sea_event && sea_clock==SEA_EVENT_AT`，按 `sea_route` 选事件：内航道出小艇并 `score += 2`，外海出海豚并 `score += 3`，海豚还会把下一次出鸟的间隔缩短 24 tick；每次换日（`sea_finish_session`）重置这两个字段。
- **画面**：`src/game/seawatch_art.h` 新增 `sea_event_live()`、`sea_event_art()`、`sea_event_line()`——小艇用 14×7 的字符掩码按 2px 一块画在镜筒内水面（船体、舷边、桅杆、系绳），海豚画三道 6×3 的背弧加水面反光与尾迹；说明文字走 `text_center(124,…)`，分别是 `A DINGHY CUT LOOSE` 与 `DOLPHINS OFF THE BOW`，只在事件窗口内出现。
- **验证**：`build/render_events.py` 用宿主预览器分别注入 `sea_event=3/4` 渲染 `build/evshots-dinghy/`、`build/evshots-dolphins/`，拼图 `build/event-zoom.png`（3x 放大）；四件套 PASS；`build/feather.gba` 重建 524,288 B。
"""
q = Path("docs/chat-log-20251201.md")
q.write_text(q.read_text(encoding="utf-8").rstrip("\n") + "\n" + note, encoding="utf-8")
print("docs appended")
