from pathlib import Path

p = Path("tests/core_test.c")
t = p.read_text(encoding="utf-8")
start = t.index("    /* QUEUE-02: FIFO order survives wrap-around, no spurious drops. */")
end = t.index('    CHECK("QUEUE-02",ok && w.dropped==0 && w.count==0);') + len('    CHECK("QUEUE-02",ok && w.dropped==0 && w.count==0);')
new = """    /* QUEUE-02: FIFO order survives wrap-around, no spurious drops. */
    EventQueue w={0}; ok=1; unsigned pushed=0,popped=0;
    for(unsigned round=0;round<3;round++) {
        for(unsigned i=0;i<12;i++) ok &= queue_push(&w,pushed++);
        for(unsigned i=0;i<6;i++) { ok &= queue_pop(&w,&v); ok &= v==popped++; }
    }
    while(w.count) { ok &= queue_pop(&w,&v); ok &= v==popped++; }
    CHECK("QUEUE-02",ok && pushed==36 && popped==pushed && w.dropped==0);"""
p.write_text(t[:start] + new + t[end:], encoding="utf-8")
print("queue test rewritten")
