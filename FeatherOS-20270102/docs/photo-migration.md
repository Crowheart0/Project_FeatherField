# 跨卡带摄影档迁移

## 游玩与保护进度

1. 关闭使用旧盘的 QEMU，保留配套旧 ROM、内核和整份 128 MiB 存档。复制到一个全新路径，用新版 `/usr/bin/python3 scripts/run.py --ram <副本路径>` 打开。一个文件有四个槽，重新编译后先查卡带摘要。
2. 进入 LOAD GAME。标有 IMPORT OLD JOURNAL 的槽按 A 查看说明，再按 A 确认。B 取消。已知旧版导入后回到地图，立即打开图鉴核对收藏，再用 Esc 在空槽另存，重启后检查新槽。没有空槽时先保留原件，不能把覆盖确认当作迁移的必要步骤。
3. F5/F9 属于当次虚拟机快照。跨 ROM 只导入收藏和可核实的长期进度，不接着执行旧指令，不恢复旧存档时正在进行的拍摄或海上航段。不识别的卡带显示 OTHER VERSION。损坏的槽不应覆盖。

## 识别范围

同版 v3 的直接恢复路径保持原有的卡带指纹、镜像长度、空 ROM 指针和完整性检查。摄影版之前的两种 v2 与六种旧 v3 仍按旧规则处理。没有评分的旧照片保留原记录，不凭空生成新分数。下表列出可跨版导入的七张摄影卡带。以卡带内容判断版本，内核单独更新不改变存档中的卡带标识。

| 版本 | 原始 ROM 指纹 | 旧版卡带 SHA-256 |
|---|---|---|
| 迁移版及只改内核版 | bfc79ff6 | `daacdcc1ee93cb49a1fee6c4de38a64f5f0da4bbefdff8e14ed8179a4e5cb90e` |
| 上次综合修复版 | 96f2fb7b | `9f7d66c3a8a231d64a897bdb7a8e31693a2056ff065845740b38b3fb33da21da` |
| 上一版新机复验卡带 | 14b6674c | `755d8239f513a8ae52bdeda753385b9744536492c48d64a821ea749c8c79518b` |
| 海面修复对照版 | 5451f913 | `592f06cef11025885c6b2289546b46b258ebe1b31c1ee24b7989bbeb2d82c778` |
| 同行与秘境 | 135fe0e8 | `b32dfbc6fda7782463853b744caa2088df1b01f5ef15f8799cfc4402dd2ec5f3` |
| 稳定性升级 | f3e3fcac | `7147ba351ca55aa35762836a712db764dc82958579cbeee585823173419feca9` |
| 课程终验 | 03e46b40 | `db4570b8bf589cf9702086cbbb731566bd80c8cb7e63dc5c76a9e00b9f7989a9` |

前四版源结构为 3,548 字节。后三版与本版同为 3,584 字节，旧版海照偏移均为 `0x17f64`。后三版保留委托选择、待交、已交和观察点。旅行中临时优惠和菜单状态不跨版复制。使用 seed 和 import 命令时分别加 `--old-version stories`、`--old-version stability`、`--old-version course`。稳定性升级和课程终验版海照允许高 19 位曝光编号，之前的摄影版高 19 位必须为零。各版目标下标取第 10–12 位，只允许 0 到 5。旧照片经多次迁移后曝光编号仍可为零。

`src/kernel/journal_import.h` 先识别旧槽并校验，`src/kernel/photo_journal.h` 负责摄影数据范围校验和选择性复制。本版游戏状态占 3,584 字节，末尾 36 字节为新增进度和界面字段。海面照片缓冲的目标偏移是 0x17f64，旧档不会把旧状态之后的数据当作新进度。前四版镜像内 Gba 长 492,656 字节，EWRAM 从偏移 112 开始，游戏状态占 3,548 字节。照片区包括 39×4 个按行为保存的最佳记录、首拍信息、最近、置顶和首张。海图另存于 EWRAM 偏移 `0x17f48`，12 份 RGB555 共 55,296 字节。新目标由 `scripts/build.py` 调用 `arm-none-eabi-nm` 确定，布局或大小异常时停止构建。不会将旧 PC、栈、按键、帧序号及渲染缓存当作进度导入。

存档原有 32 位指纹用于识别受支持格式和检测意外损坏，不能证明文件来源可信。不要将外来的不明存档当成本人备份。将来增加新版本前需核对旧 ELF、完整 ROM 摘要、行为字段与海图地址，再增加兼容性对照。

## 迁移前核对一份已关闭的旧摄影盘

以下只读命令支持表中七个旧摄影版及已登记的当前发行版。当前发行版的卡带 SHA-256 和 32 位标识登记在 `scripts/qa/check_photo_backup.py` 的 `CURRENT_ROM`。盘路径取关闭后的副本，卡带路径取写入该槽时的文件，槽号从 1 开始。工具不会把校验通过当成来源可信的证明。

~~~bash
/usr/bin/python3 -B scripts/qa/check_photo_backup.py --ram "$COPY" --rom "$OLD/build/feather.gba" --slot 1
~~~

脚本只读盘，比较整张源卡带的 SHA-256、该槽标识、镜像长度和校验值，并检查有分数的最近、首张与置顶照片是否对应已记录的物种、行为与最佳分。旧相册没有评分可以保留。遇到不符请保留所有版本并核对备份，不要自行改标头。旧 v3 的镜像校验不覆盖标头，内核单靠槽内数据无法证实提供者身份。该工具也不能验证每一个像素的出处。

## 课程终验版升级复验

在新版工程根目录运行。请将 `OLD` 设为课程终验版完整工程的绝对路径。两个工程都需要具备有效的 `build/inputs.json` 和 `build/game.elf`。专用复验会核对旧卡带及配套内核 `e09e03707fa5af4ae3179d28f46d24bcab80f28e58dba071510d6348c7d7b70c`，并调用旧工程的测试驱动，请仅使用自己的可信归档。需要 Linux、ARM 工具链、系统 Python、Pillow 和 QEMU ARM。临时目录位于两个工程外。

```bash
T=$(mktemp -d)
/usr/bin/python3 -B scripts/qa/course_import.py --old "$OLD" --out "$T/course"
```

1. 两个旧测试盘分别经陆地和海上拍摄、置顶、另存与冷读。海上使用内建的测试航行入口。新版仅使用盘副本，经菜单确认导入、另存空槽、重启。核对 39 种鸟的行为记录、五项分数、五种回看画面的照片区域、十二张海面缓存和旧槽内容。另用宿主工具只读检查两份原槽及两份新槽。
2. 曝光边界检查从课程终验版实拍产生的第一槽取样，在全新的临时盘上构造八例，包括最大曝光编号、零编号和目标下标 6、7。核对只读工具与 QEMU 中的槽位状态、F5/F9 恢复及四槽不变。该组是有意变更测试数据的边界检查，单独计数。
3. 再用旧版按键流程生成上海待交与已交两槽。新版读取副本后另存第三、四槽，重启核对两种委托进度、观察点及临时通行权已经清零。整个过程串行进行，结果见 `$T/course/summary.json` 和分组目录。只在所有步骤结束后写入 PASS。生成的 RAM 盘只用于复验，不放入提交包。

单独复查曝光边界时，使用 `/usr/bin/python3 -B scripts/qa/exposure_import.py --course "$T/course/seeds/sea/original.ram" "$T/exposure"`。也可在末尾的输出目录之前按顺序传入稳定性版、同行版各自实拍的 `sea/original.ram`，同时核对三张卡带的 24 例。不要以修改卡带标头的方式代替旧版实拍。

## 其他版本独立复验

当前目录为已构建新版。将 OLD 设为已构建的迁移版绝对路径，旧卡带需与首行摘要相同。各脚本都要求新的输出目录。运行时需要系统 Python、ARM 工具链、Pillow 以及 QEMU ARM，保留 Python 断言。临时盘仅用于本次操作，不要加入提交包。

```bash
NEW="$PWD"
T=$(mktemp -d)
export PYTHONDONTWRITEBYTECODE=1
QA="$NEW/scripts/qa"
/usr/bin/python3 "$QA/photo_save_roundtrip.py" seed --project "$OLD" --out "$T/seeds"
/usr/bin/python3 "$QA/photo_save_roundtrip.py" import --project "$NEW" --source "$T/seeds" --out "$T/import"
/usr/bin/python3 "$QA/photo_multisea.py" seed --project "$OLD" --out "$T/multi-seed"
/usr/bin/python3 "$QA/photo_multisea.py" import --project "$NEW" --source "$T/multi-seed" --out "$T/multi-import"
/usr/bin/python3 "$QA/photo_import_boundaries.py" --project "$NEW" --seed "$T/seeds/land/original.ram" --out "$T/boundaries"
/usr/bin/python3 "$QA/verify_labels.py" "$OLD" "$NEW" --challenge
/usr/bin/python3 "$QA/photo_chain.py" --old "$OLD" --project "$NEW" --out "$T/chain"
```

复验上次综合修复版或海面修复对照版时，给单张测试 seed 和 import 两条命令同时加上 `--old-version integrated` 或 `--old-version game-next`。每版设定对应的 OLD 和新建的 T。多张、边界和旧相册接续检查使用表中第一版。旧相册检查以 CAM-09 的历史布局样本开始，第二槽和第三槽由两个实际运行的内核分别写入，最后关闭再启动。

对上一版 14b6674c 实拍盘，单独执行上面的两条 photo_save_roundtrip.py 命令，在两条命令末尾都加上 `--old-version release`。其他基准样本保持原命令。

首轮在旧版实拍并冷读。导入后分别比较行为、五项评分、首拍信息、海面缓冲和照片区域的像素。检查导入本身不写原槽，另存第二槽后第一、三、四槽和 v2 区域不变，冷启动第二槽再核对。多张海图要求首张、最近、置顶三者彼此可区分。边界测试包含 20 例，涵盖版本、长度、校验、指针、取消、场景背景索引、评分与坏槽拒读，含两个版本标头的分派测试，标头样例不能替代各版实际游玩产生的存档。补充检查独立计数，不修改统一 299 项的预期。
