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

/* Persistent multi-save. The slots live in the top of guest RAM, which run.py
 * backs with a host file through QEMU's memory-backend-file, so saves survive
 * a full reboot of the emulator. Without that backend the area is plain RAM
 * and the slots still work within one session. */
enum { SAVE_MAGIC=0x53415645u, SAVE_VERSION=2, SAVE_BASE=0x00E00000u, SAVE_STRIDE=0x70000u };
static void slot_copy_words(uint32_t *dst, const uint32_t *src, unsigned words) {
    while(words--) *dst++=*src++;
}
static uint32_t *slot_address(unsigned slot) {
    return (uint32_t *)(SAVE_BASE + slot*SAVE_STRIDE);
}
int save_slot_valid(unsigned slot) {
    if(slot>=SAVE_SLOTS) return 0;
    uint32_t *base=slot_address(slot);
    return base[0]==SAVE_MAGIC && base[1]==SAVE_VERSION;
}
void save_slot_write(unsigned slot, const Gba *g) {
    if(slot>=SAVE_SLOTS) return;   /* out-of-range slots are ignored, never written */
    uint32_t *base=slot_address(slot);
    base[0]=SAVE_MAGIC; base[1]=SAVE_VERSION;
    slot_copy_words(base+2,(const uint32_t *)g,(unsigned)((sizeof *g+3)/4));
}
int save_slot_read(unsigned slot, Gba *g) {
    if(!save_slot_valid(slot)) return 0;
    uint32_t *base=slot_address(slot);
    slot_copy_words((uint32_t *)g,base+2,(unsigned)((sizeof *g+3)/4));
    return 1;
}
static uint32_t saved_field(unsigned slot, unsigned ewram_offset) {
    const uint8_t *base=(const uint8_t *)(SAVE_BASE + slot*SAVE_STRIDE + 2*4);
    const Gba *g=(const Gba *)base;
    uint32_t value=0;
    if(ewram_offset+4<=sizeof g->ewram) {
        const uint8_t *p=g->ewram+ewram_offset;
        value=p[0]|((uint32_t)p[1]<<8)|((uint32_t)p[2]<<16)|((uint32_t)p[3]<<24);
    }
    return value;
}
uint32_t save_slot_summary(unsigned slot) {
    /* bit31 used | score 20..30 | day 16..19 | region 8..15 | seen 0..7 */
    if(!save_slot_valid(slot)) return 0;
    unsigned score=saved_field(slot,offsetof(GameState,score));
    unsigned day=saved_field(slot,offsetof(GameState,day));
    unsigned region=saved_field(slot,offsetof(GameState,region));
    unsigned seen=saved_field(slot,offsetof(GameState,seen));
    unsigned count=0;
    while(seen) { count+=seen&1u; seen>>=1; }
    if(score>0x7FF) score=0x7FF;
    if(day>15) day=0;
    if(region>255) region=255;
    return 0x80000000u|(score<<20)|(day<<16)|(region<<8)|count;
}
