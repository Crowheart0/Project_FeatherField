from pathlib import Path

note = """
## 轮次 X · OLD FEN 的专属头像与表情

- **头像换人**：`src/game/overworld_art.h` 的 `map_portrait()` 原来给十二位站长共用一张 16×16 脸，海图直接落到 `default` 分支（`trim` 色围巾 + `color[2]` 头发），看着是个年轻人。现在 `map_portrait()` 开头 `if(id==SEA_MAP){ boatman_portrait(x,y,boatman_expression()); return; }`，船夫有了自己的像素：油布渔夫帽（帽冠 + 宽檐 + 檐下阴影 + 帽带）、晒成棕褐的风霜脸、耳廓、鼻影、盐白八字胡 + 下巴胡 + 络腮、深色油布衣领。
- **三套表情**：`boatman_portrait()` 内置 `quiet / warm / keen` 三张 16×16 网格，靠 `boatman_expression()` 选择——`phase==NPC_DIALOG && map_book==SEA_MAP` 时按 `sea_route` 取 `1`（warm，抿嘴浅笑、眉毛上扬、眼角有笑纹）或 `2`（keen，眉毛压低、眼睛眯成一条、嘴线更窄），其余场合 `0`（quiet，平眉、平嘴）。三张图共用调色板 `{0,RGB(5,8,9),RGB(24,19,14),RGB(18,13,10),RGB(24,25,24),RGB(15,17,16),RGB(9,14,19)}`（墨、肤色、阴影、盐白、须影、油布），仍是 `map_sprite(...,16,color,2,0)` 的 2× 绘制，所以和原头像同一尺寸、同一框位（36×33 的框、贴 `x+3,y+1`）。
- **验证**：宿主渲染 `build/prev_faces.exe`（`#include "game.c"` 的独立小程序）把三种表情并排画进 `build/badgeshots/faces.ppm`；实机用 `build/probe_npc.py` 在 QEMU 里走上甲板搭话，截图 `probe-deck-talk.ppm`（warm）与 `probe-deck-keen.ppm`（按左键改成 OPEN WATER 后的 keen），两张对比可见眉眼与嘴形的差异，`region=12 phase=8` 且无 FAULT。
- **回归**：`game_rules_test`、`field_flow_test` 全绿；ROM 重新构建为 `build/feather.gba`（524288 字节）。
"""
p = Path("docs/chat-log-20251201.md")
p.write_text(p.read_text(encoding="utf-8").rstrip("\n") + "\n" + note, encoding="utf-8")
print("docs 轮次 X")
