请接手我的操作系统课程项目《羽野手记》FeatherOS，继续用中文协作。仓库是 https://github.com/Crowheart0/Project_FeatherField 。先定位已有工程，若没有就用 Git 和 Git LFS 在 Ubuntu / WSL 里克隆。原电脑工程为 D:\files\OS\final\524030910003_王练文_Project\524030910003_王练文_Project 。不要用新克隆覆盖原目录。

先读 MIGRATION/CONTEXT.md、demand.txt、README.md、report.md、docs/play-guide.md、docs/photography.md、docs/postbook-test-plan.md 和 tests/verification/index.md。新克隆先 git lfs pull，再运行 python3 -B MIGRATION/verify.py --restore-dirs 验证原件。原有工作目录可能没有 MIGRATION，请以仓库中的交接文档补齐上下文。task_plan.md、findings.md、progress.md 和旧审查是历史资料。优先信当前代码、摘要和同版本实测。

核心要求是自制 ARM 内核在 QEMU 下实际运行原创 GBA 观鸟游戏和独立音乐。保留十二站、海上调查、地方鸟种和南汇特别来客欧亚鸲。最新版本已做 40 项补测、39 种鸟 74 个可收集行为、实景像素回放，以及对焦、构图、时机、行为、追踪各 20 分的星级评分和建议。不要重做已完成的功能。

先核实 245 项常规、40 项补测和 10 项摄影的原始结果。留意 Q39 跨版本 COLLECT-01 的金区日章时序风险，以及 Q40 缺新版视频的部分验证。用 /usr/bin/python3 scripts/verify_all.py --summary 检查报告。系统和设备功能必须用自制内核 QEMU 实测。改变实现后补编号、目的、操作、预期和实测，保留失败证据，勿降低断言或混用旧结果。

不要录制视频、付费、改写原 saves.bin、覆盖旧包或擅自发布。试玩和测试用 --ram 指向临时副本。优先独立完成任务，不要反复询问。若我未给出新需求，只需简短报告已核实的版本、剩余风险和建议下一步，等待我的下一条指令。
