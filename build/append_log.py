from pathlib import Path

path = Path("docs/chat-log-20251201.md")
text = path.read_text(encoding="utf-8")

section = """

## 轮次 O · 海面观鸟与地块身份（十项）

- **观鸟残影**：`src/game/seawatch_art.h` 删掉“只涂回旧鸟位置”的增量画法，改为整帧重绘（`sea_last_clock` 变化或换镜/平移才重绘），鸟飞过不再拖出像素尾巴。
- **圆窗裁切**：圆窗上缘改画整幅天光，下缘用 `sea_water()` 以海水底色做低频渐变向下延伸，窗子终于是一个完整的圆，不再只剩上半个。
- **望远镜左右**：新增 `int32_t sea_pan`，方向键左右平移 ±90（单筒 ±70），步长 4，海面与鸟一起移动。
- **底部压字**：HUD 改成绝对坐标 `Z MARK` / `BINOCULAR` / `TAB SCOPE` / `X END`，单筒显示 `MONOCULAR`，互不重叠。
- **海鸟形象（思考泡泡）**：`seawatch_art.h` 新增 `sea_thought()`——记录一只海鸟后，画面空白处出现一个思考泡泡，里面画着这只鸟的卡通形象，示意“记住了它长什么样”。
- **海浪声**：`scripts/field_sounds.py` 的 `SURF` 声部接入 `rules.c` 的 `SEAWATCH` 分支（每 256 帧一次），与海鸟哨声分开。
- **地图身份**：当前站两处关卡名用棕色 `RGB(19,11,6)`（副标题 `RGB(16,10,6)`）标出；南汇站名后的轮船符号改到与皇冠同一锚点（`route_ship(x+103,...)`）；区域名字条最右侧新增玩家头像 `route_face()`。
- **向导对话**：复核各站向导的问答，湖南站地点文案与本站对齐，第六回合的船员签名只在收到礼物之后出现。
- **辽宁通关动画**：`world_tick()` 现在在“最后一省已完成”时启动 `FINALE`（即使此前已封站），清完辽宁走到牌子也会播放完 260 帧庆祝动画，再按 A 出海落到南汇码头。
- **火尾绿鹛礼物**：打开 ABOUT 即进入 `REWARD_ANIM` 播放火尾绿鹛专属立绘（`myzornis_portrait()`），返回 About 后底部保留 `CROWPAW@2026` 署名与礼物记录，礼物册为 `/ 13`。
- **鸟种与地图绑定**：重写 `region_species()`，南汇保留“入门九鸟”，其余十一省各出本地鸟单（成本与时段不变），测试模式直奔黑龙江见到的是银雉、黑喉山雀、鸳鸯等，不再刷灰喜鹊、白头鹎。

**验证**：`game_rules_test`（含 `test_mode_entry`）、`field_flow_test`、`watch_render_test`、`field_activity_test` 宿主全绿；`scripts/build.py` 重建 ROM 通过；About 与路线册截图见 `build/romshots/`，海面整帧渲染截图见 `build/seashots/`。
"""

if "轮次 O" not in text:
    path.write_text(text.rstrip() + section, encoding="utf-8")
    print("appended 轮次 O")
else:
    print("already present")
