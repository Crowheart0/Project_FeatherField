#ifndef FEATHER_GBA_H
#define FEATHER_GBA_H
#include <stdint.h>
typedef struct {
    uint32_t r[16], cpsr, instructions, fault, fault_pc, fault_op;
    const uint8_t *rom;
    uint32_t rom_size;
    uint32_t dma_src,dma_dst,dma_remaining,dma_control;
    uint32_t keys_read;
    /* Keep the existing snapshot structure layout; the extra 32 KiB is reserved.
       bus.c exposes only the hardware 256 KiB address range. */
    uint8_t ewram[0x48000], iwram[0x8000], io[0x400], vram[0x18000], sram[0x10000];
} Gba;
/* 256 instructions per scanline. A 32-bit rollover advances the phase by
 * 2^24 mod 228 = 64 lines. VCOUNT is read-only and synthesized on reads,
 * so its backing byte stores this phase across snapshots without an ABI change. */
static inline unsigned gba_scanline(const Gba *g) {
    return ((g->instructions>>8)+g->io[6])%228u;
}
void gba_init(Gba *g,const uint8_t *rom,uint32_t size);
uint32_t gba_read(Gba *g,uint32_t addr,unsigned size);
void gba_write(Gba *g,uint32_t addr,uint32_t value,unsigned size);
void gba_run(Gba *g,unsigned budget);
/* Bounded execution that also yields when one EWRAM word changes. This is an
 * observation boundary; it does not alter guest registers, memory or timing. */
void gba_run_until_ewram_change(Gba *g,unsigned budget,unsigned offset);
void gba_keys(Gba *g,unsigned mask);
void gba_dma_step(Gba *g,unsigned count);
#endif
