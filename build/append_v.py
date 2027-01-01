from pathlib import Path

note = """
## 轮次 V · 礼物与成就各有一声，收藏数量对齐

- **两个音色**：`src/game/field_sound.h` 的 `enum FieldSound` 在 `FX_SURF` 之后新增 `FX_GIFT`（`FX_COUNT` 随之加一）；`scripts/field_sounds.py` 增加 `"GIFT"` 一档——三声玻璃质感的上行音（1320 / 1760 / 2640 Hz，尾音 0.34 秒）+ 一点高频碎响，和成就那组“咔哒 + 四个方波上行音（659/831/988/1318）”音色完全不同。生成物 `build/effects_bank.h` 的 `fx_offsets` 由 19 项变为 20 项（末项 103,976），说明采样库确实重建了。
- **礼物触发点**：向导告别礼（`guide_rules.h` 的 `sound(g,FX_GIFT)`，原来是 `FX_BADGE`）、封面 About 里的火尾绿鹛（`campaign.h` 打开礼物卡时）、船夫的黄铜船铃（`campaign.h` 首次搭话给铃时）。
- **成就触发点**：`rules.c` 的 `badge_banner_set()` 末尾统一发一次 `FX_BADGE`，于是所有“新徽章”路径（省级通关、图鉴集齐、海面记录、快门金标等）都有同一段成就音，不再依赖某个具体动作顺手带的音。
- **收藏数量**：`guide_art.h` 的暂停菜单 KEEPSAKES 行原来写成 `rules_count(reward_flags & ((1u<<REGION_COUNT)-1))` + 硬编码 `"/12"`，只数 12 个省礼，封面礼物与船铃都不算，所以拿了火尾绿鹛仍显示 0/12。现在改为 `gift_slot_count(&game_state)` 与 `REGION_COUNT+2`（=14），并按位数右对齐到 `x=232`；预览截图显示 `3/14`。
- **验证**：四件套 PASS（`rules=0 flow=0 watch=0 activity=0`）；`build/pause-zoom.png` 是暂停菜单 3 倍放大图；ROM 重建。
"""
q = Path("docs/chat-log-20251201.md")
q.write_text(q.read_text(encoding="utf-8").rstrip("\n") + "\n" + note, encoding="utf-8")
print("docs appended")
