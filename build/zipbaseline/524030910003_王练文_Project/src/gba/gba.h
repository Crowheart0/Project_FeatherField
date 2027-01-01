#ifndef FEATHER_GBA_H
#define FEATHER_GBA_H
#include <stdint.h>
typedef struct {
    uint32_t r[16], cpsr, instructions, fault, fault_pc, fault_op;
    const uint8_t *rom;
    uint32_t rom_size;
    uint32_t dma_src,dma_dst,dma_remaining,dma_control;
    uint8_t ewram[0x40000], iwram[0x8000], io[0x400], vram[0x18000], sram[0x10000];
} Gba;
void gba_init(Gba *g,const uint8_t *rom,uint32_t size);
uint32_t gba_read(Gba *g,uint32_t addr,unsigned size);
void gba_write(Gba *g,uint32_t addr,uint32_t value,unsigned size);
void gba_run(Gba *g,unsigned budget);
void gba_keys(Gba *g,unsigned mask);
void gba_dma_step(Gba *g,unsigned count);
#endif
