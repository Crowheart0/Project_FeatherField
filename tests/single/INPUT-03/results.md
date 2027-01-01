# 实际测试记录

运行时间：2026-12-11T06:04:03.510265+00:00

由 `python3 scripts/test.py` 生成；设备和核心机制均在自制 ARM 内核中运行。

| 编号 | 结果 | 预期 | 实际 | 单独运行 |
|---|---|---|---|---|
| INPUT-03 | PASS | unmapped host keys are ignored and never fault the VM | input_count 5->5 | python3 scripts/test.py --case INPUT-03 |
