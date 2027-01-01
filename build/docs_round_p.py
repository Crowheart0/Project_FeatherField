from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
log = ROOT / 'docs' / 'chat-log-20251201.md'
text = log.read_text(encoding='utf-8')

section = """
## 轮次 P · 海上故障、礼物节奏与找鸟教学（五项）

1. **送礼界面改为手动退出**：`src/game/reward.h` 的 `reward_tick()` 不再倒数结束——卡片只把「落定」动画放完（`focus_ticks` 归零）就停住，只有按键才离开；`src/game/gift_art.h` 底栏改为 `A / B CLOSE`、`TAKE YOUR TIME`。`tests/gift_test.h`、`tests/campaign_test.h` 里四处「84 tick 后自动回地图」的断言改成「仍在 REWARD_ANIM，按键后回地图」。
2. **成就横幅不再闪**：`src/game/game.c` 的 `badge_banner()` 原本是盖在底部说明条上的金条（会跟 `field_caption()` 抢同一块像素，看起来像往下掉），现在改成地图标题下方的固定横条（`y=16`，`INK` 底＋`GOLD` 细线），`NEW BADGE` 金色小字加徽章名，`badge_banner_step()` 先画说明条再补横幅，重绘顺序固定，不再闪。
3. **找鸟教学改成一句玩法**：`pan_caption()` 去掉了活动提示与「FAMILIAR PERCH」长句，只留 `FIND THE BIRD`、`ARROWS MOVE - FIND THE BIRD` 和绿色/灰色的现场提示；底栏按鸟种显示 `ARROWS FIND  A WATCH  ENTER BURST` 或 `ARROWS FIND   A WATCH   B BACK`。
4. **找鸟时鸟会自己动**：`src/game/rules.c` 的 PAN 分支每 6 tick 用现有 LCG 给 `bird_x/bird_y` 加 ±3 的漂移，并夹在生成范围（x −60..60、y −20..20）内，鸟在镜里会小步跳换位置。
5. **出海界面顶部红色 `VM FAULT` 修复（根因）**：`src/game/seawatch_art.h` 的 `static unsigned sea_last_clock=~0u;` 带初值，会进 `.data`；而 `src/game/link.ld` 没有 `.data` 输出段，ld 把孤立的 `.data` 就近塞进 ROM，于是 `sea_last_clock=clock` 变成「写 ROM」，`src/gba/bus.c:13` 的 `region()` 直接 `fault=1`，内核 `src/kernel/main.c:125` 打印 `FAULT code=1 pc=08012158 op=e5836000` 并在画面顶部叠红字。
   - 复现：`scripts/check_voyage.py` 的航线（`travel(0)` → `walk right 3 / up 2 / right 4 / up 1` → `z` 到码头 → `z` 出海 → `z` 开场 → `ret` 看海）写成 `build/probe_sea3.py`，一次命中 `phase=15`。
   - 修复：静态量去掉初值、改用 `.bss` 零值＋`sea_painted` 首帧标志；`link.ld` 增加 `.data > EWRAM` 与 `ASSERT(SIZEOF(.data) == 0)`，以后谁再写带初值的静态量会直接编译失败。
   - 同时把整屏清屏从「每帧重绘」里拆出去：`seawatch_paint(int full)` 只在换页时清屏，逐帧只重画镜筒方块与两条 HUD 栏，海面观鸟不再出现半帧空白/闪烁。

验证：宿主 `game_rules_test`、`field_flow_test`、`watch_render_test`、`field_activity_test` 全绿；`build/feather.gba` 重建后按上述航线实跑，`STAT … fault=0 phase=15` 持续前进，屏幕上不再出现红字。
"""

if '## 轮次 P' not in text:
    text = text.rstrip('\n') + '\n' + section
    log.write_text(text, encoding='utf-8')
    print('chat-log updated')
else:
    print('already present')

readme = ROOT / 'README.md'
r = readme.read_text(encoding='utf-8')
old = '- 礼物/成就：八省通关后回向导处领取礼物；礼物与徽章在 `KEEPSAKE CASE` 里翻看。'
new = '- 礼物/成就：八省通关后回向导处领取礼物；卡片落定后按键才关闭（不再自动跳走）；礼物与徽章在 `KEEPSAKE CASE` 里翻看。'
if old in r:
    readme.write_text(r.replace(old, new, 1), encoding='utf-8')
    print('README updated')
else:
    print('README anchor missing')

guide = ROOT / 'docs' / 'play-guide.md'
g = guide.read_text(encoding='utf-8')
oldg = '  - 找鸟：方向键移动视野找到鸟'
newg = '  - 找鸟：方向键移动视野找鸟（鸟会自己小步挪位置），底栏提示 `ARROWS FIND  A WATCH`'
if oldg in g:
    guide.write_text(g.replace(oldg, newg, 1), encoding='utf-8')
    print('play-guide updated')
else:
    print('play-guide anchor missing')
