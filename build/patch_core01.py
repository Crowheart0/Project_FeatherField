"""Wire the new core assertions: includes, queue fix, BUS-04 setup, suite list."""
from pathlib import Path

core = Path("tests/core_test.c")
t = core.read_text(encoding="utf-8")

t = t.replace('#include "gba.h"\n#include "services.h"',
              '#include "gba.h"\n#include "services.h"\n#include "rules.h"\n#include <stddef.h>', 1)

# BUS-04 must run a real idle loop so VCOUNT advances predictably.
t = t.replace("    reset(); gba_run(&t,256); uint32_t vcount=gba_read(&t,0x04000006,2);",
              "    ins(0,0xeafffffe); reset(); gba_run(&t,256); uint32_t vcount=gba_read(&t,0x04000006,2);", 1)

# QUEUE-02: 32-entry ring must not be overfilled; wrap the head across the boundary.
old = """    EventQueue w={0}; ok=1;
    for(unsigned round=0;round<3;round++) {
        for(unsigned i=0;i<20;i++) ok &= queue_push(&w,round*100+i);
        for(unsigned i=0;i<10;i++) { ok &= queue_pop(&w,&v); ok &= v==round*100+i; }
    }
    for(unsigned round=0;round<3;round++)
        for(unsigned i=10;i<20;i++) { ok &= queue_pop(&w,&v); ok &= v==round*100+i; }"""
new = """    EventQueue w={0}; ok=1;
    for(unsigned round=0;round<3;round++) {
        for(unsigned i=0;i<12;i++) ok &= queue_push(&w,round*100+i);
        for(unsigned i=0;i<6;i++) { ok &= queue_pop(&w,&v); ok &= v==round*100+i; }
    }
    for(unsigned round=0;round<3;round++)
        for(unsigned i=6;i<12;i++) { ok &= queue_pop(&w,&v); ok &= v==round*100+i; }"""
assert old in t
t = t.replace(old, new, 1)
core.write_text(t, encoding="utf-8")

suite = Path("scripts/test.py")
s = suite.read_text(encoding="utf-8")
oldc = "CORE=['CPU-01','CPU-02','CPU-03','CPU-04','CPU-05','CPU-06','CPU-07','CPU-08','BUS-01','BUS-02','BUS-03','DMA-01','DMA-02','DMA-03','SCHED-01','SCHED-02','QUEUE-01','SNAP-01','SNAP-02','GAME-01']"
newc = ("CORE=['CPU-01','CPU-02','CPU-03','CPU-04','CPU-05','CPU-06','CPU-07','CPU-08','CPU-09','CPU-10','CPU-11',"
        "'BUS-01','BUS-02','BUS-03','BUS-04','BUS-05','KEY-01','DMA-01','DMA-02','DMA-03','DMA-04','DMA-05','DMA-06',"
        "'SCHED-01','SCHED-02','SCHED-03','SCHED-04','QUEUE-01','QUEUE-02','SNAP-01','SNAP-02','SNAP-04','SAVE-05','SAVE-06','GAME-01']")
assert oldc in s
s = s.replace(oldc, newc, 1)
suite.write_text(s, encoding="utf-8")
print("core wiring updated")
