from pathlib import Path

p = Path("docs/chat-log-20251201.md")
note = """
## 轮次 AB · 徽章音、海面事件与两轮后的船铃

- **徽章没有声音**：`sound_event` 每帧都会被 `rules_after_input()` 的默认 cue 重写，`badge_banner_set()` 写进去的 `FX_BADGE` 常常在同一帧被覆盖。现在 `GameState` 增加 `badge_ping/gift_ping`，`badge_banner_set()` 与两轮结束时的船铃各自 `++`；`kernel/main.c` 在 `sync_map_music()` 里比对这两个计数，变化时直接 `audio_fx(FX_BADGE)` / `audio_fx(FX_GIFT)`，不再依赖事件通道。
- **海面氛围事件进水里**：`seawatch_art.h` 新增 `sea_event_at()`，事件画在“水”这一层（`sea_world()` 里先查事件像素），用 `sea_event_clock - SEA_EVENT_TICKS` 算年龄：小艇从 `x=150` 每两帧左移一像素漂过航道，海豚三条由左向右破水；不再跟着镜筒走。`SEA_EVENT_TICKS` 从 240 改成 180（正好 3 秒），文字也只留这 3 秒。水天缓存把 `sea_event` 纳入 key，事件期间每帧重建，避免小艇“卡”在缓存里。
- **取消平移音效**：删掉 `seawatch` 里每四秒一次的 `FX_SURF` 浪声脉冲，平移时不再有声音（事件本身仍保留一次浪声提示）。
- **两轮之后才送船铃**：`sea_finish_session()` 在 `sea_day>=3`（即完成两趟）时置 `sea_gift=1` 并 `gift_ping++`；`campaign.h` 原先“一上海图就送”的逻辑改成同样的 `sea_day>=3` 条件，`guide_rules.h` 第 6 页的送礼也加了同一门槛。之前是第一次登船就悄悄送掉了，所以“跑完两轮”时反而没有礼物卡片。
- **物种与猛禽**：本轮未改动。`SPECIES_COUNT=39` 与 `atlas_seen`（uint32）绑定，新增鸟种会让 `1u<<id` 溢出，需要同时把图鉴掩码扩成 64 位、改 `bird_styles/activity/visits` 与全部测试口径；计划下一轮按“真实分布重排 + 用 4 只猛禽替换掉分布不合的鸟 + 新增猛禽画风”一次性落地。
"""
p.write_text(p.read_text(encoding="utf-8").rstrip("\n") + "\n" + note, encoding="utf-8")
print("round AB appended")
