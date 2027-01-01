from pathlib import Path

p = Path("docs/chat-log-20251201.md")
note = """
## 轮次 AC · 猛禽入册与按省分布（第五项完成）

- **四种猛禽替换四个重复的旧种**（总数仍 39，`atlas_seen` 的 32 位掩码不用改）：`TREE SPARROW`→`BLACK KITE`（1/2/1）、`WHITE WAGTAIL`→`PEREGRINE FALCON`（3/7/0）、`YELLOW-BELLIED TIT`→`EURASIAN SPARROWHAWK`（2/4/1）、`LADY AMHERST PHEASANT`→`WHITE-TAILED EAGLE`（3/7/2）——cost/rarity/time 原样保留，测试里按槽位断言的费用曲线不受影响。
- **独立模板**：`bird_art.h` 新增 `is_raptor()` 与 `raptor_pixels()`，展翅姿态（三段阶梯式翼带、钩状黄喙、竖身、爪、扇尾），在 `bird_pixels()` 开头早退转调；`bird_styles` 里这四格换成黑鸢/游隼/雀鹰/白尾海雕的配色，白尾海雕的尾羽用浅色楔形。
- **按省分布**：`visits` 每个站点的九格去重——同一片湿地不会再出现同一种鸟占三格；`CRESTED MYNA` 只留在华东/华南/华中，`CHINESE BLACKBIRD` 与 `SPARROWHAWK` 沿海到东北，猛禽按真实省份铺开：上海/江苏有黑鸢与游隼，四川/云南有雀鹰与银鸡，黑龙江/吉林/辽宁有白尾海雕、丹顶鹤、黑嘴松鸡。
- **验证**：四件套宿主测试全绿（`game_rules_test`、`field_flow_test`、`watch_render_test` 1500 帧、`field_activity_test`），`build/feather.gba` 524288 B 重建完成；四种猛禽的贴图见 `build/badgeshots/raptors.png`。
"""
p.write_text(p.read_text(encoding="utf-8").rstrip("\n") + "\n" + note, encoding="utf-8")
print("round AC appended")
