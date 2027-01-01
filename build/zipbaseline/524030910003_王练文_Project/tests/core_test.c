#include "gba.h"
#include "services.h"
static Gba t;
static unsigned char code[64];
static int failures;
static void (*report)(const char *, int);
#define CHECK(id,expr) do { int check_result = !!(expr); report(id,check_result); failures += !check_result; } while(0)
static void ins(unsigned index, unsigned value) {
    for(unsigned i=0;i<4;i++) code[index*4+i]=(unsigned char)(value>>(8*i));
}
static void reset(void) { gba_init(&t,code,sizeof code); }
int core_tests(void (*out)(const char *, int)) {
    report=out; failures=0;
    ins(0,0xe3a0002a); ins(1,0xe2801001); reset(); gba_run(&t,2);
    CHECK("CPU-01", t.r[0]==42 && t.r[1]==43 && !t.fault);
    ins(0,0xe350002a); ins(1,0x03a01007); ins(2,0x13a01009);
    reset(); t.r[0]=42; gba_run(&t,3); CHECK("CPU-02",t.r[1]==7);
    ins(0,0xea000000); ins(1,0xe3a00001); ins(2,0xe3a00002);
    reset(); gba_run(&t,2); CHECK("CPU-03",t.r[0]==2);
    ins(0,0xe1a01120); reset(); t.r[0]=0x80000000; gba_run(&t,1);
    CHECK("CPU-04",t.r[1]==0x20000000);
    reset(); gba_write(&t,0x02000000,0x12345678,4);
    CHECK("BUS-01",gba_read(&t,0x02000000,4)==0x12345678 && gba_read(&t,0x02000001,1)==0x56);
    reset(); gba_write(&t,0x0203ffff,0xaabb,2); CHECK("BUS-02",t.fault!=0);
    reset(); gba_write(&t,0x08000000,0,4); CHECK("BUS-03",t.fault!=0);
    ins(0,0xeafffffe); reset(); gba_write(&t,0x02000000,0x1234,2);
    gba_write(&t,0x040000d4,0x02000000,4); gba_write(&t,0x040000d8,0x06000000,4);
    gba_write(&t,0x040000dc,0x81000004,4);
    gba_run(&t,4);
    CHECK("DMA-01",gba_read(&t,0x06000006,2)==0x1234 && !(gba_read(&t,0x040000de,2)&0x8000));
    ins(0,0xe10f0000); reset(); gba_run(&t,1); CHECK("CPU-06",t.fault==2);
    ins(0,0xe7901012); reset(); t.r[0]=0x02000000; gba_run(&t,1); CHECK("CPU-07",t.fault==2);
    ins(0,0xe1a0011f); reset(); gba_run(&t,1); CHECK("CPU-08",t.r[0]==0x0800000c);
    reset(); gba_write(&t,0x040000d4,0x02000000,4); gba_write(&t,0x040000d8,0x02000000,4);
    gba_write(&t,0x040000dc,0x81000000,4); gba_run(&t,2048);
    CHECK("DMA-02",t.dma_remaining==65536-2048 && t.instructions==0 && !t.fault);
    reset(); gba_write(&t,0x02000000,0xabcd,2);
    gba_write(&t,0x040000d4,0x02040000,4);gba_write(&t,0x040000d8,0x02000000,4);
    gba_write(&t,0x040000dc,0x80000001,4);gba_run(&t,1);
    CHECK("DMA-03",t.fault && gba_read(&t,0x02000000,2)==0xabcd);
    ins(0,0xe12fff10); reset(); t.r[0]=0x08000001; gba_run(&t,1); CHECK("CPU-05",t.fault!=0);
    ins(0,0xeafffffe); reset(); gba_run(&t,1000);
    CHECK("SCHED-01",t.instructions==1000 && !t.fault);
    EventQueue q={0}; unsigned v=999; int ok=1;
    for(unsigned i=0;i<32;i++) ok &= queue_push(&q,i);
    ok &= !queue_push(&q,33) && q.dropped==1;
    for(unsigned i=0;i<32;i++) { ok &= queue_pop(&q,&v); ok &= v==i; }
    ok &= !queue_pop(&q,&v); CHECK("QUEUE-01",ok);
    snapshot_clear(); reset(); CHECK("SNAP-01",!snapshot_load(&t));
    t.r[2]=77; gba_write(&t,0x02000000,33,4); snapshot_save(&t);
    t.r[2]=0; gba_write(&t,0x02000000,0,4);
    ok=snapshot_load(&t) && t.r[2]==77 && gba_read(&t,0x02000000,4)==33;
    t.r[2]=88; snapshot_save(&t); t.r[2]=0;
    ok &= snapshot_load(&t) && t.r[2]==88;
    CHECK("SNAP-02",ok); snapshot_clear();
    return failures;
}
#ifdef HOST_TEST
#include <stdio.h>
static void output(const char *s,int ok) { printf("%s %s\n",s,ok?"PASS":"FAIL"); }
int main(void) { return core_tests(output); }
#endif
