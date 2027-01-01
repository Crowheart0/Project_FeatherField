#include "services.h"
#include "../game/rules.h"
#include <stddef.h>
static Gba saved;
static int valid;
int queue_push(EventQueue *q,unsigned v) {
    if(q->count==32) { q->dropped++; return 0; }
    q->data[q->head]=v; q->head=(q->head+1)&31; q->count++; return 1;
}
int queue_pop(EventQueue *q,unsigned *v) {
    if(!q->count) return 0;
    *v=q->data[q->tail]; q->tail=(q->tail+1)&31; q->count--; return 1;
}
void snapshot_clear(void) { valid=0; }
void snapshot_save(const Gba *g) { saved=*g; valid=1; }
int snapshot_load(Gba *g) { if(!valid) return 0; *g=saved; return 1; }
int snapshot_valid(void) { return valid; }

enum { SAVE_MAGIC=0x53415645u, SAVE_VERSION=3 };
/* C99 compile-time layout checks. A larger VM must never silently change
   the slot stride, overwrite the next slot, or spill into the boot tests. */
typedef char record_fits_slot[sizeof(SaveRecord)<=SAVE_STRIDE ? 1 : -1];
typedef char slot_stride_fixed[sizeof(SaveSlot)==SAVE_STRIDE ? 1 : -1];
typedef char banks_disjoint[SAVE_BASE+SAVE_SLOTS*SAVE_STRIDE<=SAVE_SCRATCH ? 1 : -1];
typedef char scratch_in_ram[SAVE_SCRATCH+SAVE_SLOTS*SAVE_STRIDE<=0x08000000u ? 1 : -1];

#ifdef GAME_RULES_KERNEL
extern Gba game;
static SaveSlot *const persistent=(SaveSlot *)(uintptr_t)SAVE_BASE;
#else
static SaveSlot persistent[SAVE_SLOTS];
static Gba game;
#endif

/* FNV-1a detects accidental changes, not maliciously forged save files. */
static uint32_t fingerprint(const void *data,unsigned n) {
    const uint8_t *p=data;
    uint32_t hash=2166136261u;
    while(n--) hash=(hash^*p++)*16777619u;
    return hash;
}
static uint32_t rom_fingerprint(const Gba *g) {
#ifdef GAME_RULES_KERNEL
    /* The linked cartridge is immutable. Avoid rescanning it for every menu
       row. Synthetic self-test ROMs may change between calls. */
    if(g==&game) {
        static uint32_t cached;
        static int ready;
        if(!ready) { cached=fingerprint(g->rom,g->rom_size); ready=1; }
        return cached;
    }
#endif
    return fingerprint(g->rom,g->rom_size);
}

static const SaveRecord *checked_record(const SaveSlot *bank,unsigned slot,const Gba *g) {
    if(slot>=SAVE_SLOTS || !bank || !g || !g->rom || !g->rom_size) return NULL;
    const SaveRecord *r=&bank[slot].record;
    if(r->magic!=SAVE_MAGIC || r->version!=SAVE_VERSION || r->bytes!=sizeof r->image
       || r->image.rom || r->image.rom_size!=g->rom_size || r->rom_hash!=rom_fingerprint(g)
       || r->checksum!=fingerprint(&r->image,sizeof r->image)) return NULL;
    return r;
}

void save_bank_write(SaveSlot *bank,unsigned slot,const Gba *g) {
    if(slot>=SAVE_SLOTS || !bank || !g || !g->rom || !g->rom_size) return;
    SaveRecord *r=&bank[slot].record;
    /* Invalidate first and publish magic last. A torn write is rejected by
       the marker or checksum. There is no disk flush or rollback guarantee. */
    r->magic=0;
    __asm__ volatile("" ::: "memory");
    r->version=SAVE_VERSION;
    r->bytes=sizeof r->image;
    r->rom_hash=rom_fingerprint(g);
    r->image=*g;
    r->image.rom=NULL;
    r->checksum=fingerprint(&r->image,sizeof r->image);
    __asm__ volatile("" ::: "memory");
    r->magic=SAVE_MAGIC;
}
int save_bank_read(const SaveSlot *bank,unsigned slot,Gba *g) {
    const SaveRecord *r=checked_record(bank,slot,g);
    if(!r) return 0;
    /* A kernel relink can move the cartridge without changing its bytes. */
    const uint8_t *rom=g->rom;
    *g=r->image;
    g->rom=rom;
    return 1;
}
static uint32_t saved_field(const Gba *g,unsigned offset) {
    const uint8_t *p=g->ewram+offset;
    return p[0]|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24);
}
uint32_t save_bank_summary(const SaveSlot *bank,unsigned slot,const Gba *g) {
    /* bit31 used | score 20..30 | day 16..19 | region 8..15 | seen 0..7 */
    const SaveRecord *r=checked_record(bank,slot,g);
    if(!r) return 0;
    unsigned score=saved_field(&r->image,offsetof(GameState,score));
    unsigned day=saved_field(&r->image,offsetof(GameState,day));
    unsigned region=saved_field(&r->image,offsetof(GameState,region));
    unsigned seen=saved_field(&r->image,offsetof(GameState,seen));
    if(region==SEA_MAP) {
        /* sea_day stays at 4 even after leaving the results page. Only
           the screen behind PAUSE distinguishes that page from the deck. */
        unsigned page=saved_field(&r->image,offsetof(GameState,pause_return));
        unsigned leg=saved_field(&r->image,offsetof(GameState,sea_day));
        day=page==RESULTS?15u:page==SEAWATCH && leg<=SEA_SESSIONS?leg:0;
    }
    unsigned count=0;
    while(seen) { count+=seen&1u; seen>>=1; }
    if(score>0x7FF) score=0x7FF;
    if(day>15) day=0;
    if(region>255) region=255;
    return 0x80000000u|(score<<20)|(day<<16)|(region<<8)|count;
}

#ifdef GAME_RULES_KERNEL
#include "journal_import.h"
#endif
int save_slot_valid(unsigned slot) {
    return checked_record(persistent,slot,&game)!=NULL;
}
void save_slot_write(unsigned slot,const Gba *g) {
#ifndef GAME_RULES_KERNEL
    if(slot<SAVE_SLOTS && g && g->rom && g->rom_size) {
        game.rom=g->rom;
        game.rom_size=g->rom_size;
    }
#endif
    save_bank_write(persistent,slot,g);
}
int save_slot_read(unsigned slot,Gba *g) {
    return save_bank_read(persistent,slot,g);
}
uint32_t save_slot_summary(unsigned slot) {
    unsigned summary=save_bank_summary(persistent,slot,&game);
#ifdef GAME_RULES_KERNEL
    if(!summary && slot<SAVE_SLOTS) {
        GameState old;
        return journal_source(slot,&old);
    }
#endif
    return summary;
}
