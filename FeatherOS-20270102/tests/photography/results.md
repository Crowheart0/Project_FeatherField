# 摄影专项实测

CAM-01 至 09 在自制内核里运行，CAM-10 使用相同的像素绘制代码执行原生逐像素比对。

|编号|测试目的和操作|预期|实测|单独运行|
|---|---|---|---|---|
| CAM-01 | 枚举合法时段、站点、停栖和飞行姿态，并逐一验证提示 | 39 种共 74 格，12 种只有 1 格，欧亚鸲 4 格，海鸟仅飞行 | PASS {'result': 'EXTRA CAM-01 PASS checks=3919 observed=74 failed_line=0'} | `python3 scripts/test.py --case CAM-01` |
| CAM-02 | 分别改变对焦、构图、时机、行为、追踪，覆盖星级分界 | 五项均可独立失分，每项至多 20，最高 100，临界星级正确 | PASS {'result': 'EXTRA CAM-02 PASS checks=388 observed=5 failed_line=0'} | `python3 scripts/test.py --case CAM-02` |
| CAM-03 | 四种行为分别记录，同分、低分和高分重拍，再将整机写盘读回 | 不重复授章，同分保留先拍，最佳更新，首次与置顶保持原图 | PASS {'result': 'EXTRA CAM-03 PASS checks=19 observed=13 failed_line=0'} | `python3 scripts/test.py --case CAM-03` |
| CAM-04 | 甲板固定等待、反向、末刻平移、顺向追踪、换鸟、离框 | 分数能区分追踪质量，换鸟清零，空按不记录 | PASS {'result': 'EXTRA CAM-04 PASS checks=5 observed=96 failed_line=0'} | `python3 scripts/test.py --case CAM-04` |
| CAM-05 | 失焦、取消、空相册逐种左右切换行为和尝试置顶 | 未拍不评分，跳过不可达姿态，能正常返回 | PASS {'result': 'EXTRA CAM-05 PASS checks=193 observed=39 failed_line=0'} | `python3 scripts/test.py --case CAM-05` |
| CAM-06 | 真实键盘拍摄欧亚鸲，查看详情、首张和置顶，保存后重启 | 评分分项合法，首张、置顶与相册一致，重启后分数及像素一致 | PASS {'components': [8, 14, 20, 20, 17], 'total': 79, 'frame': '8459624b25c5846e100391a58256209ade0c1375403d377623cdf45129f1cf1a'} | `python3 scripts/test.py --case CAM-06` |
| CAM-07 | 真实飞行抓拍，查看行为页，切换全部物种与缺失线索 | 拍到飞行，实际朝向入册，未拍的动作只有提示，能退出 | PASS {'components': [8, 12, 20, 20, 17], 'scene': 33566868, 'frame': '9da9db2cb505e5e01d5c8d020f549baf0a58f3c56b3b2f3b9818e0e6c135e37d'} | `python3 scripts/test.py --case CAM-07` |
| CAM-08 | 甲板实拍后结束航程，从图鉴进入评分，固定照片后再查看 | 海鸟仅有展翼，评分合法，固定后画面一致 | PASS {'components': [20, 13, 8, 20, 0], 'scene': 8312, 'frame': 'a25854520896c823eb15c696c12c79b97e22c72610ea30ee7eed23296e077c23'} | `python3 scripts/test.py --case CAM-08` |
| CAM-09 | 用升级前卡带标识构造旧相册并通过主菜单导入 | 保留原照片和行为，不虚构原始像素或分数 | PASS {'photo': 15, 'behavior': 8, 'score': None} | `python3 scripts/test.py --case CAM-09` |
| CAM-10 | 逐像素对照实际取景与回放，覆盖滤镜、镜像、天气、海面、展览 | 可见区除瞄准器外的画面一致，重复与切换物种无残留 | PASS {'result': '330 frames, 3960702 pixel matches, 324 exhibits'} | `python3 scripts/test.py --case CAM-10` |
