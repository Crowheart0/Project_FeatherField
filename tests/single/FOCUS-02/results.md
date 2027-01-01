# 实际测试记录

运行时间：2026-12-01T12:28:04.974982+00:00

由 `python3 scripts/test.py` 生成；设备和核心机制均在自制 ARM 内核中运行。

| 编号 | 结果 | 预期 | 实际 | 单独运行 |
|---|---|---|---|---|
| FOCUS-02 | FAIL | QEMU test workflow completes | Condition timed out; latest log: 7058623 ins=111037247 audio=816949 loops=63258 frames=3162 playing=1 track=0 trackpos=250099 effects=37 switches=0 snapshot=1 fault=0 kq=0 iq=0 krd=1 kmask=0 phase=16 habitat=0 energy=9 day=1 score=0 seen=0 STAT us=38059101 ins=114521547 audio=839120 loops=65013 frames=3250 playing=1 track=0 trackpos=272270 effects=38 switches=0 snapshot=1 fault=0 kq=0 iq=0 krd=1 kmask=1 phase=6 habitat=0 energy=9 day=1 score=0 seen=0 STAT us=39059644 ins=117859483 audio=861077 loops=66676 frames=3333 playing=1 track=0 trackpos=294227 effects=38 switches=0 snapshot=1 fault=0 kq=0 iq=0 krd=1 kmask=0 phase=6 habitat=0 energy=9 day=1 score=0 seen=0 STAT us=40060261 ins=121406891 audio=883237 loops=68467 frames=3423 playing=1 track=0 trackpos=316387 effects=40 switches=0 snapshot=1 fault=0 kq=0 iq=0 krd=1 kmask=0 phase=1 habitat=0 energy=9 day=1 score=0 seen=0 STAT us=41060550 ins=124715546 audio=905208 loops=70133 frames=3506 playing=1 track=0 trackpos=338358 effects=41 switches=0 snapshot=1 fault=0 kq=0 iq=0 krd=1 kmask=1 phase=16 habitat=0 energy=9 day=1 score=0 seen=0 STAT us=42060578 ins=128424513 audio=927380 loops=71962 frames=3598 playing=1 track=0 trackpos=360530 effects=41 switches=0 snapshot=1 fault=0 kq=0 iq=0 krd=1 kmask=0 phase=16 habitat=0 energy=9 day=1 score=0 seen=0 STAT us=43060917 ins=131893877 audio=949331 loops=73680 frames=3684 playing=1 track=0 trackpos=382481 effects=41 switches=0 snapshot=1 fault=0 kq=0 iq=0 krd=1 kmask=0 phase=16 habitat=0 energy=9 day=1 score=0 seen=0  | python3 scripts/test.py --case FOCUS-02 |
