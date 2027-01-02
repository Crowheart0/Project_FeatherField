#include "gba.h"
static uint8_t *region(Gba *g,uint32_t a,unsigned n,int write) {
    uint32_t off=a&0xffffff, cap=0; uint8_t *p=0;
    switch(a>>24) {
    case 2: p=g->ewram; cap=0x40000; break; /* physical 256 KiB EWRAM */
    case 3: p=g->iwram; cap=sizeof g->iwram; break;
    case 4: p=g->io; cap=sizeof g->io; break;
    case 6: p=g->vram; cap=sizeof g->vram; break;
    case 8: if(!write) { p=(uint8_t *)g->rom; cap=g->rom_size; } break;
    case 14: p=g->sram; cap=sizeof g->sram; break;
    }
    if(p && (n==1 || n==2 || n==4) && off<=cap && n<=cap-off) return p+off;
    g->fault=1; return 0;
}
void gba_init(Gba *g,const uint8_t *rom,uint32_t n) {
    uint8_t *p=(uint8_t *)g; for(unsigned i=0;i<sizeof *g;i++) p[i]=0;
    g->rom=rom; g->rom_size=n; g->r[15]=0x08000000; g->r[13]=0x03007f00;
    g->cpsr=0x1f; gba_keys(g,0);
}
void gba_keys(Gba *g,unsigned k) { g->io[0x130]=(uint8_t)~k; g->io[0x131]=(uint8_t)((~k>>8)&3); }
uint32_t gba_read(Gba *g,uint32_t a,unsigned n) {
    if(a==0x04000006 && n==2) return gba_scanline(g);
    uint8_t *p=region(g,a,n,0); uint32_t v=0;
    if(!p)return 0;
    if((a>>24)==4) {
        /* A word read at DISPSTAT includes VCOUNT in its upper half. The
           register is also visible through individual byte reads. */
        if(a<0x04000008u && a+n>0x04000006u) {
            unsigned line=gba_scanline(g);
            for(unsigned i=0;i<n;i++) {
                unsigned byte=a+i==0x04000006u?line:a+i==0x04000007u?0:p[i];
                v|=byte<<(i*8);
            }
            return v;
        }
        if(a<0x04000132u && a+n>0x04000130u)g->keys_read=1;
    }
    for(unsigned i=0;i<n;i++) v|=(uint32_t)p[i]<<(i*8);
    return v;
}
void gba_write(Gba *g,uint32_t a,uint32_t v,unsigned n) {
    uint8_t *p=region(g,a,n,1); if(!p) return;
    if((a>>24)==4) {
        /* Ignore writes only to the two read-only halfwords. Adjacent bytes
           of the same valid word write still reach their own registers. */
        for(unsigned i=0;i<n;i++) {
            uint32_t reg=(a+i)&~1u;
            if(reg!=0x04000006u && reg!=0x04000130u)p[i]=(uint8_t)(v>>(8*i));
        }
    } else for(unsigned i=0;i<n;i++) p[i]=(uint8_t)(v>>(8*i));
    if(a<=0x040000df && a+n>0x040000df) {
        uint32_t ctl=gba_read(g,0x040000de,2);
        if(ctl&0x8000) {
            /* Only immediate, non-repeating DMA3 is part of this VM contract. */
            if(ctl&0x7a00) { g->fault=3; return; }
            unsigned count=gba_read(g,0x040000dc,2); if(!count) count=65536;
            uint32_t src=gba_read(g,0x040000d4,4), dst=gba_read(g,0x040000d8,4);
            unsigned sm=(ctl>>7)&3,dm=(ctl>>5)&3;
            if(sm==3 || dm==3) {g->fault=3;return;}
            /* Prevent a guest DMA from recursively programming MMIO. */
            if((dst>>24)!=2 && (dst>>24)!=3 && (dst>>24)!=6) {g->fault=3;return;}
            g->dma_src=src;g->dma_dst=dst;g->dma_control=ctl;g->dma_remaining=count;
        }
    }
}
void gba_dma_step(Gba *g,unsigned count) {
    unsigned ctl=g->dma_control,width=(ctl&0x400)?4:2,sm=(ctl>>7)&3,dm=(ctl>>5)&3;
    while(count-- && g->dma_remaining && !g->fault) {
        uint32_t sample=gba_read(g,g->dma_src,width);
        if(g->fault)return;
        gba_write(g,g->dma_dst,sample,width);
        if(g->fault)return; /* Keep the failed transfer pending, just as on a bad read. */
        if(sm!=2)g->dma_src+=(sm==1)?-width:width;
        if(dm!=2)g->dma_dst+=(dm==1)?-width:width;
        g->dma_remaining--;
    }
    if(!g->dma_remaining)g->io[0xdf]&=0x7f;
}
