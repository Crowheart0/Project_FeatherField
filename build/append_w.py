from pathlib import Path

note = """
## 轮次 W · 打盹、音效与 OPEN SEA 的船夫（七项）

- **打盹条纹**：`src/game/game.c:141 field_idle()` 的 doze 分支原为 `py=14+(y*3)/2+…`，27 行源图按 3/2 步进会跳行，鸟身上出现一条条镂空横纹；改为 `py=4+(y*2)/3+lift+((beat>>1)&1u)`（`floor(2y/3)` 从不跳行），打盹的鸟仍被压扁、仍有一格呼吸，但每行都画到了。
- **音效不响**：`src/kernel/drivers.c:90 audio_fx()` 的守卫含 `!playing`，音乐一关音效全哑；改成只看 `effects_enabled`，音乐与音效彻底解耦。QEMU 实跑 `probe_npc.py` 时串口 `effects=` 由 0 涨到 21（含首次搭话的 `FX_GIFT` 铃音），确认徽章/礼物音效真的在响。
- **徽章横幅底色**：`src/game/game.c:218 badge_banner()` 由 `INK` 底 + 金字改为 `GOLD` 底 + `INK` 字（`rect(0,16,240,13,GOLD)`、分隔线 `INK`），黄底绿字的关系反过来，白字变深字更清楚。
- **收藏计数出框**：暂停菜单 KEEPSAKES 行右端由 x=232 收到 226，`3/14` 完整落在 216 宽的选项条内（`build/pause-zoom2.png`）。
- **地图音乐与循环**：`src/kernel/main.c` 的 `sync_map_music()` 原来用 `map/3` 取轨，第 0 轨是主界面主题（`TRACKS[0]='nature-loop.wav'`），于是所有地图都错位一档；改为 `1u+map/3u`（海图与奖励图用第 4 轨 `homeward`），并保留 `bonus` 覆盖；`audio_pump()` 的回绕条件由 `==` 改 `>=`，音乐到结尾必定回到开头循环。
- **暂停菜单开关**：`GameState` 新增 `audio_off`（bit0 音乐、bit1 音效），暂停菜单扩成八行（RESUME / SAVE / LOAD / OUTFIT / KEEPSAKES / MUSIC / SOUND / QUIT），行高 14、条高 13；A 键切换，右侧显示 `ON`（绿）/`OFF`（灰）；内核 `sync_audio_switches()` 对比前后值调 `audio_toggle()` / `audio_fx_toggle()`。测试里“按五次下键到 QUIT”同步改成七次。
- **OPEN SEA 的 NPC**：根因是 `guide_art.h` 的 `guide_local_id()` 把 `SEA_MAP(12)` 夹回 0，于是甲板上永远播 JIU 的六步问答。改为：`guide_screen()` 在海图上跳过 `guide_dialog_panel()`，由 `map_caption()` 画船夫自己的两行话（`trail_guides[12]` 的 `WHICH WATER TONIGHT BIRDER` / `LEFT-RIGHT PICKS THE RUN.`）＋当前水道＋`A START RUN  B LEAVE`；`guide_rules.h` 的海图分支里左右键换水道、A/START 直接 `reset_trip+start_trip` 上船开观鸟、B 回码头。QEMU 实机截图确认头像、名字 `OLD FEN BOATMAN`、台词与页脚全部正确（`build/romshots/probe-deck-talk.png`、`probe-deck-run.png`）。
"""
p = Path("docs/chat-log-20251201.md")
p.write_text(p.read_text(encoding="utf-8").rstrip("\n") + "\n" + note, encoding="utf-8")
print("docs 轮次 W")
