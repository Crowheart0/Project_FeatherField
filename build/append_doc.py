from pathlib import Path

p = Path("docs/chat-log-20251201.md")
text = p.read_text(encoding="utf-8")
section = """
## 轮次 P · 屏闪治理与结局导流（九项）

- **路线册屏闪**：`game.c` 的 tick 分发新增 `else if(phase==ROUTES) route_update();`，只重画两行选项与详情面板，不再整屏 `redraw()`（`overworld_art.h:605` 的增量版本原先没被接上）。
- **成就提示屏闪**：`game.c:218 badge_banner()` 从“由顶部下滑、与 `caption_top()` 抢 y=98 同一条”改为固定条 `rect(0,16,240,13,INK)` + `rect(0,28,240,1,GOLD)`，写 `NEW BADGE` 与徽章名，不再与地图说明条交替。
- **对话翻页屏闪**：NPC 对话接 `guide_page_update()`（`guide_art.h:190`），只重画对话框面板。
- **图鉴鸟名着色**：`rules.c:12 rules_atlas_has()` 收紧为“只看 `atlas_seen` 图鉴字（0..31 号鸟），32 号以后才回落到省级记录”，本地 `region_seen` 的位不再直接算收录；配合 `game.c:215` 的 `?INK:GOLD`，即“已收录普通色、未收录金色”。
- **礼物界面翻页条**：`gift_details()` 的说明文字用 `notebook_lines_bounded(11,99,36,136,…)` 限高，圆点条固定在 `y=139..144`，与 `y=147` 起的 `notebook_footer` 不再重叠。
- **辽宁通关导流**：`rules.c` 的 FINALE 结束恢复为 `g->phase=SEA_PORT;g->map_book=0;g->region=0;`，通关动画后直接回到上海码头出海。
- **夜航海鸟**：`sea_pick()` 夜间权重改为以鹱类为主 `{37,36,37,38,37,30,37,31,37,32,37,33,37,34,37,35}`，生成间隔 `sea_day==3?240+(rand&127):55+(rand&63)`、首帧 180 tick。
- **出海倒计时与平视**：`sea_clock` 每 tick 自增（`rules.c:197`），HUD 的 `LEFT n S` 由 `SEA_SESSION_TICKS-sea_clock` 换算；左右平移仅在 `(sea_clock&3)==0` 时移动，并整帧重绘，不再出现残像/闪烁；鸟名气泡移到镜筒下方 `SEA_POPUP_Y=132`。
- **构建修复**：`.bss` 超限（`region 'EWRAM' overflowed by 5580 bytes`）由 `link.ld:4` `LENGTH = 288K` 与 `gba.h:10` `ewram[0x48000]` 同步扩容解决。
- **测试口径**：`campaign_test.h` 的海鸟段改用渲染同源判定 `sea_bird_visible()`，并在集齐用例前补 `region_seen[SEA_MAP]=511u`；`watch_render_test.c` 的镀金断言改为“未收录必须金色”。四件套全部通过。
"""
p.write_text(text.rstrip("\n") + "\n" + section, encoding="utf-8")
print("chat log appended:", len(section.splitlines()), "lines")
