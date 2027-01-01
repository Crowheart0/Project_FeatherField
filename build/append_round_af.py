from pathlib import Path

note = """
## 轮次 AF · 十四项优化与 180 项全量测试

- **范围**：按用户要求跳过第 5 条（demo 增量复用/录制），优化其余 14 条；随后逐条跑完 180 项统一入口测试、宿主单元测试、四个渲染回归和打包复现校验。
- **测试入口优化**：`scripts/test.py` 将 131 项内核自测与 `BOOT-01` 合并到同一次内核启动，按组并发执行（默认 2 jobs，可用 `--jobs 1..4` 调整），结束后 `prune_runs` 只保留最近 3 份 run 目录并清掉旧 `case-*` 临时目录；单项 `--case` 仍独立启动 QEMU。
- **构建与打包**：`scripts/check_species.py` 接入 `scripts/build.py`，对照 `docs/province-bird-catalog.json` 校验 39 种鸟、13 个地区、每个陆地栖息地成本 1/2/3、无省内重复并可达；`scripts/package.py --strict` 在身份占位或缺少 demo 时拒绝打正式包；`scripts/check_reproduction.py` 增加归档新鲜度校验与文档用例列表/数量校验。
- **主循环与音乐**：`src/kernel/main.c` 的 `sync_map_music()` 缓存 `map/bonus/phase`，仅在变化时重选曲；`sync_audio_switches()` 仅在 `audio_off` 变化时切换音乐/音效；`drain_sound_queue()` 处理 4 槽音效队列；`serve_save_request()` 校验槽位与指令，加载和复位时清空音效队列并让音乐缓存失效；HUD 只在诊断模式（F10）更新计数器，不再每秒重绘。
- **音频与体积**：`scripts/generate_resources.py` 将音乐 PCM 从 16-bit 降为 signed 8-bit（3,359,979 字节），`drivers.c` 新增 `fx_sample()` 按字节拼 16-bit 采样，避免奇数地址的 `LDRSH` 触发数据中止；`audio_fx` 改为 4 深度队列并让 `FX_GIFT`/`FX_BADGE` 优先，`audio_pump` 按单字节步进。`kernel.elf` 从约 7.6 MB 降到 4,273,928 字节（text 100,104 / data 4,092,231 / bss 4,016,500）。
- **规则与渲染**：`rules.h/rules.c` 统一 `atlas_seen/atlas_high` 双位图并由 `rules_atlas_has` 判定；新增 `sound_queue[4]` 并让礼物、徽章、成就等音效排队而不覆盖；`guide_rules.h` 暂停菜单切换选项后保留原行，`overworld_art.h` 的 `map_people` 增加 `map_people_key/valid` 与补丁碰撞检测，只在变化时重画人物；`src/game/link.ld` 原有 `.data` 断言继续保留（内核自身在 RAM 中运行，合法静态仍可在 `.data`）。
- **测试中发现并修复**：8-bit PCM 使 `effects.pcm` 起始地址为奇数，原 `const int16_t[]` 直接读取导致 DFAR=0x3dd83f 的奇数地址 Data Abort，表现为按键后内核重启；改为 `const unsigned char[]` 加 `fx_sample()` 字节组装后恢复。
- **验证结果**：`python3 scripts/test.py` → **180/180 PASS, 0 FAIL**（2026-12-20T14:50:05Z 记录；kernel SHA-256 `f7bef243…54e04`，game SHA-256 `e2a32fdc…8be52`）。宿主测试：`core-test` 54 项全过，`game_rules_test`、`ecology_test`、`sea_rules_test`、`sea_render_test`、`ui_pages_render_test`、`watch_render_test`、`exit_prompt_test`、`field_flow_test`、`field_activity_test` 全过（渲染测试分别为 169/1636/1500 帧比较、0 失败）。
- **文档与交付**：`docs/test-cases.md`、`README.md`、`report.md` 的用例数量统一为 180；重新打包 `dist/524030910003_王练文_Project.zip`（`--strict --include-video`）并运行 `scripts/check_reproduction.py` 完成干净目录重建 + 180 项 + mGBA + 字节一致性校验。
"""
p = Path('docs/chat-log-20251201.md')
text = p.read_text(encoding='utf-8').rstrip('\n') + '\n' + note
p.write_text(text, encoding='utf-8')
print('round AF appended')
