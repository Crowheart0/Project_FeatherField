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
void snapshot_save(const Gba *g) {
    if(g->fault) return; /* preserve the last usable recovery point */
    saved=*g; valid=1;
}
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

static const SaveRecord *check_image(const SaveRecord *r,const Gba *g) {
    if(!g || !g->rom || !g->rom_size) return NULL;
    if(r->magic!=SAVE_MAGIC || r->version!=SAVE_VERSION || r->bytes!=sizeof r->image
       || r->image.rom || r->image.rom_size!=g->rom_size || r->rom_hash!=rom_fingerprint(g)
       || r->checksum!=fingerprint(&r->image,sizeof r->image)) return NULL;
    return r;
}
static const SaveRecord *checked_record(const SaveSlot *bank,unsigned slot,const Gba *g) {
    if(slot>=SAVE_SLOTS || !bank) return NULL;
    return check_image(&bank[slot].record,g);
}

void save_bank_write(SaveSlot *bank,unsigned slot,const Gba *g) {
    if(slot>=SAVE_SLOTS || !bank || !g || !g->rom || !g->rom_size) return;
    SaveRecord *r=&bank[slot].record;
    /* The raw bank still rejects torn writes. Only save_slot_write manages
       a separate undo record. This is shared QEMU RAM, not a disk flush. */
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
    if(region<REGION_COUNT && saved_field(&r->image,offsetof(GameState,trip_region))!=region) {
        /* The walker has moved but the active survey still belongs to another
           station. Day zero labels a map, never a new survey with old points. */
        day=score=seen=0;
    } else if(region==SEA_MAP) {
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

/* One undo transaction per slot. 18..20 MiB was unused in the original
   128 MiB backing file. Never repurpose the old slots or their padding.
   The marker is live *only* while overwriting a recognised, valid slot.
   A random bad checksum after a successful commit must stay DAMAGED. */
enum { UNDO_V1=0x554e4431u };
typedef struct {
    uint32_t active,seal,slot,target_rom;
    SaveRecord previous;
} UndoRecord;
typedef union { UndoRecord undo; uint8_t storage[SAVE_STRIDE]; } UndoSlot;
typedef char undo_fits[sizeof(UndoSlot)==SAVE_STRIDE ? 1 : -1];
typedef char undo_start[SAVE_BASE+SAVE_SLOTS*SAVE_STRIDE<=SAVE_ROLLBACK ? 1 : -1];
typedef char undo_end[SAVE_ROLLBACK+SAVE_SLOTS*SAVE_STRIDE<=SAVE_SCRATCH ? 1 : -1];
static UndoSlot *const undo_bank=(UndoSlot *)(uintptr_t)SAVE_ROLLBACK;

static uint32_t undo_seal(const UndoRecord *u) {
    return fingerprint((const uint8_t *)u+offsetof(UndoRecord,slot),
                       sizeof *u - offsetof(UndoRecord,slot));
}
static int restorable(unsigned slot,const SaveRecord *r) {
    if(check_image(r,&game)) return 1;
    /* Reuse the importer's checks. Never execute an earlier ROM's saved VM.
       For a v2 slot the original primary header is all zero and the actual
       journal remains in the separate read-only bank. */
    GameState old;
    unsigned kind=journal_record(slot,&old,r);
    return kind==SLOT_PREVIOUS || kind==SLOT_V2;
}
static int pending(unsigned slot) {
    const UndoRecord *u=&undo_bank[slot].undo;
    const SaveRecord *r=&persistent[slot].record;
    const SaveRecord *old=&u->previous;
    if(u->active!=UNDO_V1 || u->slot!=slot || r->magic ||
       u->target_rom!=rom_fingerprint(&game) || u->seal!=undo_seal(u))return 0;
    /* The header can be between old and new during a retry or recovery.
       No other version, size, or cartridge is eligible. */
    if((r->version!=SAVE_VERSION && r->version!=old->version) ||
       (r->bytes!=sizeof(Gba) && r->bytes!=old->bytes) ||
       (r->rom_hash!=u->target_rom && r->rom_hash!=old->rom_hash))return 0;
    return restorable(slot,old);
}
static int prepare_undo(unsigned slot) {
    UndoRecord *u=&undo_bank[slot].undo;
    const SaveRecord *r=&persistent[slot].record;
    /* Keep an existing good backup through a second interrupted overwrite. */
    if(pending(slot))return 1;
    u->active=0;
    __asm__ volatile("" ::: "memory");
    if(!restorable(slot,r))return 1;
    u->slot=slot;
    u->target_rom=rom_fingerprint(&game);
    u->previous=*r;
    u->seal=undo_seal(u);
    __asm__ volatile("" ::: "memory");
    if(!restorable(slot,&u->previous) || u->seal!=undo_seal(u))return 0;
    u->active=UNDO_V1;
    __asm__ volatile("" ::: "memory");
    return 1;
}
unsigned save_pending_rollbacks(void) {
    unsigned mask=0;
    for(unsigned i=0;i<SAVE_SLOTS;i++) {
        UndoRecord *u=&undo_bank[i].undo;
        if(pending(i))mask|=1u<<i;
        /* A stop just before invalidation or just after publication leaves
           a committed primary. Retire that transaction without replaying. */
        else if(u->active==UNDO_V1 && persistent[i].record.magic==SAVE_MAGIC &&
                u->slot==i && u->seal==undo_seal(u))u->active=0;
    }
    return mask;
}
int save_slot_rollback(unsigned slot) {
    if(slot>=SAVE_SLOTS || !pending(slot))return 0;
    UndoRecord *u=&undo_bank[slot].undo;
    SaveRecord *dest=&persistent[slot].record;
    const SaveRecord *old=&u->previous;
    /* Leave magic zero and the undo record intact until the copy completes.
       Another stop here can be retried from the same immutable image. */
    dest->image=old->image;
    dest->checksum=old->checksum;
    dest->rom_hash=old->rom_hash;
    dest->bytes=old->bytes;
    dest->version=old->version;
    __asm__ volatile("" ::: "memory");
    dest->magic=old->magic;
    __asm__ volatile("" ::: "memory");
    if(!restorable(slot,dest))return 0;
    u->active=0;
    return 1;
}
#endif
int save_slot_valid(unsigned slot) {
    return checked_record(persistent,slot,&game)!=NULL;
}
int save_slot_write(unsigned slot,const Gba *g) {
    if(slot>=SAVE_SLOTS || !g || !g->rom || !g->rom_size)return 0;
#ifndef GAME_RULES_KERNEL
    game.rom=g->rom;
    game.rom_size=g->rom_size;
#else
    if(!prepare_undo(slot))return 0;
#endif
    save_bank_write(persistent,slot,g);
    if(!save_slot_valid(slot))return 0;
#ifdef GAME_RULES_KERNEL
    __asm__ volatile("" ::: "memory");
    undo_bank[slot].undo.active=0;
#endif
    return 1;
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

/* Compare the record that was listed, not just a score/count packed for the UI.
   A valid header includes the full VM's checksum; the caller also revalidates
   the summary before writing. Untrusted/damaged records need a whole-image tag.
   Legacy v2 data is kept in a different bank that the writer never touches. */
uint32_t save_slot_tag(unsigned slot,unsigned summary) {
    if(slot>=SAVE_SLOTS) return 0;
    const SaveRecord *r=&persistent[slot].record;
    unsigned bytes=summary==SLOT_DAMAGED || summary==SLOT_FOREIGN ?
                   sizeof *r : offsetof(SaveRecord,image);
    return fingerprint(r,bytes);
}
