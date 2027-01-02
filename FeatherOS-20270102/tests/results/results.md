# Feather Field 实测记录

245/245 PASS, 0 FAIL

2027-01-02T12:20:53.057256+00:00 · QEMU emulator version 10.2.1 (Debian 1:10.2.1+ds-1ubuntu3)

内核 SHA-256 `aa81c4128c31f27261b96f825e3d2343a44b139b412a1bc20243c1c3666ca5f7`

游戏 SHA-256 `c229610090c15431686a9af6342140ba63cbaf9b5e53109e338c58059773405a`

开机断言在自制内核执行。操作场景用 QMP 发送键盘事件，并读取串口、屏幕、设备录音或客体状态。每项原始数据见证据目录，完整观测值见 results.json。

| 编号 | 结果 | 目的与步骤 | 预期 | 实际 | 单独运行 | 证据 |
|---|---|---|---|---|---|---|
| CPU-01 | PASS | 运行手写 MOV、ADD | 寄存器为 42、43 | TEST CPU-01 PASS | `python3 scripts/test.py --case CPU-01` | [日志](run-20270102-122053-102419/boot/) |
| CPU-02 | PASS | CMP 后条件 MOV | 只执行 EQ 分支 | TEST CPU-02 PASS | `python3 scripts/test.py --case CPU-02` | [日志](run-20270102-122053-102419/boot/) |
| CPU-03 | PASS | ARM B 跳过一条指令 | PC 管线偏移正确 | TEST CPU-03 PASS | `python3 scripts/test.py --case CPU-03` | [日志](run-20270102-122053-102419/boot/) |
| CPU-04 | PASS | 逻辑右移 | 0x80000000 右移 2 位得 0x20000000 | TEST CPU-04 PASS | `python3 scripts/test.py --case CPU-04` | [日志](run-20270102-122053-102419/boot/) |
| CPU-05 | PASS | BX 到 Thumb 地址 | 明确拒绝未支持状态 | TEST CPU-05 PASS | `python3 scripts/test.py --case CPU-05` | [日志](run-20270102-122053-102419/boot/) |
| CPU-06 | PASS | 执行未支持 MRS | fault=2，不误当运算 | TEST CPU-06 PASS | `python3 scripts/test.py --case CPU-06` | [日志](run-20270102-122053-102419/boot/) |
| CPU-07 | PASS | 执行未定义 LDR 编码 | fault=2，不读取数据 | TEST CPU-07 PASS | `python3 scripts/test.py --case CPU-07` | [日志](run-20270102-122053-102419/boot/) |
| CPU-08 | PASS | PC 作为寄存器移位操作数 | 使用 ARM7 的 PC+12 语义 | TEST CPU-08 PASS | `python3 scripts/test.py --case CPU-08` | [日志](run-20270102-122053-102419/boot/) |
| BUS-01 | PASS | EWRAM 字/字节读写 | 小端往返正确 | TEST BUS-01 PASS | `python3 scripts/test.py --case BUS-01` | [日志](run-20270102-122053-102419/boot/) |
| BUS-02 | PASS | 跨 EWRAM 末尾写半字 | 报告边界错误 | TEST BUS-02 PASS | `python3 scripts/test.py --case BUS-02` | [日志](run-20270102-122053-102419/boot/) |
| BUS-03 | PASS | 写入 ROM | 明确拒绝 | TEST BUS-03 PASS | `python3 scripts/test.py --case BUS-03` | [日志](run-20270102-122053-102419/boot/) |
| DMA-01 | PASS | 固定源 DMA3 填充 | 目标像素正确，完成清除 enable | TEST DMA-01 PASS | `python3 scripts/test.py --case DMA-01` | [日志](run-20270102-122053-102419/boot/) |
| DMA-02 | PASS | count=0 的 65536 单位传输，仅给 2048 预算 | 只搬运 2048 单位，CPU 尚未执行 | TEST DMA-02 PASS | `python3 scripts/test.py --case DMA-02` | [日志](run-20270102-122053-102419/boot/) |
| DMA-03 | PASS | 无效源与有效哨兵目的地址 | 报错且目的哨兵不变 | TEST DMA-03 PASS | `python3 scripts/test.py --case DMA-03` | [日志](run-20270102-122053-102419/boot/) |
| SCHED-01 | PASS | 客体执行无限分支循环 | 1000 指令预算后返回内核 | TEST SCHED-01 PASS | `python3 scripts/test.py --case SCHED-01` | [日志](run-20270102-122053-102419/boot/) |
| SCHED-02 | PASS | 先发布一个 EWRAM 字、紧接着写入清除值 | 首次写入立即让出（仅执行 1 条指令），发布值可读且无故障 | TEST SCHED-02 PASS | `python3 scripts/test.py --case SCHED-02` | [日志](run-20270102-122053-102419/boot/) |
| QUEUE-01 | PASS | 入队 32 个元素，再入队一个，全部出队 | 拒绝第 33 个，丢弃计数为 1，FIFO 顺序正确，空队列拒绝 | TEST QUEUE-01 PASS | `python3 scripts/test.py --case QUEUE-01` | [日志](run-20270102-122053-102419/boot/) |
| SNAP-01 | PASS | 空快照恢复 | 返回失败且不伪造快照 | TEST SNAP-01 PASS | `python3 scripts/test.py --case SNAP-01` | [日志](run-20270102-122053-102419/boot/) |
| SNAP-02 | PASS | 保存后改 CPU/RAM、恢复、覆盖再恢复 | CPU/RAM 一致恢复，覆盖行为正确 | TEST SNAP-02 PASS | `python3 scripts/test.py --case SNAP-02` | [日志](run-20270102-122053-102419/boot/) |
| GAME-01 | PASS | 执行原有整局规则和战役回归断言 | 九鸟 76 分、三枚印章，原有战役和关卡规则全部通过 | TEST GAME-01 PASS | `python3 scripts/test.py --case GAME-01` | [日志](run-20270102-122053-102419/boot/) |
| CPU-09 | PASS | 执行 SWI 0xEF000000 | fault=2，执行计数为 1 | TEST CPU-09 PASS | `python3 scripts/test.py --case CPU-09` | [日志](run-20270102-122053-102419/boot/) |
| CPU-10 | PASS | 从 0x02000001 未对齐读取 0x11223344 所在字 | 按 ARMv4 旋转得到 0x44112233，无故障 | TEST CPU-10 PASS | `python3 scripts/test.py --case CPU-10` | [日志](run-20270102-122053-102419/boot/) |
| CPU-11 | PASS | 执行协处理器指令 `0xee000010` | 未实现协处理器 → fault=2 | TEST CPU-11 PASS | `python3 scripts/test.py --case CPU-11` | [日志](run-20270102-122053-102419/boot/) |
| BUS-04 | PASS | 读 0x05000000 与读 VCOUNT（0x04000006） | 越界读 fault=1；VCOUNT=(instructions/256)%228 且可读 | TEST BUS-04 PASS | `python3 scripts/test.py --case BUS-04` | [日志](run-20270102-122053-102419/boot/) |
| BUS-05 | PASS | 检查 EWRAM 最后一个合法字、首个越界字节及跨界读取 | 末字 0xDEADBEEF 往返，越界写和跨界读均 fault=1 | TEST BUS-05 PASS | `python3 scripts/test.py --case BUS-05` | [日志](run-20270102-122053-102419/boot/) |
| KEY-01 | PASS | 注入无键、A 和 Start 并读 KEYINPUT | 低有效值依次为 0x3FF、0x3FE、0x3F7，读取标志置位 | TEST KEY-01 PASS | `python3 scripts/test.py --case KEY-01` | [日志](run-20270102-122053-102419/boot/) |
| DMA-04 | PASS | 控制字 `0x82000001`（置 repeat 位）发传输 | 立即 fault=3，长度与 remaining 不变 | TEST DMA-04 PASS | `python3 scripts/test.py --case DMA-04` | [日志](run-20270102-122053-102419/boot/) |
| DMA-05 | PASS | 目的地址 0x04000000 的传输 | 立即 fault=3，不搬数据 | TEST DMA-05 PASS | `python3 scripts/test.py --case DMA-05` | [日志](run-20270102-122053-102419/boot/) |
| DMA-06 | PASS | 传输长度填 0 | 按 65536 解释，步进 2048 后 remaining=63488 | TEST DMA-06 PASS | `python3 scripts/test.py --case DMA-06` | [日志](run-20270102-122053-102419/boot/) |
| SCHED-03 | PASS | 预算 0 tick 的调度片 | 一条游戏指令也不执行 | TEST SCHED-03 PASS | `python3 scripts/test.py --case SCHED-03` | [日志](run-20270102-122053-102419/boot/) |
| SCHED-04 | PASS | EWRAM 未变化的调度片 | 跑满 50 条后主动让出 | TEST SCHED-04 PASS | `python3 scripts/test.py --case SCHED-04` | [日志](run-20270102-122053-102419/boot/) |
| QUEUE-02 | PASS | 三轮各入队 12 项、出队 6 项，再清空 | 36 个值按 FIFO 取出，dropped=0 | TEST QUEUE-02 PASS | `python3 scripts/test.py --case QUEUE-02` | [日志](run-20270102-122053-102419/boot/) |
| SNAP-04 | PASS | 快照后重新 `gba_init`，再 clear 后载入 | 首次可载入恢复；clear 后载入失败 | TEST SNAP-04 PASS | `python3 scripts/test.py --case SNAP-04` | [日志](run-20270102-122053-102419/boot/) |
| SAVE-05 | PASS | 越界槽（4 号）写入与读取（内核自测） | 写入被忽略、读取返回 0，合法槽不受影响 | TEST SAVE-05 PASS | `python3 scripts/test.py --case SAVE-05` | [日志](run-20270102-122053-102419/boot/) |
| SAVE-06 | PASS | 摘要位域钳位（内核自测） | score→0x7FF、day>15→0、region>255→255、seen=5→2 | TEST SAVE-06 PASS | `python3 scripts/test.py --case SAVE-06` | [日志](run-20270102-122053-102419/boot/) |
| STATE-01 | PASS | 在追飞和对焦中按 Enter | 当前阶段、得分、天数、体力与观察记录不被重置 | TEST STATE-01 PASS | `python3 scripts/test.py --case STATE-01` | [日志](run-20270102-122053-102419/boot/) |
| STATE-02 | PASS | 有鸟群、成就和失误提示时，暂停 120 帧后继续 | 短时奖励窗口及动画计数均冻结 | TEST STATE-02 PASS | `python3 scripts/test.py --case STATE-02` | [日志](run-20270102-122053-102419/boot/) |
| STATE-03 | PASS | 海上第二场暂停、进入换装后返回游戏 | 回到原航程，原有时间、计数和分数不变 | TEST STATE-03 PASS | `python3 scripts/test.py --case STATE-03` | [日志](run-20270102-122053-102419/boot/) |
| STATE-04 | PASS | 32 个固定种子分别运行完整日间航段 | 至少 28 个航段同时有左、右两个方向的海鸟 | TEST STATE-04 PASS | `python3 scripts/test.py --case STATE-04` | [日志](run-20270102-122053-102419/boot/) |
| STATE-05 | PASS | 在未解锁地区调查中关闭自由旅行 | 回到合法区域，清除跨地图的本轮分数和拍摄记录，保留既有收藏 | TEST STATE-05 PASS | `python3 scripts/test.py --case STATE-05` | [日志](run-20270102-122053-102419/boot/) |
| STATE-06 | PASS | 用 512 个种子进入找鸟，比较初始坐标和第六步的首次跳动 | 目标可出现在视野外，初始横纵偏移分别不超过 96、40，每轴首次移动在 −3 至 4 像素内 | TEST STATE-06 PASS | `python3 scripts/test.py --case STATE-06` | [日志](run-20270102-122053-102419/boot/) |
| STATE-07 | PASS | 首次拍摄触发成就后读取本帧四个音效槽 | 成就计数只加一，队列中只有一次成就提示音 | TEST STATE-07 PASS | `python3 scripts/test.py --case STATE-07` | [日志](run-20270102-122053-102419/boot/) |
| STATE-08 | PASS | 船夫询问时选外航，分别回看再跳过、取消、选外航直接跳过 | 回看后保持外航，取消不提交，确认外航后实际航线为外航 | TEST STATE-08 PASS | `python3 scripts/test.py --case STATE-08` | [日志](run-20270102-122053-102419/boot/) |
| AUDIO-06 | PASS | 内核启动时重复选择当前曲、越界曲目，提交无效音效编号 | 曲号、播放进度、切换计数不变，音效队列为空 | TEST AUDIO-06 PASS | `python3 scripts/test.py --case AUDIO-06` | [日志](run-20270102-122053-102419/boot/) |
| AUDIO-07 | PASS | 将八格音效队列填满，重复提交事件，再插入赠礼、成就与普通对话，静音后重新启用 | 重复事件不占槽，两个高优先级音效同时取得声道，静音清空声音，恢复只接收新事件 | TEST AUDIO-07 PASS | `python3 scripts/test.py --case AUDIO-07` | [日志](run-20270102-122053-102419/boot/) |
| UPGRADE-01 | PASS | 选鸟、开心和海面计数阶段按 Enter，等 90 步，再试取消、确认 | 重复 Enter 不重开，取消保留本程，A 重开且不动累计记录 | TEST UPGRADE-01 PASS | `python3 scripts/test.py --case UPGRADE-01` | [日志](run-20270102-122053-102419/boot/) |
| UPGRADE-02 | PASS | 枚举八种有记录与空航段组合，混用提前退出与自然结束并重访船长 | 两段有记录才得铃，三段有记录才通关，重新对话不能补发 | TEST UPGRADE-02 PASS | `python3 scripts/test.py --case UPGRADE-02` | [日志](run-20270102-122053-102419/boot/) |
| UPGRADE-03 | PASS | 核对黑龙江与吉林各三天目标及第一天静止金区快门 | 黑龙江 0/3/5 奖励护盾，吉林 4/1/2 奖励额外 4 分 | TEST UPGRADE-03 PASS | `python3 scripts/test.py --case UPGRADE-03` | [日志](run-20270102-122053-102419/boot/) |
| UPGRADE-04 | PASS | 在旧档行先取消，再二次确认导入 | 首次 A 只弹窗，取消无请求，确认只提交进度导入命令 | TEST UPGRADE-04 PASS | `python3 scripts/test.py --case UPGRADE-04` | [日志](run-20270102-122053-102419/boot/) |
| UPGRADE-05 | PASS | 在黑龙江按正常体力分两程拍到八种和第九种，再跨程重复拍第九种。 | 本站从 8/9 变为 9/9，本程为 1/9，当地专家仅触发一次，第十张零失误照片仍独立发奖。 | TEST UPGRADE-05 PASS | `python3 scripts/test.py --case UPGRADE-05` | [日志](run-20270102-122053-102419/boot/) |
| UPGRADE-06 | PASS | 在东南三站分别以零失误金区、失误后金区、偏离金区拍摄普通鸟，再拍另一只并检查辅助模式上限。 | 只在实际返还时提示增加一点体力，不继承上一张的返还值，体力最多九点。 | TEST UPGRADE-06 PASS | `python3 scripts/test.py --case UPGRADE-06` | [日志](run-20270102-122053-102419/boot/) |
| SAFE-01 | PASS | 封面退回读档列表再取消，另从封面 Esc 尝试写入。 | 取消回到封面，空白封面不能提交写盘请求。 | TEST SAFE-01 PASS | `python3 scripts/test.py --case SAFE-01` | [日志](run-20270102-122053-102419/boot/) |
| SAFE-02 | PASS | 遍历四个有效槽，按两次 A、取消，再以 A 和 Enter 确认。 | 重复 A 不得写入，B 留在原槽，只有 Enter 可提交目标槽。 | TEST SAFE-02 PASS | `python3 scripts/test.py --case SAFE-02` | [日志](run-20270102-122053-102419/boot/) |
| PERCH-01 | PASS | 南汇林地已记白头鹎后重访，黄昏再试。 | 黎明留在地图，黄昏转向可拍的珠颈斑鸠，不出现特别访客。 | TEST PERCH-01 PASS | `python3 scripts/test.py --case PERCH-01` | [日志](run-20270102-122053-102419/boot/) |
| PERCH-02 | PASS | 从不同方向接近南汇码头重叠格。 | 朝向设施不惊飞，朝鸟前进可观察。 | TEST PERCH-02 PASS | `python3 scripts/test.py --case PERCH-02` | [日志](run-20270102-122053-102419/boot/) |
| CREW-01 | PASS | 十二人名册替换一人，三人时按确认再补第四人。 | 未满不可提交，四人可登船，名单不回退。 | TEST CREW-01 PASS | `python3 scripts/test.py --case CREW-01` | [日志](run-20270102-122053-102419/boot/) |
| BOOK-01 | PASS | 图鉴向上进入手记并切换寻迹模式再退出。 | 进入正确页面，模式保留，B 返回图鉴。 | TEST BOOK-01 PASS | `python3 scripts/test.py --case BOOK-01` | [日志](run-20270102-122053-102419/boot/) |
| BOOK-02 | PASS | 首次金区成功后，以失误飞行照重拍同种。 | 记录两种行为，低质量不覆盖最佳照片。 | TEST BOOK-02 PASS | `python3 scripts/test.py --case BOOK-02` | [日志](run-20270102-122053-102419/boot/) |
| GUIDE-03 | PASS | 吉林约拍花尾榛鸡，主动休息两天。 | 预约不跳日，黄昏自动选中目标。 | TEST GUIDE-03 PASS | `python3 scripts/test.py --case GUIDE-03` | [日志](run-20270102-122053-102419/boot/) |
| TRAIL-01 | PASS | 开启寻迹模式第一次举镜，未平移时直接确认。 | 鸟在镜外，不能直接进入快门。 | TEST TRAIL-01 PASS | `python3 scripts/test.py --case TRAIL-01` | [日志](run-20270102-122053-102419/boot/) |
| DECK-01 | PASS | 同一外海航迹对比静止、平移跟拍、摄影向导短跟拍并连按。 | 均只能登记一次，只有有效跟拍得章，换段清零。 | TEST DECK-01 PASS | `python3 scripts/test.py --case DECK-01` | [日志](run-20270102-122053-102419/boot/) |
| DECK-02 | PASS | 外海完成一程和两程后，在船长提示页选择未记录目标。 | 未解锁不可选，定向首鸟跳过已收录种，未经快门不得填图鉴。 | TEST DECK-02 PASS | `python3 scripts/test.py --case DECK-02` | [日志](run-20270102-122053-102419/boot/) |
| DECK-03 | PASS | 仅夜航事件，无拍摄，立即结算。 | 事件 3 分，零拍摄、零记录、零有效航段。 | TEST DECK-03 PASS | `python3 scripts/test.py --case DECK-03` | [日志](run-20270102-122053-102419/boot/) |
| PLAN-01 | PASS | 低体力、全拍、接取和取消，再完成跨生境计划并换天。 | 不可行时不发任务，放弃无损，成功一次，次日清空。 | TEST PLAN-01 PASS | `python3 scripts/test.py --case PLAN-01` | [日志](run-20270102-122053-102419/boot/) |
| SCENE-01 | PASS | 逐站在指定地形、时段和动作完成本地特写，重试同程奖励。 | 12 枚地方章可获得，同程不重复。 | TEST SCENE-01 PASS | `python3 scripts/test.py --case SCENE-01` | [日志](run-20270102-122053-102419/boot/) |
| SEASON-01 | PASS | 辽宁连续重访四季，每次等 48 步后触发预告起飞并完成拍摄。 | 天气随季节变化，四季独立记录，每次只登记一张。 | TEST SEASON-01 PASS | `python3 scripts/test.py --case SEASON-01` | [日志](run-20270102-122053-102419/boot/) |
| EXHIBIT-01 | PASS | 个人展览中 Enter 打开码头询问并取消。 | 回原地，庆祝结束，无额外记录。 | TEST EXHIBIT-01 PASS | `python3 scripts/test.py --case EXHIBIT-01` | [日志](run-20270102-122053-102419/boot/) |
| SAFE-04 | PASS | 退出确认的组合键、取消覆盖和保存失败 | 仅独立确认可放弃，取消清除退出标记，写入失败保留暂停页 | TEST SAFE-04 PASS | `python3 scripts/test.py --case SAFE-04` | [日志](run-20270102-122053-102419/boot/) |
| GUIDE-04 | PASS | 无候选、候补、提前拍和准时约拍 | 空名单保留旧预约，A 与 Tab 选择同一候补，仅准时拍摄增加 MEET UP | TEST GUIDE-04 PASS | `python3 scripts/test.py --case GUIDE-04` | [日志](run-20270102-122053-102419/boot/) |
| PLAN-02 | PASS | 同日两拍的通行证、金区返还和连拍返还 | 不重复用证，标出需要首拍金区的组合，预览不修改实况 | TEST PLAN-02 PASS | `python3 scripts/test.py --case PLAN-02` | [日志](run-20270102-122053-102419/boot/) |
| DECK-04 | PASS | 重叠的同种海鸟与按快门前瞬移 | 优先上层可见鸟，持续跟拍获章，最后一刻才移镜只登记 | TEST DECK-04 PASS | `python3 scripts/test.py --case DECK-04` | [日志](run-20270102-122053-102419/boot/) |
| JOURNEY-01 | PASS | 从封面领取纪念品，按正常输入与时钟走过十二站，不启用辅助或预填进度 | 108 个陆地鸟位、30 种陆鸟，四个首领合格，十二件地方礼物及十二人签名齐全，结尾到达码头确认 | TEST JOURNEY-01 PASS | `python3 scripts/test.py --case JOURNEY-01` | [日志](run-20270102-122053-102419/boot/) |
| JOURNEY-02 | PASS | 接续同一进度，组队后完成内航、外航和定向寻找，逐个核对相册 | 39 种照片都有来源与行为，海上 9 个鸟位全收录，18 枚成就、14 件礼物和 13 个通关标志全部点亮 | TEST JOURNEY-02 PASS | `python3 scripts/test.py --case JOURNEY-02` | [日志](run-20270102-122053-102419/boot/) |
| CPU-12 | PASS | 区分有符号溢出与无符号进位 | 0x7fffffff 加 1 置 N、V，0xffffffff 加 1 置 Z、C，两次的结果和其余标志均正确 | TEST CPU-12 PASS | `python3 scripts/test.py --case CPU-12` | [日志](run-20270102-122053-102419/boot/) |
| CPU-13 | PASS | 检查寄存器移位量为 0、32 和 33 时的进位边界 | 左移 0 保留原值和进位，左移 32 保留原最低位为进位，左移 33 清零结果与进位 | TEST CPU-13 PASS | `python3 scripts/test.py --case CPU-13` | [日志](run-20270102-122053-102419/boot/) |
| CPU-14 | PASS | 检查分支链接与寄存器返回 | BL 写入下一条指令地址，BX LR 正确返回，跳过的指令不执行 | TEST CPU-14 PASS | `python3 scripts/test.py --case CPU-14` | [日志](run-20270102-122053-102419/boot/) |
| BUS-06 | PASS | 验证 IWRAM、I/O、VRAM、SRAM 的末字及跨界写保护 | 各区最后一个字可读写，越界半字触发总线错误且末字保持不变 | TEST BUS-06 PASS | `python3 scripts/test.py --case BUS-06` | [日志](run-20270102-122053-102419/boot/) |
| BUS-07 | PASS | 检查卡带末尾与无映射的高地址读取 | 末尾完整字可读，跨末尾及 0xffffffff 的读取返回零并报总线错误 | TEST BUS-07 PASS | `python3 scripts/test.py --case BUS-07` | [日志](run-20270102-122053-102419/boot/) |
| BUS-08 | PASS | 拒绝非法总线访问宽度 | 0、3、5 字节读写全部报错，原内存和按键读取标志不变 | TEST BUS-08 PASS | `python3 scripts/test.py --case BUS-08` | [日志](run-20270102-122053-102419/boot/) |
| KEY-02 | PASS | 验证组合键、未定义高位与松键 | 十个有效键全按时读零，忽略高位，全部松开后恢复 0x3ff | TEST KEY-02 PASS | `python3 scripts/test.py --case KEY-02` | [日志](run-20270102-122053-102419/boot/) |
| DMA-07 | PASS | 验证 32 位 DMA 的源地址递减及分批执行 | 首批只传一字且仍忙，第二批按倒序完成两字复制并清除使能位 | TEST DMA-07 PASS | `python3 scripts/test.py --case DMA-07` | [日志](run-20270102-122053-102419/boot/) |
| DMA-08 | PASS | 检查 DMA 禁用的寻址模式与延时触发 | 源或目标模式为 3、非立即触发及 DRQ 均返回故障码 3，目标未改写 | TEST DMA-08 PASS | `python3 scripts/test.py --case DMA-08` | [日志](run-20270102-122053-102419/boot/) |
| DMA-09 | PASS | 验证 DMA 跨出目标内存时的中止位置 | 最后一个合法半字完成，下一次写入报错，地址和剩余计数保留在失败项 | TEST DMA-09 PASS | `python3 scripts/test.py --case DMA-09` | [日志](run-20270102-122053-102419/boot/) |
| SCHED-05 | PASS | 检查恰好结束 DMA 的调度预算 | DMA 耗尽预算时不额外执行指令，下一次调度才执行第一条指令 | TEST SCHED-05 PASS | `python3 scripts/test.py --case SCHED-05` | [日志](run-20270102-122053-102419/boot/) |
| SCHED-06 | PASS | 限制调度观察点在物理 EWRAM 范围内 | 最后一个完整字可观察，跨界、保留区和极大偏移立即报错且不执行指令 | TEST SCHED-06 PASS | `python3 scripts/test.py --case SCHED-06` | [日志](run-20270102-122053-102419/boot/) |
| QUEUE-03 | PASS | 验证队列连续溢出及释放后的恢复 | 三次溢出只增加丢弃计数，腾出一格后可重新入队，空队列弹出不改输出值 | TEST QUEUE-03 PASS | `python3 scripts/test.py --case QUEUE-03` | [日志](run-20270102-122053-102419/boot/) |
| SNAP-06 | PASS | 验证快照能从 DMA 中途恢复执行 | 恢复后只剩一次传输，保留第一项结果与地址，继续运行后完成第二项 | TEST SNAP-06 PASS | `python3 scripts/test.py --case SNAP-06` | [日志](run-20270102-122053-102419/boot/) |
| SAVE-07 | PASS | 检查四槽正序写入、逆序覆写及尾部隔离 | 每轮都能独立取回四槽各自的寄存器、内存首字和 SRAM 末字节 | TEST SAVE-07 PASS | `python3 scripts/test.py --case SAVE-07` | [日志](run-20270102-122053-102419/boot/) |
| SAVE-08 | PASS | 拒绝未提交、错误版本及错误长度的存档 | 空槽、未提交记录、旧版 v2、未知版本和异常长度均无有效摘要，读取失败且不修改运行状态 | TEST SAVE-08 PASS | `python3 scripts/test.py --case SAVE-08` | [日志](run-20270102-122053-102419/boot/) |
| SAVE-09 | PASS | 检测存档正文和校验值损坏 | 改动 EWRAM、SRAM 末字节或校验值均拒绝读取，不改变当前进度，邻槽仍可读取 | TEST SAVE-09 PASS | `python3 scripts/test.py --case SAVE-09` | [日志](run-20270102-122053-102419/boot/) |
| SAVE-10 | PASS | 验证跨内核构建时的卡带地址重定位 | 相同 ROM 内容换地址后仍能读取，保留当前 ROM 地址并能继续执行指令 | TEST SAVE-10 PASS | `python3 scripts/test.py --case SAVE-10` | [日志](run-20270102-122053-102419/boot/) |
| SAVE-11 | PASS | 拒绝不同内容或不同长度的 ROM 读取旧快照 | 同长度但内容改变、长度不同均无法恢复，现有寄存器和 ROM 绑定保持不变 | TEST SAVE-11 PASS | `python3 scripts/test.py --case SAVE-11` | [日志](run-20270102-122053-102419/boot/) |
| SAVE-12 | PASS | 检查损坏槽覆写恢复及反复读档的一致性 | 重新保存后摘要恢复，连续两次读取均恢复同一状态且不受中间修改影响 | TEST SAVE-12 PASS | `python3 scripts/test.py --case SAVE-12` | [日志](run-20270102-122053-102419/boot/) |
| LAND-01 | PASS | 南汇九个鸟位逐个模拟拍摄并重开调查 | 累计第 3 种通关，九种本地图鉴与全国编号一致，最后一只授予本站全收集成就 | TEST LAND-01 PASS | `python3 scripts/test.py --case LAND-01` | [日志](run-20270102-122053-102419/boot/) |
| LAND-02 | PASS | 浙江九个鸟位逐个模拟拍摄并重开调查 | 累计第 4 种通关，九种本地图鉴与全国编号一致，最后一只授予本站全收集成就 | TEST LAND-02 PASS | `python3 scripts/test.py --case LAND-02` | [日志](run-20270102-122053-102419/boot/) |
| LAND-03 | PASS | 江苏九个鸟位逐个模拟拍摄并重开调查 | 首领先合格，累计第 5 种通关，九种本地图鉴与全国编号一致，最后一只授予本站全收集成就 | TEST LAND-03 PASS | `python3 scripts/test.py --case LAND-03` | [日志](run-20270102-122053-102419/boot/) |
| LAND-04 | PASS | 福建九个鸟位逐个模拟拍摄并重开调查 | 累计第 3 种通关，九种本地图鉴与全国编号一致，最后一只授予本站全收集成就 | TEST LAND-04 PASS | `python3 scripts/test.py --case LAND-04` | [日志](run-20270102-122053-102419/boot/) |
| LAND-05 | PASS | 江西九个鸟位逐个模拟拍摄并重开调查 | 累计第 4 种通关，九种本地图鉴与全国编号一致，最后一只授予本站全收集成就 | TEST LAND-05 PASS | `python3 scripts/test.py --case LAND-05` | [日志](run-20270102-122053-102419/boot/) |
| LAND-06 | PASS | 湖南九个鸟位逐个模拟拍摄并重开调查 | 首领先合格，累计第 5 种通关，九种本地图鉴与全国编号一致，最后一只授予本站全收集成就 | TEST LAND-06 PASS | `python3 scripts/test.py --case LAND-06` | [日志](run-20270102-122053-102419/boot/) |
| LAND-07 | PASS | 四川九个鸟位逐个模拟拍摄并重开调查 | 累计第 4 种通关，九种本地图鉴与全国编号一致，最后一只授予本站全收集成就 | TEST LAND-07 PASS | `python3 scripts/test.py --case LAND-07` | [日志](run-20270102-122053-102419/boot/) |
| LAND-08 | PASS | 云南九个鸟位逐个模拟拍摄并重开调查 | 累计第 5 种通关，九种本地图鉴与全国编号一致，最后一只授予本站全收集成就 | TEST LAND-08 PASS | `python3 scripts/test.py --case LAND-08` | [日志](run-20270102-122053-102419/boot/) |
| LAND-09 | PASS | 贵州九个鸟位逐个模拟拍摄并重开调查 | 首领先合格，累计第 6 种通关，九种本地图鉴与全国编号一致，最后一只授予本站全收集成就 | TEST LAND-09 PASS | `python3 scripts/test.py --case LAND-09` | [日志](run-20270102-122053-102419/boot/) |
| LAND-10 | PASS | 黑龙江九个鸟位逐个模拟拍摄并重开调查 | 累计第 4 种通关，九种本地图鉴与全国编号一致，最后一只授予本站全收集成就 | TEST LAND-10 PASS | `python3 scripts/test.py --case LAND-10` | [日志](run-20270102-122053-102419/boot/) |
| LAND-11 | PASS | 吉林九个鸟位逐个模拟拍摄并重开调查 | 累计第 5 种通关，九种本地图鉴与全国编号一致，最后一只授予本站全收集成就 | TEST LAND-11 PASS | `python3 scripts/test.py --case LAND-11` | [日志](run-20270102-122053-102419/boot/) |
| LAND-12 | PASS | 辽宁九个鸟位逐个模拟拍摄并重开调查 | 首领先合格，累计第 6 种通关，九种本地图鉴与全国编号一致，最后一只授予本站全收集成就 | TEST LAND-12 PASS | `python3 scripts/test.py --case LAND-12` | [日志](run-20270102-122053-102419/boot/) |
| LAND-13 | PASS | 比较十二站普通与首领对焦难度 | 各站窗口宽度逐一匹配，首领额外减一格，最窄三格，东北跟焦多 16 步 | TEST LAND-13 PASS | `python3 scripts/test.py --case LAND-13` | [日志](run-20270102-122053-102419/boot/) |
| LAND-14 | PASS | 十二站分别按三天委托模拟拍摄 | 每日目标可在当日时段拍到，按序取得印章 1、3、7 及相册成就 | TEST LAND-14 PASS | `python3 scripts/test.py --case LAND-14` | [日志](run-20270102-122053-102419/boot/) |
| BOSS-01 | PASS | 江苏首领时段、跟焦与资格 | 错时拒拍，72 步超时扣一点，失误或偏离金区无资格，零失误金区才获对应印章并通关 | TEST BOSS-01 PASS | `python3 scripts/test.py --case BOSS-01` | [日志](run-20270102-122053-102419/boot/) |
| BOSS-02 | PASS | 湖南首领时段、跟焦与资格 | 错时拒拍，68 步超时扣一点，失误或偏离金区无资格，零失误金区才获对应印章并通关 | TEST BOSS-02 PASS | `python3 scripts/test.py --case BOSS-02` | [日志](run-20270102-122053-102419/boot/) |
| BOSS-03 | PASS | 贵州首领时段、跟焦与资格 | 错时拒拍，64 步超时扣一点，失误或偏离金区无资格，零失误金区才获对应印章并通关 | TEST BOSS-03 PASS | `python3 scripts/test.py --case BOSS-03` | [日志](run-20270102-122053-102419/boot/) |
| BOSS-04 | PASS | 辽宁首领时段、跟焦与资格 | 错时拒拍，76 步超时扣一点，失误或偏离金区无资格，须飞行且零失误金区才获对应印章并通关 | TEST BOSS-04 PASS | `python3 scripts/test.py --case BOSS-04` | [日志](run-20270102-122053-102419/boot/) |
| BUFF-01 | PASS | 潮汐通行证领取、保留与消耗 | 同地拍摄和取消保留通行证，首次成功跨地免一点并获隐藏成就，再跨地正常收费 | TEST BUFF-01 PASS | `python3 scripts/test.py --case BUFF-01` | [日志](run-20270102-122053-102419/boot/) |
| BUFF-02 | PASS | 东南跨地拍摄与体力恢复 | 无移动费，零失误金区返一点，失误和偏离金区不返，体力不超九点 | TEST BUFF-02 PASS | `python3 scripts/test.py --case BUFF-02` | [日志](run-20270102-122053-102419/boot/) |
| BUFF-03 | PASS | 西南时段连击及警觉减免 | 错时断链，连续两次合时返两点并清空连击，警觉费最多减一点 | TEST BUFF-03 PASS | `python3 scripts/test.py --case BUFF-03` | [日志](run-20270102-122053-102419/boot/) |
| BUFF-04 | PASS | 东北飞行护盾的获取与消耗 | 有失误不给盾，干净飞拍后首次取消跟焦免罚，第二次扣一点 | TEST BUFF-04 PASS | `python3 scripts/test.py --case BUFF-04` | [日志](run-20270102-122053-102419/boot/) |
| ATLAS-01 | PASS | 同程重复、重开与跨省拍摄同种鸟 | 同程无重复扣费、得分或通知，重开可重拍，跨省分别有记录，全国只计一种 | TEST ATLAS-01 PASS | `python3 scripts/test.py --case ATLAS-01` | [日志](run-20270102-122053-102419/boot/) |
| ATLAS-02 | PASS | 七页图鉴正反翻页、退出与无效编号 | 第七页可回首页，反向可达末页，按来源返回，越界编号不入册 | TEST ATLAS-02 PASS | `python3 scripts/test.py --case ATLAS-02` | [日志](run-20270102-122053-102419/boot/) |
| ATLAS-03 | PASS | 隔离验证海鸟 30 至 38 的存储位 | 低位仅认全国记录，高位由对应地区鸟位恢复，单一物种不会点亮其他条目 | TEST ATLAS-03 PASS | `python3 scripts/test.py --case ATLAS-03` | [日志](run-20270102-122053-102419/boot/) |
| MEDAL-01 | PASS | 核对十八枚成就名称、隐藏条件与翻页 | 十五枚公开，仅 13 至 15 号未得时隐藏，获得后揭晓，五页首尾可达 | TEST MEDAL-01 PASS | `python3 scripts/test.py --case MEDAL-01` | [日志](run-20270102-122053-102419/boot/) |
| MEDAL-02 | PASS | 三日印章成就的连续性 | 第三天有失误不授予，重开清除印章，单程三天全中才授予 | TEST MEDAL-02 PASS | `python3 scripts/test.py --case MEDAL-02` | [日志](run-20270102-122053-102419/boot/) |
| MEDAL-03 | PASS | 飞行金区隐藏成就的三个条件 | 停栖、偏离金区或有失误均不授予，干净空中金区才授予 | TEST MEDAL-03 PASS | `python3 scripts/test.py --case MEDAL-03` | [日志](run-20270102-122053-102419/boot/) |
| MEDAL-04 | PASS | 飞行与零失误照片累计门槛 | 分别在第五张飞拍、第十张零失误照片时授予，同种重拍不计作新物种 | TEST MEDAL-04 PASS | `python3 scripts/test.py --case MEDAL-04` | [日志](run-20270102-122053-102419/boot/) |
| MEDAL-05 | PASS | 逐一缺少一种鸡形目鸟，再补齐 | 仅 23、24、26、28 属目标，白尾海雕不能顶替，最后一种触发成就 | TEST MEDAL-05 PASS | `python3 scripts/test.py --case MEDAL-05` | [日志](run-20270102-122053-102419/boot/) |
| MEDAL-06 | PASS | 首次拍摄、成就横幅到期及提前关闭 | 首拍出现独立音效与通知，第 180 帧消失，下次新成就可按键关闭 | TEST MEDAL-06 PASS | `python3 scripts/test.py --case MEDAL-06` | [日志](run-20270102-122053-102419/boot/) |
| MEDAL-07 | PASS | 先完成航程再补齐最后一站 | 十一站加海上记录不提前获奖，补齐陆地后获十二站成就并连续开放路线 | TEST MEDAL-07 PASS | `python3 scripts/test.py --case MEDAL-07` | [日志](run-20270102-122053-102419/boot/) |
| CODE-01 | PASS | 在标题、地图、观察和成就册输入两次辅助码 | 第十二键才切换，后缀不误触其他操作，进度、能量和记录不变 | TEST CODE-01 PASS | `python3 scripts/test.py --case CODE-01` | [日志](run-20270102-122053-102419/boot/) |
| CODE-02 | PASS | 辅助码中断、超时及正常按键恢复 | 间隔 31 帧或输入错误方向清除前缀，随后 A 正常进入换装 | TEST CODE-02 PASS | `python3 scripts/test.py --case CODE-02` | [日志](run-20270102-122053-102419/boot/) |
| CODE-03 | PASS | 辅助模式零体力挑战辽宁首领 | 能量为零可拍摄，失误不扣费，错时仍拒绝，停栖照不合格 | TEST CODE-03 PASS | `python3 scripts/test.py --case CODE-03` | [日志](run-20270102-122053-102419/boot/) |
| TALK-01 | PASS | 十二位向导分别选择两种答复并回看 | 二十四条分支均指向对应本地鸟位，只记已交谈，不赠送资源 | TEST TALK-01 PASS | `python3 scripts/test.py --case TALK-01` | [日志](run-20270102-122053-102419/boot/) |
| TALK-02 | PASS | 取消、跳过和重访向导 | 取消重置选择，跳过不算听完，同站再对话保留进度并选中推荐鸟 | TEST TALK-02 PASS | `python3 scripts/test.py --case TALK-02` | [日志](run-20270102-122053-102419/boot/) |
| WEAR-01 | PASS | 五行基础换装、首轮手册与重读 | 衣帽选项反向循环，首次六页手册，重开换装保留外观且可主动重读 | TEST WEAR-01 PASS | `python3 scripts/test.py --case WEAR-01` | [日志](run-20270102-122053-102419/boot/) |
| WEAR-02 | PASS | 只有滤镜与同时拥有胸针、滤镜时的换装 | 选项仅含已获款式，胸针与滤镜独立切换，苇绿衣料增加第五色 | TEST WEAR-02 PASS | `python3 scripts/test.py --case WEAR-02` | [日志](run-20270102-122053-102419/boot/) |
| GIFT-01 | PASS | 南汇赠礼回看、中断、领取与签名 | 第八步才获得潮汐胸针，卡片等待按键，拒签后可补签，已签不再询问 | TEST GIFT-01 PASS | `python3 scripts/test.py --case GIFT-01` | [日志](run-20270102-122053-102419/boot/) |
| GIFT-02 | PASS | 浙江赠礼回看、中断、领取与签名 | 第八步才获得秘籍口诀，卡片等待按键，拒签后可补签，已签不再询问 | TEST GIFT-02 PASS | `python3 scripts/test.py --case GIFT-02` | [日志](run-20270102-122053-102419/boot/) |
| GIFT-03 | PASS | 江苏赠礼回看、中断、领取与签名 | 第八步才获得旧相纸滤镜，卡片等待按键，拒签后可补签，已签不再询问 | TEST GIFT-03 PASS | `python3 scripts/test.py --case GIFT-03` | [日志](run-20270102-122053-102419/boot/) |
| GIFT-04 | PASS | 福建赠礼回看、中断、领取与签名 | 第八步才获得茶枝胸针，卡片等待按键，拒签后可补签，已签不再询问 | TEST GIFT-04 PASS | `python3 scripts/test.py --case GIFT-04` | [日志](run-20270102-122053-102419/boot/) |
| GIFT-05 | PASS | 江西赠礼回看、中断、领取与签名 | 第八步才获得苇绿衣料，卡片等待按键，拒签后可补签，已签不再询问 | TEST GIFT-05 PASS | `python3 scripts/test.py --case GIFT-05` | [日志](run-20270102-122053-102419/boot/) |
| GIFT-06 | PASS | 湖南赠礼回看、中断、领取与签名 | 第八步才获得月光滤镜，卡片等待按键，拒签后可补签，已签不再询问 | TEST GIFT-06 PASS | `python3 scripts/test.py --case GIFT-06` | [日志](run-20270102-122053-102419/boot/) |
| GIFT-07 | PASS | 四川赠礼回看、中断、领取与签名 | 第八步才获得竹管收音机，卡片等待按键，拒签后可补签，已签不再询问 | TEST GIFT-07 PASS | `python3 scripts/test.py --case GIFT-07` | [日志](run-20270102-122053-102419/boot/) |
| GIFT-08 | PASS | 云南赠礼回看、中断、领取与签名 | 第八步才获得湖羽胸针，卡片等待按键，拒签后可补签，已签不再询问 | TEST GIFT-08 PASS | `python3 scripts/test.py --case GIFT-08` | [日志](run-20270102-122053-102419/boot/) |
| GIFT-09 | PASS | 贵州赠礼回看、中断、领取与签名 | 第八步才获得黄昏滤镜，卡片等待按键，拒签后可补签，已签不再询问 | TEST GIFT-09 PASS | `python3 scripts/test.py --case GIFT-09` | [日志](run-20270102-122053-102419/boot/) |
| GIFT-10 | PASS | 黑龙江赠礼回看、中断、领取与签名 | 第八步才获得雪花胸针，卡片等待按键，拒签后可补签，已签不再询问 | TEST GIFT-10 PASS | `python3 scripts/test.py --case GIFT-10` | [日志](run-20270102-122053-102419/boot/) |
| GIFT-11 | PASS | 吉林赠礼回看、中断、领取与签名 | 第八步才获得墨色滤镜，卡片等待按键，拒签后可补签，已签不再询问 | TEST GIFT-11 PASS | `python3 scripts/test.py --case GIFT-11` | [日志](run-20270102-122053-102419/boot/) |
| GIFT-12 | PASS | 辽宁赠礼回看、中断、领取与签名 | 第八步才获得红滩收音机，卡片等待按键，拒签后可补签，已签不再询问 | TEST GIFT-12 PASS | `python3 scripts/test.py --case GIFT-12` | [日志](run-20270102-122053-102419/boot/) |
| GIFT-13 | PASS | 封面赠礼、稀疏收藏及三个入口 | 封面礼只赠一次，船铃和已获礼物可双向翻阅，分别回到图鉴、路线册和暂停菜单 | TEST GIFT-13 PASS | `python3 scripts/test.py --case GIFT-13` | [日志](run-20270102-122053-102419/boot/) |
| SEA-01 | PASS | 四人签名门槛、船长取消及返航 | 三人拒绝，四个不同签名可登船，跳板返回南汇 | TEST SEA-01 PASS | `python3 scripts/test.py --case SEA-01` | [日志](run-20270102-122053-102419/boot/) |
| SEA-02 | PASS | 甲板三个栖点的 A 键处理 | 即使有残留遭遇也不能进入陆地观察或产生拍摄记录 | TEST SEA-02 PASS | `python3 scripts/test.py --case SEA-02` | [日志](run-20270102-122053-102419/boot/) |
| SEA-03 | PASS | 三段航程的自然计时与奖励去重 | 每场第 900 帧切换，三段各有记录，第二段后获铃，第三段后获航程成就，再航不重复通知 | TEST SEA-03 PASS | `python3 scripts/test.py --case SEA-03` | [日志](run-20270102-122053-102419/boot/) |
| SEA-04 | PASS | 提前结算、最佳场次与重新出航 | 三场 2、3、1 取最高 3，外海同种六只共 18 分，重开清分保留收藏 | TEST SEA-04 PASS | `python3 scripts/test.py --case SEA-04` | [日志](run-20270102-122053-102419/boot/) |
| SEA-05 | PASS | 内湾小船事件 | 第 420 帧触发小船并标记第 600 帧结束，单次加两分，不提前刷新鸟群 | TEST SEA-05 PASS | `python3 scripts/test.py --case SEA-05` | [日志](run-20270102-122053-102419/boot/) |
| SEA-06 | PASS | 外海海豚事件 | 第 420 帧触发海豚并标记第 600 帧结束，单次加三分，刷新提前 24 帧 | TEST SEA-06 PASS | `python3 scripts/test.py --case SEA-06` | [日志](run-20270102-122053-102419/boot/) |
| SEA-07 | PASS | 用十六种固定种子对照日间和夜航 | 夜航首鸟更迟，数量少于白天一半，36、38 为主且少量出现 37 | TEST SEA-07 PASS | `python3 scripts/test.py --case SEA-07` | [日志](run-20270102-122053-102419/boot/) |
| SEA-08 | PASS | 固定种子验证两航线物种及飞行参数 | 内湾四种，外海九种，两个方向与三档速度、大小均出现 | TEST SEA-08 PASS | `python3 scripts/test.py --case SEA-08` | [日志](run-20270102-122053-102419/boot/) |
| SEA-09 | PASS | 最近目标、镜外拒绝、边缘平移及标记时长 | 优先最近可见鸟，同一只不重复计分，平移后可记新鸟，150 帧后关闭提示 | TEST SEA-09 PASS | `python3 scripts/test.py --case SEA-09` | [日志](run-20270102-122053-102419/boot/) |
| SEA-10 | PASS | 陆地三十种后逐只记录九种海鸟 | 三十九种计数准确，高位不污染陆地，最后一只同时获得全图鉴和海鸟成就，重复只加两分 | TEST SEA-10 PASS | `python3 scripts/test.py --case SEA-10` | [日志](run-20270102-122053-102419/boot/) |
| SEA-11 | PASS | 在海上跨越全国第十和第二十种 | 仅达到相应门槛时点亮图鉴数量成就 | TEST SEA-11 PASS | `python3 scripts/test.py --case SEA-11` | [日志](run-20270102-122053-102419/boot/) |
| END-01 | PASS | 辽宁首领合格、庆祝结束与码头确认 | 260 帧后仍位于辽宁，不自动重播，拒绝后可再次确认前往南汇码头 | TEST END-01 PASS | `python3 scripts/test.py --case END-01` | [日志](run-20270102-122053-102419/boot/) |
| END-02 | PASS | 已有辽宁印章时跳过庆祝并取消转场 | B 跳过后保留辽宁位置，R 关闭码头确认且不发出存档请求 | TEST END-02 PASS | `python3 scripts/test.py --case END-02` | [日志](run-20270102-122053-102419/boot/) |
| ECO-01 | PASS | 三时段、三次轮换和八种林地记录组合排除访客 | 地图不自然刷出欧亚鸲，调查界面仍可记录该访客 | TEST ECO-01 PASS | `python3 scripts/test.py --case ECO-01` | [日志](run-20270102-122053-102419/boot/) |
| ECO-02 | PASS | 靠近栖点惊飞、离开、等待并返回 | 1800 帧内保持惊飞鸟身份，到期清零，再次接近时观察目标一致 | TEST ECO-02 PASS | `python3 scripts/test.py --case ECO-02` | [日志](run-20270102-122053-102419/boot/) |
| ECO-03 | PASS | 三十九种鸟的图鉴标注与游戏难度 | 逐条匹配游戏内 LC 至 CR 标签，游戏难度四档独立存在 | TEST ECO-03 PASS | `python3 scripts/test.py --case ECO-03` | [日志](run-20270102-122053-102419/boot/) |
| ECO-04 | PASS | 时段、鸟种、动作与准备时间 | 鸣唱、休息、觅食、短飞对应 8、10、6、7 格，节奏变化不消耗随机数 | TEST ECO-04 PASS | `python3 scripts/test.py --case ECO-04` | [日志](run-20270102-122053-102419/boot/) |
| FIELD-01 | PASS | 连拍额外体力及普通拍摄回退 | 三点体力时连拍不足仍可普通拍摄，四点时一段连拍扣四点并记录印章 | TEST FIELD-01 PASS | `python3 scripts/test.py --case FIELD-01` | [日志](run-20270102-122053-102419/boot/) |
| FIELD-02 | PASS | 过境鸟群、暗角拒拍、方向提示与再次调查 | 鸟群仅加三分，望远镜暗角不可拍，按提示可见，重访从熟悉位置开始 | TEST FIELD-02 PASS | `python3 scripts/test.py --case FIELD-02` | [日志](run-20270102-122053-102419/boot/) |
| BOOT-01 | PASS | 启动系统，读取 PL011 | BOOT 标记，内核自测失败数 0 | 164 / 164 assertions, failures=[], unregistered=[] | `python3 scripts/test.py --case BOOT-01` | [日志](run-20270102-122053-102419/boot/) |
| GBA-01 | PASS | QMP Enter、Z 经 PL050 进入 ROM | 实际观察后 score>0、seen>0、无 VM fault | {'us': 9521367, 'ins': 27972302, 'audio': 199352, 'loops': 14421, 'frames': 81, 'playing': 1, 'track': 1, 'trackpos': 174911, 'effects': 18, 'switches': 1, 'fxdrop': 0, 'fxstart': 18, 'fxdone': 18, 'snapshot': 0, 'fault': 0, 'kq': 0, 'iq': 0, 'krd': 1, 'kmask': 0, 'phase': 5, 'habitat': 0, 'energy': 8, 'day': 1, 'score': 6, 'seen': 1} | `python3 scripts/test.py --case GBA-01` | [日志](run-20270102-122053-102419/play/) |
| INPUT-02 | PASS | 发送未映射的 V 键 | 分数、体力、按键计数和观察记录不变 | {'us': 10521387, 'ins': 31158757, 'audio': 221463, 'loops': 16033, 'frames': 85, 'playing': 1, 'track': 1, 'trackpos': 197022, 'effects': 19, 'switches': 1, 'fxdrop': 0, 'fxstart': 19, 'fxdone': 19, 'snapshot': 0, 'fault': 0, 'kq': 0, 'iq': 0, 'krd': 1, 'kmask': 0, 'phase': 1, 'habitat': 0, 'energy': 8, 'day': 1, 'score': 6, 'seen': 1} | `python3 scripts/test.py --case INPUT-02` | [日志](run-20270102-122053-102419/play/) |
| INPUT-01 | PASS | QMP 发送右方向键 | KEYINPUT 经客体指令读取后改变栖息地 | {'us': 11521499, 'ins': 34305377, 'audio': 243612, 'loops': 17627, 'frames': 89, 'playing': 1, 'track': 1, 'trackpos': 219171, 'effects': 21, 'switches': 1, 'fxdrop': 0, 'fxstart': 21, 'fxdone': 21, 'snapshot': 0, 'fault': 0, 'kq': 0, 'iq': 0, 'krd': 1, 'kmask': 0, 'phase': 1, 'habitat': 1, 'energy': 8, 'day': 1, 'score': 6, 'seen': 1} | `python3 scripts/test.py --case INPUT-01` | [日志](run-20270102-122053-102419/play/) |
| SNAP-03 | PASS | F5、继续观察加分、F9 | 恢复先前分数；音乐不回退 | {'us': 16523557, 'ins': 36906265, 'audio': 353860, 'loops': 25444, 'frames': 122, 'playing': 1, 'track': 1, 'trackpos': 329419, 'effects': 27, 'switches': 1, 'fxdrop': 0, 'fxstart': 27, 'fxdone': 27, 'snapshot': 1, 'fault': 0, 'kq': 0, 'iq': 0, 'krd': 1, 'kmask': 0, 'phase': 1, 'habitat': 1, 'energy': 8, 'day': 1, 'score': 6, 'seen': 1} | `python3 scripts/test.py --case SNAP-03` | [日志](run-20270102-122053-102419/play/) |
| DISPLAY-01 | PASS | QMP 从 PL110 screendump | 640×480 PPM，像素内容非单色 | screen.ppm: 921615 bytes | `python3 scripts/test.py --case DISPLAY-01` | [日志](run-20270102-122053-102419/play/) |
| GBA-02 | PASS | X 前进三天结算，再 Enter | 进入结算，新局恢复第 1 天和零分 | end={'us': 24526500, 'ins': 62645926, 'audio': 530337, 'loops': 38289, 'frames': 148, 'playing': 1, 'track': 1, 'trackpos': 56805, 'effects': 27, 'switches': 1, 'fxdrop': 0, 'fxstart': 27, 'fxdone': 27, 'snapshot': 1, 'f … 'fxdrop': 0, 'fxstart': 27, 'fxdone': 27, 'snapshot': 1, 'fault': 0, 'kq': 0, 'iq': 0, 'krd': 1, 'kmask': 0, 'phase': 1, 'habitat': 0, 'energy': 9, 'day': 1, 'score': 0, 'seen': 0} | `python3 scripts/test.py --case GBA-02` | [日志](run-20270102-122053-102419/play/) |
| AUDIO-02 | PASS | P 暂停时操作游戏，再 P 恢复 | 暂停窗口 RMS<5，恢复 RMS>100，游戏继续执行 | mute_rms=0.00, resumed_rms=1960.4, game_progress=True | `python3 scripts/test.py --case AUDIO-02` | [日志](run-20270102-122053-102419/play/) |
| AUDIO-01 | PASS | 记录同场景实际声卡 WAV | 正常播放段每 200ms 窗口 RMS>100；输入期间指令和音频计数增长 | minimum_window_rms=193.9, windows=76, rate=44100, channels=2, audio_delta=485372 | `python3 scripts/test.py --case AUDIO-01` | [日志](run-20270102-122053-102419/play/) |
| STRATEGY-01 | PASS | 浏览湿地，记录斑嘴鸭和白鹭，浏览别处再回来 | 浏览免费；两次费用分别 2、3；警觉为 2，浏览不会重置 | phase=1, region=0, day=1, time=0, score=10, energy=4, seen=24, observations=2, alert=2, location=1, focus_ticks=72, focus_misses=0, focus_stage=0, follow_left=0, stamps=0, habitat=1, selection=1 | `python3 scripts/test.py --case STRATEGY-01` | [日志](run-20270102-122053-102419/strategy/) |
| FOCUS-01 | PASS | 按住 Z 进入对焦，等待动画并采样四帧 | 光标持续移动，对焦条保持可见；不自动记录或产生失误，体力仍为 9 | phase=4, region=0, day=1, time=0, score=0, energy=9, seen=0, observations=0, alert=0, location=0, focus_ticks=28, focus_misses=0, focus_stage=0, follow_left=0, stamps=0, habitat=0, selection=0; dark_bar_pixels=[12075, 12075, 12200, 12200] | `python3 scripts/test.py --case FOCUS-01` | [日志](run-20270102-122053-102419/focus/) |
| FOCUS-02 | PASS | 无失误取消、三次故意失误、一次失误后取消 | 分别扣 0、1、1 点体力；没有新记录、移动或警觉变化 | phase=1, region=0, day=1, time=0, score=0, energy=7, seen=0, observations=0, alert=0, location=0, focus_ticks=8, focus_misses=1, focus_stage=0, follow_left=0, stamps=0, habitat=0, selection=0 | `python3 scripts/test.py --case FOCUS-02` | [日志](run-20270102-122053-102419/focus/) |
| FOCUS-03 | PASS | 对焦中 F5，失误后 F9，再在绿区锁定 | 恢复失误前进度并可完成观察，体力为 8、seen=1 | phase=1, region=0, day=1, time=0, score=6, energy=8, seen=1, observations=1, alert=1, location=0, focus_ticks=72, focus_misses=0, focus_stage=0, follow_left=0, stamps=0, habitat=0, selection=0 | `python3 scripts/test.py --case FOCUS-03` | [日志](run-20270102-122053-102419/focus/) |
| FOCUS-04 | PASS | 对焦条从远处移入绿区，比较实际 PL110 截图 | 鸟的像素显著变化，费用面板不变，不自动记录 | bird_pixel_difference=1505720.0, panel_unchanged=True | `python3 scripts/test.py --case FOCUS-04` | [日志](run-20270102-122053-102419/focus/) |
| HAPPY-01 | PASS | 成功后按其他键、保存开心动画、等待结束后恢复 | 分数和体力只结算一次，不跳天，快照恢复开心动画并正常结束 | phase=1, region=0, day=1, time=0, score=6, energy=8, seen=1, observations=1, alert=1, location=0, focus_ticks=72, focus_misses=0, focus_stage=0, follow_left=0, stamps=0, habitat=0, selection=0 | `python3 scripts/test.py --case HAPPY-01` | [日志](run-20270102-122053-102419/focus/) |
| MAP-01 | PASS | 从标题走到南汇观鸟人身旁，交谈，翻图鉴，再返回地图 | 人物位置、对话、页码和返回地点正确 | player 2,4 -> 3,4; region 0 | `python3 scripts/test.py --case MAP-01` | [日志](run-20270102-122053-102419/map/) |
| GUIDE-01 | PASS | 标题进入换装，逐行更换发型、遮阳帽、上衣和裤子；看完手册两页；走到向导旁完成六回合对话，方向键选择第二个回复，谈完进入调查 | 换装选择生效，手册页码前进后退，对话从第 1 回合走到第 6 回合，回复与分支记录正确，调查页自动定位到白鹭；整个流程音效计数持续增长 | outfit=1,1,2,1; talk=0; field=1,1; effects=0->23 | `python3 scripts/test.py --case GUIDE-01` | [日志](run-20270102-122053-102419/onboarding/) |
| SAVE-01 | PASS | Esc 打开暂停菜单，存到第 3 个存档位，再读取并继续 | 存档位标记为已用，读档后分数、体力和记录与保存前一致 | score=0->0; slot2=0x80010000 | `python3 scripts/test.py --case SAVE-01` | [日志](run-20270102-122053-102419/save_menu/) |
| SAVE-02 | PASS | 暂停菜单选择回到标题并按 Enter 放弃本次进度 | ROM 重启到标题，分数与记录清零 | 0 | `python3 scripts/test.py --case SAVE-02` | [日志](run-20270102-122053-102419/save_menu/) |
| FLIGHT-01 | PASS | 在飞鸟尚未入框时试拍，再用方向键追鸟，框绿后锁定并命中快门 | 入框前无法拍成，锁定后鸟继续移动，最终只结算一次 | framed at 66,35; score=6, energy=8 | `python3 scripts/test.py --case FLIGHT-01` | [日志](run-20270102-122053-102419/flight/) |
| TRACK-01 | PASS | 第一天锁定白鹭，F5 保存，等待超时，再用 F9 恢复并拍成 | 锁定免费，超时扣 1，恢复原追焦进度后按正常费用拍成 | track_left=83, escaped_energy=8, restored_left=82, success_energy=6 | `python3 scripts/test.py --case TRACK-01` | [日志](run-20270102-122053-102419/field_assignment/) |
| ASSIGN-01 | PASS | 拍当天指定白鹭，整次零失误，最终快门命中两格金区，随后再次尝试记录 | 第一天印章只记一次，8 分，余 6 体力 | stamps=1, score=8, seen=16 | `python3 scripts/test.py --case ASSIGN-01` | [日志](run-20270102-122053-102419/field_assignment/) |
| ASSIST-01 | PASS | 在成就册逐个输入十二键秘籍，旅行后再输入一次 | 自由旅行开启后可越过进度，关闭后回到已开放范围，过程中不凭空增加成就或通关记录 | 0 | `python3 scripts/test.py --case ASSIST-01` | [日志](run-20270102-122053-102419/exploration/) |
| REGION-AUDIO-01 | PASS | 同区换站，跨其余三区，静音后恢复快照 | 依次为 1/2/3/4，区内不重启，恢复到曲目 2 且静音进度冻结 | [1, 2, 3, 4] | `python3 scripts/test.py --case REGION-AUDIO-01` | [日志](run-20270102-122053-102419/exploration/) |
| AUDIO-08 | PASS | 关闭音效，依次访问标题、辽宁及其收音机、南汇、福建、四川和码头，比对 PL041 录音与七首原曲 | 左右通道相同，每首 16 个不同时间的 512 采样块至少 12 个与对应曲目匹配，指令和音频持续推进 | 512-sample matches per track (16 blocks each)={0: 16, 4: 16, 6: 16, 1: 16, 2: 16, 3: 16, 5: 16} | `python3 scripts/test.py --case AUDIO-08` | [日志](run-20270102-122053-102419/score_identity/) |
| SNAP-07 | PASS | 在向导第二种回复上快照，改选并静音后读取，再完成对话 | 恢复选择页和第二种回复，音乐与音效仍关闭，推荐白鹭且尚未拍摄 | page=2, reply=1, mute=3, target=4 | `python3 scripts/test.py --case SNAP-07` | [日志](run-20270102-122053-102419/bookmarks/) |
| SNAP-08 | PASS | 从调查暂停进入换装，改发型并快照，再换发型及音效开关，读回后逐层退出 | 恢复发型与换装行，保留当前音效开关，退出后调查仍有 9 点体力且没有多记照片 | row=1, hair=1->2->1, mute=1, phase=1 | `python3 scripts/test.py --case SNAP-08` | [日志](run-20270102-122053-102419/bookmarks/) |
| RES-02 | PASS | 同一临时 RAM 重复启动、短文件、目录及缺失路径，再模拟 QEMU 启动失败 | 六次拒绝，短文件不变，原实例继续接收按键和播放音乐，释放锁后正常重启 | rejected=6, short file intact=True, owner audio=22957->44927, reopened=True | `python3 scripts/test.py --case RES-02` | [日志](run-20270102-122053-102419/launch/) |
| IMPORT-07 | PASS | 在临时旧档中制造跨槽覆盖、请求字截断和槽号不符，从封面逐个读档 | 仅首槽可导入，后三槽拒绝，旧档四槽字节和正常进度保持正确 | slots=[1, 3, 3, 3], recovered atlas=1690, original bank unchanged=True | `python3 scripts/test.py --case IMPORT-07` | [日志](run-20270102-122053-102419/legacy_edges/) |
| PERSIST-02 | PASS | 用游戏菜单存满四槽，在覆盖确认前、写入中点及提交后分别关闭并重启 QEMU | 确认前四槽不变，半写槽被拒绝，其余三槽逐字节不变，修复后重启可恢复新生境 | watchpoint=0x10c0000, stop=debug, interrupted=[2147549184, 3, 2147549184, 2147549184], unaffected=3/3, reloaded habitat=1 | `python3 scripts/test.py --case PERSIST-02` | [日志](run-20270102-122053-102419/interrupted_save/) |
| IMPORT-06 | PASS | 分别导入两版手记存档 | 继承照片、收藏、队伍、四季和赴约，补回交谈和礼物，清除临时操作状态 | {'friends_0': 7, 'friends_1': 2, 'squad': 30, 'favorite': 1, 'first_photo': 1, 'best_photo': 1, 'photo_0': 15, 'behavior_0': 8, 'origin_0': 1, 'visits_0': 2, 'seasonal_0': 1, 'record_count': 1, 'trail_mode': 1}, second controls=[0, 0, 0] | `python3 scripts/test.py --case IMPORT-06` | [日志](run-20270102-122053-102419/menu/) |
| TRACK-03 | PASS | 标题读档和码头组队的临时页面音乐 | 打开和返回曲号保持 0 或 5，切换数不增加 | title=[(0, 0), (0, 0), (0, 0)] port=[(5, 2), (5, 2), (5, 2)] | `python3 scripts/test.py --case TRACK-03` | [日志](run-20270102-122053-102419/menu/) |
| INPUT-06 | PASS | P、M、F5、F9、F10 连续按下再释放 | 每次长按只执行一次，松开再按可再次执行 | {'p': (1, 2), 'm': (1, 2), 'f5': (1, 2), 'f9': (1, 2), 'f10': (1, 2)} | `python3 scripts/test.py --case INPUT-06` | [日志](run-20270102-122053-102419/menu/) |
| GUIDE-05 | PASS | 南汇拍过欧亚鸲后找向导约拍，提前拍摄 | 候补为白头鹎，黎明拍摄不会冒领奖励，可重新预约 | slot=2 seen=3 friends=1 flags=4 | `python3 scripts/test.py --case GUIDE-05` | [日志](run-20270102-122053-102419/quit/) |
| SAFE-05 | PASS | 拍摄后取消退出，再保存退出并重启读档 | 取消保留两次拍摄，重启后恢复分数、相片和调查进度 | {'score': (10, 10), 'seen': (3, 3), 'energy': (5, 5), 'photo_0': (14, 14), 'record_count': (2, 2)} | `python3 scripts/test.py --case SAFE-05` | [日志](run-20270102-122053-102419/quit/) |
| BOOK-03 | PASS | 首拍后在手记置顶，逐页浏览，开启循声，保存并重启加载。 | 五页画面不同，照片、置顶和模式持久化。 | pages=5, print=6, favorite=1, trail=1 | `python3 scripts/test.py --case BOOK-03` | [日志](run-20270102-122053-102419/prints/) |
| SAFE-03 | PASS | 从封面取消读档，再读有效槽，尝试重复 A、B 取消和 Enter 覆盖。 | 整槽取消前后字节一致，只有确认后能写入。 | title returned, A twice blocked, unchanged=True, Enter accepted | `python3 scripts/test.py --case SAFE-03` | [日志](run-20270102-122053-102419/prints/) |
| TRAIL-02 | PASS | 读回循声存档，选择未拍鸟，尝试直接按 A，再校准方向。 | 初始不能跳过，移动后可观察。 | phase=6, solved=1 | `python3 scripts/test.py --case TRAIL-02` | [日志](run-20270102-122053-102419/prints/) |
| CREW-02 | PASS | 导入前版 ROM 的 12 名签约者样本，三页名册，替换首位后登船。 | 12 人保留，四人掩码 30，无伪造照片。 | pages=3, crew=4095, squad=30, prints=0 | `python3 scripts/test.py --case CREW-02` | [日志](run-20270102-122053-102419/team/) |
| PERCH-03 | PASS | 南汇码头向右走到 10,1，等待惊飞后逐像素比对标题。 | 前 16 行一致，惊飞计时已启动。 | same=True, flight timer=1678 | `python3 scripts/test.py --case PERCH-03` | [日志](run-20270102-122053-102419/clocks/) |
| CLOCK-01 | PASS | 第一航段三次 F5，等 2.1 秒后 F9，按恢复实际耗时校正。 | 无旧时钟追赶，每次偏差小于 24 步。 | saved, later, restored, excess=[(85, 212, 93, -4.5), (96, 223, 105, -3.3), (108, 235, 118, -2.4)] | `python3 scripts/test.py --case CLOCK-01` | [日志](run-20270102-122053-102419/clocks/) |
| VOYAGE-05 | PASS | 跳至第三航段保存，结算另存，读取第三航段。 | 摘要为第三段与已结算，读回仍为第三段。 | day=3, report=15, loaded=3 | `python3 scripts/test.py --case VOYAGE-05` | [日志](run-20270102-122053-102419/clocks/) |
| INPUT-03 | PASS | 注入未映射键（f13/sysrq/kp_comma/f24） | `input_count` 不变、phase 不变、fault=0 | input_count 5->5 | `python3 scripts/test.py --case INPUT-03` | [日志](run-20270102-122053-102419/input_edges/) |
| INPUT-04 | PASS | 25 个按键快速交替后等待释放 | 虚拟机继续执行，队列清空、无残留按键或故障 | phase=2 ins_delta=5693660 | `python3 scripts/test.py --case INPUT-04` | [日志](run-20270102-122053-102419/input_edges/) |
| PAUSE-01 | PASS | Esc 连续 8 次往返暂停 | phase 13↔1，trackpos 单调不减，fault=0 | trackpos=[43243, 43243, 65458, 65458, 87419, 87419, 109626, 109626] | `python3 scripts/test.py --case PAUSE-01` | [日志](run-20270102-122053-102419/pause_edges/) |
| AUDIO-05 | PASS | P 静音 1.2 s 后恢复，各录 1.2 s | 静音窗口录音 RMS<5；恢复后 RMS>200，playing 回到 1 | rms muted=0.0 loud=2275.5; playing back at 1 | `python3 scripts/test.py --case AUDIO-05` | [日志](run-20270102-122053-102419/audio_edges/) |
| TRACK-02 | PASS | 测试模式远行 3/6/0 号省 | track 依次为 2/3/1 | tracks={3: 2, 6: 3, 0: 1} | `python3 scripts/test.py --case TRACK-02` | [日志](run-20270102-122053-102419/track_edges/) |
| SAVE-03 | PASS | 空槽读档 | 拒绝载入，分数、体力和记录不变，返回暂停菜单后清除读档错误 | error=1->0 screen=2 score=0->0 energy=9->9 | `python3 scripts/test.py --case SAVE-03` | [日志](run-20270102-122053-102419/save_edges/) |
| GUIDE-02 | PASS | 首次走图自动读手册，之后用 Enter 开关成就页 5 次 | 每次 B 都回地图，fault=0 | cycles=5 phase=7 | `python3 scripts/test.py --case GUIDE-02` | [日志](run-20270102-122053-102419/guide_edges/) |
| RESET-01 | PASS | 连续两次退回标题再开新档 | 分数归零、phase=0、无 fault | phase=0 score=0 | `python3 scripts/test.py --case RESET-01` | [日志](run-20270102-122053-102419/reset_edges/) |
| RES-01 | PASS | 边连按键边远行两次 | loops 增长、kq=0、iq=0、fault=0 | loops 3170->20936 kq=0 iq=0 phase=7 | `python3 scripts/test.py --case RES-01` | [日志](run-20270102-122053-102419/resource_storm/) |
| AUDIO-03 | PASS | 暂停菜单反复切换 MUSIC 并核对驱动 | 静音位依次为 1/0/1/0，实际播放开关同步且无故障 | audio_off=[1, 0, 1] settle=[0.71, 0.76, 0.71]s fault=0 | `python3 scripts/test.py --case AUDIO-03` | [日志](run-20270102-122053-102419/audio_toggle/) |
| SAVE-04 | PASS | 同一存档连续读两次（真实读档路径） | 两次状态完全一致，槽位仍标记已用，无故障 | slot2=0x80010000 score=0/0 energy=9/9 seen=0/0 | `python3 scripts/test.py --case SAVE-04` | [日志](run-20270102-122053-102419/save_repeat/) |
| SOAK-01 | PASS | 240 次伪随机按键后回图（含反复进出页面） | 内核不卡死、按键/中断队列清零、指令持续增长 | elapsed=61.0s phase=7 ins=3196308->109118654 kq=0 iq=0 fault=0 | `python3 scripts/test.py --case SOAK-01` | [日志](run-20270102-122053-102419/soak/) |
| MIX-01 | PASS | 在暂停页交替按 P、M、P、M | 菜单静音位依次为 1/3/2/0，音乐最终开启 | audio_off=[1, 3, 2, 0], playing=1 | `python3 scripts/test.py --case MIX-01` | [日志](run-20270102-122053-102419/switches/) |
| MIX-02 | PASS | 只关闭音效后移动三行，再打开并反向移动 | 关闭时音效计数冻结，开启后增长，音乐采样持续增长 | effects=[5, 5, 8], audio=[133163, 155294, 177652] | `python3 scripts/test.py --case MIX-02` | [日志](run-20270102-122053-102419/switches/) |
| SNAP-05 | PASS | 冷启动时按 F9 | 串口报告 EMPTY，仍处标题，无快照或故障 | phase=0, snapshot=0 | `python3 scripts/test.py --case SNAP-05` | [日志](run-20270102-122053-102419/utilities/) |
| HUD-01 | PASS | 在场景中按两次 F10，截取 PL110 下方监视栏 | 监视栏出现再完全消失，游戏仍在调查阶段 | changed_bbox=(2, 3, 541, 10), restored=True | `python3 scripts/test.py --case HUD-01` | [日志](run-20270102-122053-102419/utilities/) |
| INPUT-05 | PASS | 同时按 A/Z、B/X、Tab/右 Shift、两种 Enter，逐个释放 | 松开第一个键后的掩码为 1/2/4/8，全部松开后归零 | held masks=[1, 2, 4, 8], released=0 | `python3 scripts/test.py --case INPUT-05` | [日志](run-20270102-122053-102419/utilities/) |
| PERSIST-01 | PASS | 四个不同调查状态依次写入四槽，关闭 QEMU，重启后逆序读取 | 空白启动无伪存档，四组状态与摘要持久且互不覆盖，临时快照消失 | saved={0: (0, 0, 1, 6, 1, 8, 1, 1), 1: (1, 0, 1, 6, 1, 8, 1, 1), 2: (1, 0, 2, 6, 1, 9, 1, 1), 3: (1, 1, 2, 6, 1, 9, 1, 1)}, loaded={3: (1, 1, 2, 6, 1, 9, 1, 1), 2: (1, 0, 2, 6, 1, 9, 1, 1), 1: (1, 0, 1, 6, 1, 8, 1, 1), 0: (0, 0, 1, 6, 1, 8, 1, 1)}, summary=[2153840641, 2153840641, 2153906177, 2153906177], snapshot=0 | `python3 scripts/test.py --case PERSIST-01` | [日志](run-20270102-122053-102419/persistence/) |
| PAGES-01 | PASS | 从封面领取火尾绿鹛，重复打开 ABOUT，再由暂停菜单查看收藏 | 仅首次弹出奖励卡，重复查看保留唯一礼物，退出返回暂停菜单 | gift=1, slot=12, return=13 | `python3 scripts/test.py --case PAGES-01` | [日志](run-20270102-122053-102419/pages/) |
| PAGES-02 | PASS | 路线册连续上下各翻 8 次，逐帧检查标题和光标 | 16 个目标行正确且标题区域稳定，光标区域有变化 | [1, 2, 3, 4, 5, 6, 7, 8, 7, 6, 5, 4, 3, 2, 1, 0] | `python3 scripts/test.py --case PAGES-02` | [日志](run-20270102-122053-102419/routes/) |
| VOYAGE-01 | PASS | 经南汇码头登船，采样 3 秒并向左右平移 | 曲目 5，计时约 60 tick/s，左右方向改变镜筒位置 | 180 ticks / 3.000s, pan=[48, 12], track=5 | `python3 scripts/test.py --case VOYAGE-01` | [日志](run-20270102-122053-102419/sea/) |
| VOYAGE-02 | PASS | 海面暂停后继续，跳过前两场，让夜场自然结束 | 暂停时计时冻结，第三场自动进入结算，零记录无船铃和航程成就，无虚拟机故障 | paused=257, night=14.77s, phase=2, badges=0 | `python3 scripts/test.py --case VOYAGE-02` | [日志](run-20270102-122053-102419/sea/) |
| LOOP-01 | PASS | 使用实际 PL041 录音，等待同一首曲目自然经过循环点 | 曲目不切换、播放位置回绕，跨界声音有效且游戏响应按键 | pos=373660->14769, RMS=2010.7, switches=1 | `python3 scripts/test.py --case LOOP-01` | [日志](run-20270102-122053-102419/loop/) |
| PICK-01 | PASS | 选中上海访客，再浏览湿地和返回，截取同一鸟像区域 | 选到斑嘴鸭时鸟像改变，返回访客时恢复且分数未变 | changed pixels=47916/47916, score=0 | `python3 scripts/test.py --case PICK-01` | [日志](run-20270102-122053-102419/pick/) |
| CASE-01 | PASS | 正常拍成南汇三种鸟、完成八轮告别、关闭礼物卡，从暂停页和图鉴找回赠礼并试戴 | 潮汐胸针只授予一次，无需移动即可返回地图，胸针可以摘戴 | {'flags': 1, 'pin': 1, 'restored_pixels': 0.995} | `python3 scripts/test.py --case CASE-01` | [日志](run-20270102-122053-102419/reward/) |
| MIX-03 | PASS | 暂停页关闭音乐，测静音、三次移动选项、同时关闭音效并重复移动的声卡输出 | 两段安静窗口 RMS 小于 5，独立音效 RMS 大于 40，背景曲位置不动 | RMS=0.00, 943.21, 0.00, trackpos=43962->43962 | `python3 scripts/test.py --case MIX-03` | [日志](run-20270102-122053-102419/fx_wave/) |
| PAGES-03 | PASS | 从南汇按 Tab 打开图鉴，翻至第七页并回绕，再用 Enter 打开成就翻至第五页并回绕 | 画面区分图鉴七页、成就五页，正反向回绕时页号与起始画面一致 | frame hashes={'atlas_page': ['577bcd3ca', '976163a55', 'cfede7e42', '69a842d5c', '3e306b08c', '921e4e4d9', '8945b41aa'], 'badge_page': ['1449a2366', 'bba7da55d', '6791f0afa', '786f56192', 'e943afa85']}, both wraps identical | `python3 scripts/test.py --case PAGES-03` | [日志](run-20270102-122053-102419/last_pages/) |
| IMPORT-01 | PASS | 用合成 v2、损坏 v2、未知版本和空槽启动，进入读档页 | 四行分别显示可导入、损坏、其他版本和空白 | v2/damaged/foreign/empty=[1, 3, 4, 0] | `python3 scripts/test.py --case IMPORT-01` | [日志](run-20270102-122053-102419/import/) |
| IMPORT-02 | PASS | 取消旧档导入再确认，检查应用状态 | 收藏、衣服、解锁保留，旧鸟位按身份过滤，恢复到地图且单程清零 | {'phase': 7, 'region': 1, 'unlocked': 2, 'reward_flags': 3, 'pin': 1, 'atlas_seen': 1690, 'clean_count': 8, 'flight_count': 4, 'day': 1, 'score': 0, 'seen': 0, 'assist': 0, 'gender': 1, 'shirt': 3, 'region_seen_0': 146} | `python3 scripts/test.py --case IMPORT-02` | [日志](run-20270102-122053-102419/import/) |
| IMPORT-03 | PASS | 取消覆盖旧槽，另存第四槽并在第二次启动读取 | 新档可用，旧槽字节不变 | atlas=1690, map=1, original slot unchanged=True | `python3 scripts/test.py --case IMPORT-03` | [日志](run-20270102-122053-102419/import/) |
| IMPORT-05 | PASS | 导入含两份礼物和两站交谈的 v2 日志 | 两个地区均恢复 TALK 和 GIFT，不补发 MEET UP | [3, 3, 0] | `python3 scripts/test.py --case IMPORT-05` | [日志](run-20270102-122053-102419/import/) |
| REPLAY-01 | PASS | 拍摄欧亚鸲后按 Enter，测试重复、取消与确认 | 取消保留 6 分，确认后本轮归零、本站和图鉴仍为 1 | score=6->6->0, trip=0, site=1 | `python3 scripts/test.py --case REPLAY-01` | [日志](run-20270102-122053-102419/restart/) |
| VOYAGE-03 | PASS | 码头第 3 页切换内港和外海后出发，航行中 Enter 确认并取消。 | 航线选择有画面差异，发船才提交选项，确认中时钟冻结，取消保留外海。 | route=0->1, clock=8->8, phase=15 | `python3 scripts/test.py --case VOYAGE-03` | [日志](run-20270102-122053-102419/marks/) |
| VOYAGE-04 | PASS | 外海三段逐段等鸟进入镜心，按 A 记录后 B 换段。 | 分段累计 1/2/3，第二段只发一次船铃，第三段点亮通关位和成就。 | legs/gift/pings/clear=[(1, 0, 0, 0), (2, 1, 1, 0), (3, 1, 1, 1)], badges=0x10001 | `python3 scripts/test.py --case VOYAGE-04` | [日志](run-20270102-122053-102419/marks/) |
| VOYAGE-06 | PASS | 选择外航后回看并再次出发 | 第六页与实际航线均保持外航 | page=5 reply=1 route=1 | `python3 scripts/test.py --case VOYAGE-06` | [日志](run-20270102-122053-102419/marks/) |
| IMPORT-04 | PASS | 读取上一版校验正确、校验损坏、未知 ROM、空白四种 v3 槽并导入第一个。 | 槽状态依次为 2/3/4/0，导回辽宁和十二站通关，不附送音乐和辅助模式。 | status=[2, 3, 4, 0], map=11, cleared=4095 | `python3 scripts/test.py --case IMPORT-04` | [日志](run-20270102-122053-102419/radio/) |
| RADIO-01 | PASS | 在辽宁领收音机，关闭音效采样音乐，再往返吉林和辽宁。 | 曲号按 4→6→4→6 切换，PL041 新曲进度递增，末秒 RMS 大于 100。 | tracks=4->6->4->6, position=41357->85470, rms=1968.8 | `python3 scripts/test.py --case RADIO-01` | [日志](run-20270102-122053-102419/radio/) |
| COLLECT-01 | PASS | 无辅助键盘走完南汇三天，依次拍摄鸟位 0、4、8 / 6、1、3、7 / 2、5，每天完成委托并核对体力 | 体力依次剩 1、0、1，三枚印章，九种均收录，76 分，进入结算且无故障 | days=3, energy=1/0/1, stamps=7, seen=511, score=76, phase=2, fault=0 | `python3 scripts/test.py --case COLLECT-01` | [日志](run-20270102-122053-102419/collection/) |
| LOOP-02 | PASS | 从测试路线到福建，关闭音效并连续记录曲目 2 的整个循环与衔接 | 保持同一曲目、计数前进、播放位置回绕，实际 WAV 各完整 200 毫秒窗口 RMS 均高于 100 | track=2, wraps=1, min RMS=171.29, windows=155, frames=705722 | `python3 scripts/test.py --case LOOP-02` | [日志](run-20270102-122053-102419/mountain/) |
