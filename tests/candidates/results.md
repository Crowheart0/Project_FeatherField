# Q01–Q40 补充测试实测表

通过 39 项，失败 0 项，部分验证 1 项，受阻 0 项，未执行 0 项。

运行全组用 `python3 scripts/test.py --candidates`。每项链接包含完整实测值及版本摘要。

| 编号 | 结果 | 测试目的与步骤 | 预期 | 实测摘要 | 单项命令 |
|---|---|---|---|---|---|
| [Q01](Q01.json) | PASS | 导入 v2 和各个支持的 v3 版本，礼物和对话各设空、部分、全部，查看向导页 | 对话与礼物逐站一致，未约拍不授予 MEET UP | 两种 v2 布局和六种 v3 卡带，空、部分、全量共 288 站核对 | `python3 scripts/test.py --case Q01` |
| [Q02](Q02.json) | PASS | 将已迁移但关系未恢复的状态另存、重启、再导入，完成一次约拍 | 可达满好感，首次效果仅触发一次，礼物和成就不重发 | 导入后另存、重启、重载与再次导入，关系 3→7，重复开关手记未重复发奖 | `python3 scripts/test.py --case Q02` |
| [Q03](Q03.json) | PASS | 无存档拍两种，Esc → ↑ → A，另测只换装、只置顶与刚保存 | 未保存时应能取消，取消前后相册、分数、预约和槽内容一致 | 四种取消退出均保持记录与槽位不变 | `python3 scripts/test.py --case Q03` |
| [Q04](Q04.json) | PASS | 在临时盘用四份不同存档覆盖其中一槽，分别在标记失效、复制中、提交后中断测试进程，重启读取 | 不接受残缺镜像，其他三槽不变。若实现双副本，再要求回退至最后一次完整保存 | 标记失效、复制中、写完三次重启，其他三槽字节完全一致 | `python3 scripts/test.py --case Q04` |
| [Q05](Q05.json) | PASS | 两实例同时申请一块临时盘，测试短文件、只读目录、限额不足、空间不足、路径含空格和逗号、进程异常结束 | 拦截并发写入，具体报错可理解，异常后可重新打开。原文件不被截短 | 全部资源异常按预期处理 | `python3 scripts/test.py --case Q05` |
| [Q06](Q06.json) | PASS | 南汇先拍欧亚鸲，再听默认向导建议，按 Tab 比较对话、手记和到时选鸟 | 提示的名字和时间均对应同一实际目标。没候选时不能无提示清除另一站预约 | 南汇补位白头鹎，预约槽 2，正午自动选中。空名单保护由同次启动 GUIDE-04 检查 | `python3 scripts/test.py --case Q06` |
| [Q07](Q07.json) | PASS | 预约正午白头鹎，在黎明提前拍、按时拍、错过、跨站、取消、读档后分别核对 | 时间规则文案与授予一致，预约不能无限残留，已拍目标有补救入口 | 预约、准时、提前、取消、跨站、读档及过期检查 {'early': [0, 1, 0, 0], 'noon': [0, 5, 1, 0], 'late': [0, 1, 2, 0], 'cancel': [0, 1, 0, 0], 'travel': [2, 1, 0, 1]} | `python3 scripts/test.py --case Q07` |
| [Q08](Q08.json) | PASS | 仅余 2 体力、1 通行证，接跨生境计划，连续拍湿地和开阔地最低费用鸟 | 仅推荐当前能完成的方案，或明确注明需回地图补领通行证 | EXTRA Q08 PASS checks=5 observed=0 failed_line=0 | `python3 scripts/test.py --case Q08` |
| [Q09](Q09.json) | PASS | 实测普通、金区、连拍、跨生境、警觉、连续偏好时段和不同地区返还，逐对比较预测与实际 | 保证可行与有条件可行分别显示，预测过程不改变真实体力与随机状态 | EXTRA Q09 PASS checks=4468 observed=30960 failed_line=0 | `python3 scripts/test.py --case Q09` |
| [Q10](Q10.json) | PASS | 选外航后回读第 4–7 页、再次前进、Enter 快速出航，对有无定向目标各做一次 | 回读不改变选择，真正改航线时才重置不兼容目标 | EXTRA Q10 PASS checks=24 observed=0 failed_line=0 | `python3 scripts/test.py --case Q10` |
| [Q11](Q11.json) | PASS | 两鸟等距、重合、局部遮挡、先后离场，LAN 在队和不在队各测一次 | A TRACK SHOT 出现后，目标不变的同一帧按 A 必得对应的章，只登记一只 | EXTRA Q11 PASS checks=40 observed=0 failed_line=0 | `python3 scripts/test.py --case Q11` |
| [Q12](Q12.json) | PASS | 对结果副本逐项清空音频、事件、图片，删除一条串口断言，再试替换同尺寸文件 | 每个依赖该证据的用例能定位缺失或损坏。缺少无关截图不能使纯规则用例失败 | 七种证据破坏均被拒绝，纯启动组无截图仍通过 | `python3 scripts/test.py --case Q12` |
| [Q13](Q13.json) | PASS | 枚举 39 种鸟的站点、合法时段和动作，分开计停栖、展翅、飞行 | 不可记录的行为不暗示待收集，显示分母等于可收集上限 | EXTRA Q13 PASS checks=544 observed=74 failed_line=0 / UI PASS | `python3 scripts/test.py --case Q13` |
| [Q14](Q14.json) | PASS | 重拍同种较差、同分、更优照片，跨站点、昼夜、海陆、置顶和读档 | 首拍地不丢，最佳照按约定更新，行为按位合并。编号 31、32、38 边界正确 | EXTRA Q14 PASS checks=8 observed=0 failed_line=0 | `python3 scripts/test.py --case Q14` |
| [Q15](Q15.json) | PASS | 循声静音，在 0、6、48、300 步分别找鸟，再比较单声和双声及好感加速 | 声音和文字方向不矛盾。等待自己入镜与手动寻鸟奖励符合设计 | 循声在四个等待区间举镜，长等待有声与静音 RMS [537.95, 0.0, 0.0] | `python3 scripts/test.py --case Q15` |
| [Q16](Q16.json) | PASS | 各地合法鸟位举镜，等 48 步，按方向提示寻找。边走边找再测一次 | 无镜外死角，辽宁预告后的起飞概率为 100%，其他地区没有被强制起飞 | EXTRA Q16 PASS checks=134401 observed=64512 failed_line=0 | `python3 scripts/test.py --case Q16` |
| [Q17](Q17.json) | PASS | 十二站地方章各做一组刚好成立和仅差一项的对照，含等待 47/48、零失误、金区端点和地点切换 | 只在满足时授予，一程一次，跨程保留，和日章、首领判定互不替代 | EXTRA Q17 PASS checks=72 observed=0 failed_line=0 | `python3 scripts/test.py --case Q17` |
| [Q18](Q18.json) | PASS | 日计划先拍后接、接后错拍、换计划、取消、同日多次尝试、跨天和重开 | 只记接取后的进度，成功加 4 分一次，切换或换日正确重置 | EXTRA Q18 PASS checks=12 observed=0 failed_line=0 | `python3 scripts/test.py --case Q18` |
| [Q19](Q19.json) | PASS | 同站连续重开和正常结束，分别完成四季飞行及十二地方章中的一项 | 明确重开是否推进季节，两项目标独立显示完成情况 | EXTRA Q19 PASS checks=24 observed=0 failed_line=0 / UI PASS | `python3 scripts/test.py --case Q19` |
| [Q20](Q20.json) | PASS | 比较队员人数 0/3/4/5/9/10/12，正反顺序调队、未满确认、B 取消、保存再读 | 只接受合法四人，不能选未签约者，取消不影响实队 | EXTRA Q20 PASS checks=1015 observed=990 failed_line=0 | `python3 scripts/test.py --case Q20` |
| [Q21](Q21.json) | PASS | 12 名队员逐人替换，固定鸟种、大小、时段和路线，测试各技能命中及未命中 | 逐项加分准确，提示技能可见，同组不同顺序收益一致，辅助模式不凭空得分 | EXTRA Q21 PASS checks=25 observed=16 failed_line=0 | `python3 scripts/test.py --case Q21` |
| [Q22](Q22.json) | PASS | 外航完成 0/1/2 次后查看目标页。全缺、只缺一只、已全收、换航线和重开 | 仅达标才解锁，首鸟只出现于约定航段，不直接填图鉴，也不污染夜航表 | EXTRA Q22 PASS checks=12 observed=0 failed_line=0 | `python3 scripts/test.py --case Q22` |
| [Q23](Q23.json) | PASS | 同种子比较固定按、最后一步平移、反向摇镜、持续跟随，含 17/18、23/24 步 | 操作门槛与教程一致，明确末步移动是否应得章。单个目标不得重复得章 | EXTRA Q23 PASS checks=40 observed=20 failed_line=0 | `python3 scripts/test.py --case Q23` |
| [Q24](Q24.json) | PASS | 穷举相邻走法，叠加错时、体力不足、全拍、通行证及重返地图状态 | 提示对象、价格和 A 的结果吻合，每处设施都有路线可到达 | EXTRA Q24 PASS checks=2798 observed=2616 failed_line=0 | `python3 scripts/test.py --case Q24` |
| [Q25](Q25.json) | PASS | 四个首领分别在首日、中途、最后一天达标，辽宁首领另比较起飞与停栖、准时等待和主动取消 | 普通通关条件没有被可选地方章改变，提前和迟到的失误不误授 | EXTRA Q25 PASS checks=32 observed=16 failed_line=0 | `python3 scripts/test.py --case Q25` |
| [Q26](Q26.json) | PASS | 无辅助从空档连续走完十二站、四首领、礼物和签约，中途存盘重启再出海 | 无需直接写状态，前沿连续，普通键位可完成，收集与音轨跨站保留 | 无辅助经键盘走完十二站，四首领、十二份赠礼和签约，重启后出海三段均有记录 | `python3 scripts/test.py --case Q26` |
| [Q27](Q27.json) | PASS | 庆祝时分别自然播完、A/B 跳过、Enter 询问后取消或出发。覆盖无照片、置顶、旧档、只通辽宁 | 展示真实数据，空相册可退出，展览不重复奖励，单站辅助通关不误报全旅程完成 | EXTRA Q27 PASS checks=36 observed=15 failed_line=0 / UI PASS | `python3 scripts/test.py --case Q27` |
| [Q28](Q28.json) | PASS | 标题、读档、取消、关于页、码头、组队、换装、暂停、礼物往返，记录曲号、曲位和切换次数 | 临时菜单继承背景音乐，真正换地区才按约定切换 | 标题、读档、关于、暂停、换装、礼物、码头及组队的曲号与曲位均正确 | `python3 scripts/test.py --case Q28` |
| [Q29](Q29.json) | PASS | P/M/F5/F9/F10 发多次按下再松开，对比三次完整按松，另测长按方向 | 系统开关和快照只触发期望次数，方向移动仍连续 | 五个热键均为长按一次、分按三次，地图长按右键移动 3 格 | `python3 scripts/test.py --case Q29` |
| [Q30](Q30.json) | PASS | A/Z/空格及 B/X 交叠按松，窗口失焦、重新获焦、暂停和 F9 时松键，试相反方向同时按 | 不吞关键释放，按键掩码回零，一次快门不重复结算 | GTK 焦点移出、移入，别名交叉、相反方向、暂停及快照释放均归零 | `python3 scripts/test.py --case Q30` |
| [Q31](Q31.json) | PASS | 秘籍两种左右顺序，29/30/31 步边界，错误后缀、换场、开启后进入锁区并关闭 | 时间边界与声明一致，失败不误开，关闭后位置合法且不跳过普通前沿 | EXTRA Q31 PASS checks=26 observed=0 failed_line=0 | `python3 scripts/test.py --case Q31` |
| [Q32](Q32.json) | PASS | 海上 419/420、599/600、855/899 步附近 F5，等待 0.2/2/20 秒再 F9，跨事件和结算 | 只计恢复后时间，事件、船铃、有效航段各一次，首帧不跨段 | 三种等待时间跨三个航段，快照、事件、有效段及船铃次数核对 | `python3 scripts/test.py --case Q32` |
| [Q33](Q33.json) | PASS | 在长 DMA、队员编辑、奖励卡、确认框、徽章提示、对焦倒计时中 F5/F9，重复两次 | 画面与状态一致，旧音效不重放，奖励与队员提交不重复 | 五种界面各恢复两次，另在长 DMA 剩余 63488 单元时保存，恢复两轮并比较图鉴像素 | `python3 scripts/test.py --case Q33` |
| [Q34](Q34.json) | PASS | 自制内核内构造接近微秒计时器回绕的起点，再进行跨 72 分钟会话 | 计时差按无符号回绕处理，串口、音乐、帧与输入持续推进 | {'virtual_s': 4340.94, 'accelerated': True, 'wall_s': 73.79, 'reports': 4085, 'before': {'us': 4294173076, 'ins': 60095170, 'audio': 29199917, 'loops': 31970, 'frames': 381, 'playi | `python3 scripts/test.py --case Q34` |
| [Q35](Q35.json) | PASS | 七曲各跨两次回绕，分别采集音乐独奏、音效独奏、两者叠加、全静音及恢复 | 正常播放无异常长静音，静音独立，回绕不出现明显峰值或卡顿，缺失样本不能算通过 | 七曲各回绕两次，逐段核对独奏、混合、全静音和恢复录音 | `python3 scripts/test.py --case Q35` |
| [Q36](Q36.json) | PASS | 音效队列拥塞时同时触发礼物、徽章、存档和全屏切换。采集输入到画面提交的中位数、95 分位及最大值 | 不吞掉释放，关键反馈优先，无长时间音频断流。按基线对比延迟 | 满队列时注入礼物和徽章，联动 F5 与图鉴翻转，16 次共 32 个高优先级音效进入声部，另记录普通按键延迟 | `python3 scripts/test.py --case Q36` |
| [Q37](Q37.json) | PASS | 连续采集路线切换、对话、成就、海平移、手记翻页与展览的已提交帧，再在实际 GTK 窗口复核 | 不黑屏、不撕裂、不复用上一个对象，文字与图层不互相覆盖 | 六场景逐帧核对 PL110 提交前的 600×400 像素与 GBA 快照，另取 GTK 客户区实图。范围限于虚拟显示设备。 | `python3 scripts/test.py --case Q37` |
| [Q38](Q38.json) | PASS | 对 39 个名称、学名、笔记，12 位向导、全部礼物、最大分数、空相册和短时闪动提示检查布局 | 不裁字、不叠字，灰度或静音条件仍能判断状态，键位提示对应当前页 | 扫描 833 页，布局与灰度检查异常 0 处，2047 大字正确显示 13/13，图册与返回提示 114/148，静音徽章提示 36 次 | `python3 scripts/test.py --case Q38` |
| [Q39](Q39.json) | PASS | 在目标 Linux 环境与最低支持的 QEMU 8.2 中各跑构建、单项和全量回归。比较单进程与三进程，断开可用音频后端再恢复 | 命令可复现，失败明确，分组与单项结果一致，不能误用旧二进制 | 4/4 版本与并发组合通过 | `python3 scripts/test.py --case Q39` |
| [Q40](Q40.json) | PARTIAL | 最终 ZIP 解压到新目录，核对清单与演示版本，重新从源码构建并执行测试，复查每个报告编号 | 不含个人存档和临时盘，卡带、内核、成绩、报告和视频来源可对应，缺项有明确错误 | 开发包清单、重建和全量测试通过，缺视频时严格提交被拒绝。未录制或核验新版演示。 | `python3 scripts/test.py --case Q40` |
