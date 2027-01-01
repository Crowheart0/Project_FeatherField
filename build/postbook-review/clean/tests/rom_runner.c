/* Integration oracle: run the same GBA binary using the same VM on Linux. */
#include <stdio.h>
#include <stdlib.h>
#include "gba.h"
static Gba g;
static unsigned char rom[4*1024*1024];
static void step(unsigned keys,unsigned count) {
    gba_keys(&g,keys);gba_run(&g,count);
    if(g.fault) {fprintf(stderr,"fault=%u pc=%08x opcode=%08x\n",g.fault,g.fault_pc,g.fault_op);exit(1);}
}
int main(int argc,char **argv) {
    if(argc!=2)return 2;
    FILE *f=fopen(argv[1],"rb");if(!f)return 2;unsigned n=(unsigned)fread(rom,1,sizeof rom,f);fclose(f);
    gba_init(&g,rom,n);step(0,2000000);
    if(gba_read(&g,0x02000000,4)!=0x46454154)return 3;
    step(8,500000);step(0,500000);step(1,500000);step(0,500000);
    printf("phase=%u score=%u seen=%u instructions=%u\n",gba_read(&g,0x02000004,4),gba_read(&g,0x0200001c,4),gba_read(&g,0x02000020,4),g.instructions);
    f=fopen("build/rom-preview.ppm","wb");if(!f)return 2;fprintf(f,"P6\n240 160\n255\n");
    for(unsigned i=0;i<240*160;i++) {unsigned p=g.vram[2*i]|(g.vram[2*i+1]<<8);unsigned char rgb[3]={(p&31)*8,((p>>5)&31)*8,((p>>10)&31)*8};fwrite(rgb,1,3,f);}fclose(f);
    return !(gba_read(&g,0x02000004,4)==1 && gba_read(&g,0x0200001c,4)>0);
}
