# 实际测试记录

运行时间：2026-12-11T07:19:09.543284+00:00

由 `python3 scripts/test.py` 生成；设备和核心机制均在自制 ARM 内核中运行。

| 编号 | 结果 | 预期 | 实际 | 单独运行 |
|---|---|---|---|---|
| SAVE-04 | PASS | one save slot loads twice with identical state and stays marked used | slot2=0x80010000 score=0/0 energy=9/9 seen=0/0 | python3 scripts/test.py --case SAVE-04 |
