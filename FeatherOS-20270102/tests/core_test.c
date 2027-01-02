#include "gba.h"
#include "services.h"
#include "../game/rules.h"
#include <stddef.h>
static Gba t;
static unsigned char code[64];
static int failures;
static void (*report)(const char *, int);
#define CHECK(id,expr) do { int check_result = !!(expr); report(id,check_result); failures += !check_result; } while(0)
static void ins(unsigned index, unsigned value) {
    for(unsigned i=0;i<4;i++) code[index*4+i]=(unsigned char)(value>>(8*i));
}
static void reset(void) { gba_init(&t,code,sizeof code); }
static void start_dma(uint32_t src,uint32_t dst,uint32_t control) {
    gba_write(&t,0x040000d4,src,4);
    gba_write(&t,0x040000d8,dst,4);
    gba_write(&t,0x040000dc,control,4);
}
static void boundary_tests(void) {
    ins(0,0xe2901001); /* ADDS r1, r0, #1 */
    reset(); t.r[0]=0x7fffffff; gba_run(&t,1);
    int ok=!t.fault && t.r[1]==0x80000000 && (t.cpsr>>28)==9;
    reset(); t.r[0]=0xffffffff; gba_run(&t,1);
    CHECK("CPU-12",ok && !t.fault && !t.r[1] && (t.cpsr>>28)==6);

    ins(0,0xe1b01210); /* MOVS r1, r0, LSL r2 */
    reset(); t.r[0]=0x12345678; t.cpsr|=0x20000000; gba_run(&t,1);
    ok=!t.fault && t.r[1]==0x12345678 && (t.cpsr>>28)==2;
    reset(); t.r[0]=1; t.r[2]=32; gba_run(&t,1);
    ok &= !t.fault && !t.r[1] && (t.cpsr>>28)==6;
    reset(); t.r[0]=1; t.r[2]=33; t.cpsr|=0x20000000; gba_run(&t,1);
    CHECK("CPU-13",ok && !t.fault && !t.r[1] && (t.cpsr>>28)==4);

    ins(0,0xeb000001); ins(1,0xe3a0002a); ins(2,0xef000000); ins(3,0xe12fff1e);
    reset(); gba_run(&t,3);
    CHECK("CPU-14",!t.fault && t.r[14]==0x08000004 && t.r[15]==0x08000008 && t.r[0]==42);

    static const uint32_t last_words[]={0x03007ffc,0x040003fc,0x06017ffc,0x0e00fffc};
    ok=1;
    for(unsigned i=0;i<sizeof last_words/sizeof last_words[0];i++) {
        uint32_t a=last_words[i];
        reset(); gba_write(&t,a,0x12345678,4);
        ok &= gba_read(&t,a,4)==0x12345678 && !t.fault;
        gba_write(&t,a+3,0xff00,2);
        ok &= t.fault==1 && gba_read(&t,a,4)==0x12345678;
    }
    CHECK("BUS-06",ok);
    ins(15,0xa1b2c3d4); reset();
    ok=gba_read(&t,0x0800003c,4)==0xa1b2c3d4 && !t.fault;
    ok &= gba_read(&t,0x0800003e,4)==0 && t.fault==1;
    reset(); CHECK("BUS-07",ok && !gba_read(&t,UINT32_MAX,4) && t.fault==1);

    static const unsigned widths[]={0,3,5};
    ok=1;
    for(unsigned i=0;i<sizeof widths/sizeof widths[0];i++) {
        reset(); gba_write(&t,0x02000000,0x12345678,4);
        gba_write(&t,0x02000000,0,widths[i]);
        ok &= t.fault==1 && gba_read(&t,0x02000000,4)==0x12345678;
        reset(); ok &= !gba_read(&t,0x04000130,widths[i]) && t.fault==1 && !t.keys_read;
    }
    reset();t.instructions=7u*256;
    gba_write(&t,0x04000004,0xffff1234,4);
    ok &= gba_read(&t,0x04000006,2)==7 && gba_read(&t,0x04000006,1)==7;
    ok &= !gba_read(&t,0x04000007,1) && gba_read(&t,0x04000004,4)==0x00071234 && !t.fault;
    CHECK("BUS-08",ok);
    reset(); gba_keys(&t,UINT32_MAX); ok=!gba_read(&t,0x04000130,2);
    gba_keys(&t,0xfffffc01); ok &= gba_read(&t,0x04000130,2)==0x3fe;
    gba_write(&t,0x04000130,0x1357ffff,4);
    ok &= gba_read(&t,0x04000130,4)==0x135703fe && gba_read(&t,0x04000131,1)==3;
    gba_keys(&t,0); CHECK("KEY-02",ok && gba_read(&t,0x04000130,2)==0x3ff && !t.fault);

    reset(); gba_write(&t,0x02000000,0x11223344,4); gba_write(&t,0x02000004,0xaabbccdd,4);
    start_dma(0x02000004,0x06000000,0x84800002);
    gba_dma_step(&t,1);
    ok=t.dma_remaining==1 && t.dma_src==0x02000000 && t.dma_dst==0x06000004
       && gba_read(&t,0x06000000,4)==0xaabbccdd && !gba_read(&t,0x06000004,4)
       && (gba_read(&t,0x040000de,2)&0x8000);
    gba_dma_step(&t,1);
    CHECK("DMA-07",ok && !t.fault && !t.dma_remaining && gba_read(&t,0x06000004,4)==0x11223344
          && !(gba_read(&t,0x040000de,2)&0x8000));
    static const uint32_t invalid_dma[]={0x81800001,0x80600001,0x90000001,0x88000001};
    ok=1;
    for(unsigned i=0;i<sizeof invalid_dma/sizeof invalid_dma[0];i++) {
        reset(); gba_write(&t,0x02000000,0xbeef,2);
        start_dma(0x02000000,0x06000000,invalid_dma[i]);
        ok &= t.fault==3 && !t.dma_remaining && !gba_read(&t,0x06000000,2);
    }
    CHECK("DMA-08",ok);
    reset(); gba_write(&t,0x02000000,0xdeadbeef,4);
    start_dma(0x02000000,0x06017ffe,0x80000002); gba_dma_step(&t,2);
    CHECK("DMA-09",t.fault==1 && t.dma_remaining==1 && t.dma_src==0x02000002
          && t.dma_dst==0x06018000 && gba_read(&t,0x06017ffe,2)==0xbeef);

    ins(0,0xe3a0002a); reset(); start_dma(0x02000000,0x06000000,0x80000002);
    gba_run(&t,2); ok=!t.instructions && !t.dma_remaining && !t.r[0];
    gba_run(&t,1); CHECK("SCHED-05",ok && !t.fault && t.instructions==1 && t.r[0]==42);
    reset(); gba_run_until_ewram_change(&t,1,0x3fffc); ok=!t.fault && t.instructions==1;
    static const unsigned invalid_offsets[]={0x3fffd,0x40000,UINT32_MAX};
    for(unsigned i=0;i<sizeof invalid_offsets/sizeof invalid_offsets[0];i++) {
        reset(); gba_run_until_ewram_change(&t,1,invalid_offsets[i]);
        ok &= t.fault==1 && !t.instructions;
    }
    CHECK("SCHED-06",ok);

    EventQueue q={0}; unsigned v=0;
    ok=1;
    for(unsigned i=0;i<32;i++) ok &= queue_push(&q,i);
    for(unsigned i=0;i<3;i++) ok &= !queue_push(&q,99);
    ok &= q.count==32 && queue_pop(&q,&v) && !v && queue_push(&q,32);
    for(unsigned i=1;i<=32;i++) ok &= queue_pop(&q,&v) && v==i;
    CHECK("QUEUE-03",ok && q.dropped==3 && !queue_pop(&q,&v) && v==32);

    reset(); gba_write(&t,0x02000000,0x1234abcd,4);
    start_dma(0x02000000,0x06000000,0x80000002); gba_dma_step(&t,1);
    snapshot_save(&t); reset();
    ok=snapshot_load(&t) && t.dma_remaining==1 && t.dma_src==0x02000002 && t.dma_dst==0x06000002
       && gba_read(&t,0x06000000,4)==0xabcd;
    gba_dma_step(&t,1); snapshot_clear();
    CHECK("SNAP-06",ok && !t.fault && !t.dma_remaining && gba_read(&t,0x06000000,4)==0x1234abcd);
}
/* A synthetic ROM and a separate 2 MiB scratch bank. No test calls the
   persistent slot wrappers, even when running on every kernel boot. */
static int rejected(const SaveSlot *bank,unsigned slot) {
    t.r[1]=0xbad0beef;
    return !save_bank_summary(bank,slot,&t) && !save_bank_read(bank,slot,&t)
           && t.r[1]==0xbad0beef && !t.fault;
}
static void storage_tests(void) {
#ifdef HOST_TEST
    static SaveSlot bank[SAVE_SLOTS];
#else
    SaveSlot *const bank=(SaveSlot *)(uintptr_t)SAVE_SCRATCH;
#endif
    for(unsigned i=0;i<SAVE_SLOTS;i++) bank[i].record.magic=0;
    ins(0,0xe3a0002a); reset();
    int empty=rejected(bank,0);
    gba_write(&t,0x02000000,0x55,4);
    save_bank_write(bank,1,&t);
    save_bank_write(bank,SAVE_SLOTS,&t);
    save_bank_write(bank,99,&t);
    save_bank_write(bank,UINT32_MAX,&t);
    CHECK("SAVE-05",rejected(bank,SAVE_SLOTS) && rejected(bank,99) && rejected(bank,UINT32_MAX)
          && save_bank_read(bank,1,&t) && gba_read(&t,0x02000000,4)==0x55);

    reset();
    gba_write(&t,0x02000000+offsetof(GameState,score),0xffff,4);
    gba_write(&t,0x02000000+offsetof(GameState,day),31,4);
    gba_write(&t,0x02000000+offsetof(GameState,region),300,4);
    gba_write(&t,0x02000000+offsetof(GameState,seen),5,4);
    save_bank_write(bank,2,&t);
    uint32_t sum=save_bank_summary(bank,2,&t);
    CHECK("SAVE-06",sum==0xfff0ff02u);

    int ok=1;
    for(unsigned round=0;round<2;round++) {
        for(unsigned i=0;i<SAVE_SLOTS;i++) {
            unsigned slot=round?SAVE_SLOTS-1-i:i;
            unsigned tag=1+slot+round*SAVE_SLOTS;
            reset(); t.r[3]=tag;
            gba_write(&t,0x02000000,0x12340000+tag,4);
            t.sram[sizeof t.sram-1]=(uint8_t)(0xa0+tag);
            save_bank_write(bank,slot,&t);
        }
        for(unsigned i=0;i<SAVE_SLOTS;i++) {
            unsigned tag=1+i+round*SAVE_SLOTS;
            reset();
            ok &= save_bank_read(bank,i,&t) && t.r[3]==tag
                  && gba_read(&t,0x02000000,4)==0x12340000+tag
                  && t.sram[sizeof t.sram-1]==0xa0+tag;
        }
    }
    CHECK("SAVE-07",ok);

    SaveRecord *r=&bank[0].record;
    uint32_t magic=r->magic,version=r->version;
    r->magic=0; ok=empty && rejected(bank,0);
    r->magic=magic; r->version=2; ok &= rejected(bank,0);
    r->version=UINT32_MAX; ok &= rejected(bank,0);
    r->version=version; r->bytes--; ok &= rejected(bank,0);
    r->bytes++; CHECK("SAVE-08",ok && save_bank_read(bank,0,&t));

    r->image.ewram[123]^=1; ok=rejected(bank,0);
    r->image.ewram[123]^=1;
    r->image.sram[sizeof t.sram-1]^=1; ok &= rejected(bank,0);
    r->image.sram[sizeof t.sram-1]^=1;
    r->checksum^=1; ok &= rejected(bank,0);
    r->checksum^=1;
    CHECK("SAVE-09",ok && save_bank_read(bank,1,&t) && t.r[3]==6);

    static unsigned char relocated[sizeof code];
    for(unsigned i=0;i<sizeof code;i++) relocated[i]=code[i];
    gba_init(&t,relocated,sizeof relocated);
    ok=!r->image.rom && save_bank_read(bank,0,&t) && t.rom==relocated && t.rom_size==sizeof code;
    gba_run(&t,1); CHECK("SAVE-10",ok && t.r[0]==42 && !t.fault);
    relocated[sizeof code-1]^=1;
    ok=rejected(bank,0) && t.rom==relocated && t.r[0]==42;
    relocated[sizeof code-1]^=1;
    gba_init(&t,relocated,sizeof relocated-4);
    CHECK("SAVE-11",ok && rejected(bank,0) && t.rom==relocated && t.rom_size==sizeof code-4);

    reset(); r->checksum^=1;
    ok=rejected(bank,0); t.r[4]=77;
    gba_write(&t,0x02000000+offsetof(GameState,score),42,4);
    save_bank_write(bank,0,&t);
    ok &= save_bank_summary(bank,0,&t)==0x82a00000u;
    for(unsigned i=0;i<2;i++) {
        t.r[4]=i; gba_write(&t,0x02000000+offsetof(GameState,score),i,4);
        ok &= save_bank_read(bank,0,&t) && t.r[4]==77
              && gba_read(&t,0x02000000+offsetof(GameState,score),4)==42;
    }
    CHECK("SAVE-12",ok);
}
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
    /* Publish word then immediately clear it: bounded VM execution must yield
       at the publication, even when there is no idle VCOUNT wait afterward. */
    ins(0,0xe5801000);ins(1,0xe5802000);ins(2,0xeafffffe);reset();
    t.r[0]=0x02000000;t.r[1]=1;t.r[2]=0;
    gba_run_until_ewram_change(&t,2048,0);
    CHECK("SCHED-02",t.instructions==1 && gba_read(&t,0x02000000,4)==1 && !t.fault);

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

    /* CPU-09: SWI and coprocessor transfers are outside this VM contract. */
    ins(0,0xef000000); reset(); gba_run(&t,1); CHECK("CPU-09",t.fault==2 && t.instructions==1);
    ins(0,0xee000010); reset(); gba_run(&t,1); CHECK("CPU-11",t.fault==2);
    /* CPU-10: word loads align down and rotate, exactly like ARMv4. */
    ins(0,0xe5901001); reset(); gba_write(&t,0x02000000,0x11223344,4);
    t.r[0]=0x02000000; gba_run(&t,1);
    CHECK("CPU-10",t.r[1]==0x44112233 && !t.fault);
    /* BUS-04: only the decoded regions exist; anything else faults on read. */
    reset(); uint32_t unmapped=gba_read(&t,0x05000000,2);
    int read_fault=t.fault==1;
    ins(0,0xeafffffe); reset(); gba_run(&t,256); uint32_t vcount=gba_read(&t,0x04000006,2);
    /* Exercise all distinct rollover phases (228 / gcd(228,64) = 57).
       Advancing one instruction across UINT32_MAX must never lose a line. */
    ok=read_fault && unmapped==0 && vcount==1 && !t.fault;
    for(unsigned k=0;k<57;k++) {
        t.instructions=UINT32_MAX;
        unsigned line=(k*64u+63u)%228u,next=(line+1u)%228u;
        ok &= gba_read(&t,0x04000006,2)==line;
        gba_run(&t,1);
        gba_write(&t,0x04000006,0xff,1);
        ok &= t.instructions==0 && gba_read(&t,0x04000006,1)==next &&
              gba_read(&t,0x04000006,2)==next && (gba_read(&t,0x04000004,4)>>16)==next;
    }
    CHECK("BUS-04",ok && !t.fault && !gba_read(&t,0x04000006,2));
    /* BUS-05: exact EWRAM boundary: last word valid, one byte past it faults. */
    reset(); gba_write(&t,0x0203fffc,0xdeadbeef,4);
    int last_ok=gba_read(&t,0x0203fffc,4)==0xdeadbeef && !t.fault;
    gba_write(&t,0x02040000,1,1); int past_fault=t.fault==1;
    reset(); gba_read(&t,0x0203fffe,4); int straddle_fault=t.fault==1;
    CHECK("BUS-05",last_ok && past_fault && straddle_fault);
    /* KEY-01: keys are active-low on KEYINPUT, high two bits stay set. */
    reset(); gba_keys(&t,0); uint32_t none=gba_read(&t,0x04000130,2);
    gba_keys(&t,1); uint32_t a=gba_read(&t,0x04000130,2);
    gba_keys(&t,8); uint32_t start=gba_read(&t,0x04000130,2);
    CHECK("KEY-01",none==0x3ff && a==0x3fe && start==0x3f7 && t.keys_read);
    /* DMA-04: repeating/DRQ control words are rejected before any copy. */
    reset(); gba_write(&t,0x02000000,0xaaaa,2);
    gba_write(&t,0x040000d4,0x02000000,4); gba_write(&t,0x040000d8,0x06000000,4);
    gba_write(&t,0x040000dc,0x82000001,4);
    CHECK("DMA-04",t.fault==3 && t.dma_remaining==0 && gba_read(&t,0x06000000,2)==0);
    /* DMA-05: destinations outside EWRAM/IWRAM/VRAM are refused. */
    reset(); gba_write(&t,0x02000000,0xbbbb,2);
    gba_write(&t,0x040000d4,0x02000000,4); gba_write(&t,0x040000d8,0x04000000,4);
    gba_write(&t,0x040000dc,0x80000001,4);
    CHECK("DMA-05",t.fault==3 && t.dma_remaining==0 && gba_read(&t,0x04000000,2)==0);
    /* DMA-06: a zero length field means the full 64 KiB boundary value. */
    reset(); gba_write(&t,0x040000d4,0x02000000,4); gba_write(&t,0x040000d8,0x06000000,4);
    gba_write(&t,0x040000dc,0x80000000,4); gba_dma_step(&t,2048);
    CHECK("DMA-06",t.dma_remaining==65536-2048 && !t.fault);
    /* SCHED-03/04: zero budget and an unchanged EWRAM still yield cleanly. */
    reset(); gba_run(&t,0); CHECK("SCHED-03",t.instructions==0 && !t.fault);
    ins(0,0xeafffffe); reset(); gba_run_until_ewram_change(&t,50,0);
    CHECK("SCHED-04",t.instructions==50 && !t.fault);
    /* QUEUE-02: FIFO order survives wrap-around, no spurious drops. */
    EventQueue w={0}; ok=1; unsigned pushed=0,popped=0;
    for(unsigned round=0;round<3;round++) {
        for(unsigned i=0;i<12;i++) ok &= queue_push(&w,pushed++);
        for(unsigned i=0;i<6;i++) { ok &= queue_pop(&w,&v); ok &= v==popped++; }
    }
    while(w.count) { ok &= queue_pop(&w,&v); ok &= v==popped++; }
    CHECK("QUEUE-02",ok && pushed==36 && popped==pushed && w.dropped==0);
    /* SNAP-04: a snapshot survives a hard reset until it is cleared. */
    reset(); t.r[2]=55; gba_write(&t,0x02000010,7,4); snapshot_save(&t);
    reset(); ok=snapshot_valid() && snapshot_load(&t) && t.r[2]==55 && gba_read(&t,0x02000010,4)==7;
    snapshot_clear(); ok &= !snapshot_load(&t);
    CHECK("SNAP-04",ok);
    boundary_tests();
    storage_tests();
    return failures;
}
#ifdef HOST_TEST
#include <stdio.h>
static void output(const char *s,int ok) { printf("%s %s\n",s,ok?"PASS":"FAIL"); }
int main(void) { return core_tests(output); }
#endif
