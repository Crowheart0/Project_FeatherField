# 实际测试记录

运行时间：2026-12-07T12:17:40.561264+00:00

由 `python3 scripts/test.py` 生成；设备和核心机制均在自制 ARM 内核中运行。

| 编号 | 结果 | 预期 | 实际 | 单独运行 |
|---|---|---|---|---|
| GUIDE-01 | PASS | wardrobe changes stick; the handbook pages turn; a two-choice guide talk leads the field selector to the local bird; UI sounds fire | outfit=1,1,2,1; talk=0; field=1,1; effects=0->20 | python3 scripts/test.py --case GUIDE-01 |
