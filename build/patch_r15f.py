from pathlib import Path

p = Path("src/game/guide_art.h")
t = p.read_text(encoding="utf-8")
old = '''        text(24,129,"OLD FEN: \\"THE TIDE IS WITH YOU.\\"",GOLD,1);
        text(24,136,"A SET SAIL",PAPER,1);'''
new = '''        text(24,129,"OLD FEN: THE TIDE IS WITH YOU.",GOLD,1);'''
assert old in t
p.write_text(t.replace(old, new, 1), encoding="utf-8")

note = """
## 轮次 R · 码头的船夫（新增人物与礼物）

- **新人物 OLD FEN**：`guide_art.h` 新增 `wharf_boatman(x,y)`（油布雨衣 + 防水帽 + 风霜脸），画在码头页脚 `(92,144)`，旁边署名 `OLD FEN  WHARF BOAT`；码头标题与码头行继续跟随出发站（`LIAONING WHARF` / `NANHUI DOCK`）。
- **新台词**：船夫的话直接出现在登记簿底部——队伍齐备时 `OLD FEN: THE TIDE IS WITH YOU.`，不再借用南汇向导“看欧亚鸲”的那两句话。
- **新礼物**：`rules.h` 的 `GameState` 增加 `sea_gift`；`reward.h` 的礼物槽扩到 14（`REGION_COUNT+1` 为船夫的黄铜船铃，`gift_owned/gift_slot_count/gift_next` 与 `reward_gift_name/note` 同步）；礼物名 `BOATMAN'S BRASS BELL`，来源 `FROM OLD FEN / WHARF BOAT`，说明是“每次出海响一声的甲板钟”。
- **获得方式**：`guide_rules.h` 的 `sea_port_input()` 在第一次成功出海时 `if(!g->sea_gift) g->sea_gift=1;`，即他放行时把铃交给你。
- **礼物界面**：`gift_art.h` 新增 `gift_bell()` 图标，`gift_details()` 支持第 14 槽（`/ 14`、圆点条 14 个、`id==REGION_COUNT` 仍是火尾绿鹛、`REGION_COUNT+1` 是船铃）。
"""
q = Path("docs/chat-log-20251201.md")
q.write_text(q.read_text(encoding="utf-8").rstrip("\n") + "\n" + note, encoding="utf-8")
print("single line + docs ok")
