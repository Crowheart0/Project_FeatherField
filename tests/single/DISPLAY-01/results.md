# 实际测试记录

运行时间：2026-12-07T11:14:57.507505+00:00

由 `python3 scripts/test.py` 生成；设备和核心机制均在自制 ARM 内核中运行。

| 编号 | 结果 | 预期 | 实际 | 单独运行 |
|---|---|---|---|---|
| DISPLAY-01 | PASS | PL110 renders nonuniform 640x480 game image | screen.ppm: 921615 bytes | python3 scripts/test.py --case DISPLAY-01 |
| DISPLAY-01 | FAIL | QEMU test workflow completes | Condition timed out; latest log: dio=1897605 loops=245945 frames=12297 playing=1 track=0 trackpos=319065 effects=123 switches=0 snapshot=1 fault=0 kq=0 iq=0 krd=1 kmask=0 phase=4 habitat=0 energy=9 day=1 score=0 seen=0 STAT us=87052884 ins=421100169 audio=1919717 loops=248990 frames=12449 playing=1 track=0 trackpos=341177 effects=123 switches=0 snapshot=1 fault=0 kq=0 iq=0 krd=1 kmask=0 phase=4 habitat=0 energy=9 day=1 score=0 seen=0 STAT us=88053162 ins=427141733 audio=1941655 loops=252041 frames=12602 playing=1 track=0 trackpos=363115 effects=123 switches=0 snapshot=1 fault=0 kq=0 iq=0 krd=1 kmask=0 phase=4 habitat=0 energy=9 day=1 score=0 seen=0 STAT us=89053307 ins=433197748 audio=1963807 loops=255081 frames=12754 playing=1 track=0 trackpos=385267 effects=123 switches=0 snapshot=1 fault=0 kq=0 iq=0 krd=1 kmask=0 phase=4 habitat=0 energy=9 day=1 score=0 seen=0 STAT us=90053338 ins=439190166 audio=1985751 loops=258085 frames=12904 playing=1 track=0 trackpos=407211 effects=123 switches=0 snapshot=1 fault=0 kq=0 iq=0 krd=1 kmask=0 phase=4 habitat=0 energy=9 day=1 score=0 seen=0 STAT us=91053401 ins=445177107 audio=2007923 loops=261104 frames=13055 playing=1 track=0 trackpos=429383 effects=123 switches=0 snapshot=1 fault=0 kq=0 iq=0 krd=1 kmask=0 phase=4 habitat=0 energy=9 day=1 score=0 seen=0 STAT us=92053404 ins=451145021 audio=2029814 loops=264117 frames=13205 playing=1 track=0 trackpos=451274 effects=123 switches=0 snapshot=1 fault=0 kq=0 iq=0 krd=1 kmask=0 phase=4 habitat=0 energy=9 day=1 score=0 seen=0  | python3 scripts/test.py --case DISPLAY-01 |
