# 实际测试记录

运行时间：2026-11-29T14:22:42.840201+00:00

由 `python3 scripts/test.py` 生成；设备和核心机制均在自制 ARM 内核中运行。

| 编号 | 结果 | 预期 | 实际 | 单独运行 |
|---|---|---|---|---|
| TRACK-01 | FAIL | QEMU test workflow completes | Condition timed out; latest log: lt=0 phase=4 habitat=1 energy=9 day=1 score=0 seen=0 STAT us=14022322 ins=85802560 audio=309662 loops=42187 frames=2109 playing=1 snapshot=1 fault=0 phase=4 habitat=1 energy=9 day=1 score=0 seen=0 STAT us=15022533 ins=91591328 audio=331776 loops=45027 frames=2251 playing=1 snapshot=1 fault=0 phase=4 habitat=1 energy=9 day=1 score=0 seen=0 STAT us=16022588 ins=97052052 audio=353822 loops=47710 frames=2385 playing=1 snapshot=1 fault=0 phase=4 habitat=1 energy=9 day=1 score=0 seen=0 STAT us=17022855 ins=103245760 audio=375939 loops=50751 frames=2537 playing=1 snapshot=1 fault=0 phase=4 habitat=1 energy=9 day=1 score=0 seen=0 STAT us=18023038 ins=109643600 audio=397786 loops=53876 frames=2693 playing=1 snapshot=1 fault=0 phase=4 habitat=1 energy=9 day=1 score=0 seen=0 STAT us=19023347 ins=115730692 audio=419872 loops=56865 frames=2843 playing=1 snapshot=1 fault=0 phase=4 habitat=1 energy=9 day=1 score=0 seen=0 STAT us=20023404 ins=119557792 audio=441984 loops=58750 frames=2937 playing=1 snapshot=1 fault=0 phase=4 habitat=1 energy=9 day=1 score=0 seen=0 STAT us=21023617 ins=124603904 audio=464070 loops=61221 frames=3061 playing=1 snapshot=1 fault=0 phase=4 habitat=1 energy=9 day=1 score=0 seen=0 STAT us=22023728 ins=131103984 audio=486161 loops=64418 frames=3220 playing=1 snapshot=1 fault=0 phase=4 habitat=1 energy=9 day=1 score=0 seen=0 STAT us=23023854 ins=137434016 audio=508235 loops=67513 frames=3375 playing=1 snapshot=1 fault=0 phase=4 habitat=1 energy=9 day=1 score=0 seen=0  | python3 scripts/test.py --case TRACK-01 |
