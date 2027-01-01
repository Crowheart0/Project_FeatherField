from pathlib import Path

p = Path("docs/chat-log-20251201.md")
note = """
## 轮次 Y · 界面口径再对齐（七项）

- **菜单头像**：路线册右侧“当前区域”标记改 `route_face()` 读玩家服装（`hat`/`coat`/`hair`/`gender`），帽子、脸、头发、辫子/发髻都随衣橱变化，不再是固定的通用脸。
- **计数对齐**：暂停菜单的 `n/14` 与下面两行 `ON/OFF` 统一右对齐到 `x=226`（原 `n/14` 顶到 `x=232`）。
- **About 切歌修复**：`src/kernel/main.c` 的 `sync_map_music()` 增加相位判断——`phase==0`（封面）与 `phase==17`（About）固定 0 号曲；`phase==18/19`（纪念卡/礼物页）干脆不重选曲，只发音效；bonus 曲覆盖也只在主曲非 0 时生效。原来每次进 About 都被重算成 `track=1`，现在是 0 号曲一路不断。
- **礼物音效**：`src/game/rules.c` 的 `rules_after_input()` 在 `handle_input()` 后再判 `phase==REWARD_ANIM` 直接返回 1，不再让默认的 `FX_PAGE` 盖掉 `handle_input()` 刚写入的 `FX_GIFT`；QEMU 实测 `effects` 计数 3→4→10 递增，铃音落在纪念卡那一帧。
- **箭头字形**：`src/game/font.h` 新增 ↑↓←→ 四个 5×7 字形，占用控制码 `\\x18..\\x1B`，`game.c` 的 `text()` 负责映射；由此提供 `GLYPH_UD`/`GLYPH_LR` 两个字符串宏。礼物页、观鸟仓、衣橱、暂停、教程、封面、About、Framing 的所有 `ARROWS ...` 文案全部换成箭头，`grep ARROWS` 已无用户可见文案。
- **封面按键提示**：实际按键是 A/Z 确认、↑↓ 选择、R 读档，页脚改为 `↑↓ PICK   A GO   R LOAD`（旧文案 `Z GO` 与实际不符）。
- **教程退出**：地图界面 ENTER 进入的《BIRDER'S HANDBOOK》新增退出——第 1 页 `B / ENTER` 直接回地图，其余页 `ENTER SKIP`；页脚改 `A NEXT PAGE` / `B / ENTER LEAVE`。QEMU 实测 `phase 12 → B → 7`。
- **验证**：QEMU 探针跑通 `cover 0 → 纪念卡 18（track=0）→ About 17（track=0）→ 封面 0 → 衣橱 11 → 手册 12 → B → 地图 7`，`faults: []`，`effects` 从 0 递增到 10；截图见 `build/round-y-sheet.png`。
"""
p.write_text(p.read_text(encoding="utf-8").rstrip("\n") + "\n" + note, encoding="utf-8")
print("round Y appended")
