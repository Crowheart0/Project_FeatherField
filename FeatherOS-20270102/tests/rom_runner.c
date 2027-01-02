/* Integration oracle: run the same GBA binary using the same VM on Linux. */
#include <stdio.h>
#include <stdlib.h>
#include "gba.h"
#include <stddef.h>
#include "../src/game/rules.h"
static Gba g;
static unsigned char rom[4*1024*1024];
static void step(unsigned keys,unsigned count) {
    gba_keys(&g,keys);gba_run(&g,count);
    if(g.fault) {fprintf(stderr,"fault=%u pc=%08x opcode=%08x\n",g.fault,g.fault_pc,g.fault_op);exit(1);}
}

/* Use guest key edges only. A fixed instruction count can end inside a draw. */
#define GET(field) gba_read(&g,0x02000000u+offsetof(GameState,field),4)
static void edge(unsigned keys) {
    g.keys_read=0;
    for(unsigned n=0;n<8192 && !g.keys_read;n++)step(keys,2048);
    if(!g.keys_read){fprintf(stderr,"no key scan, phase=%u\n",GET(phase));exit(4);}
}
static void tap(unsigned key) {edge(key);edge(0);}
static void check_phase(unsigned wanted) {
    if(GET(phase)!=wanted){fprintf(stderr,"phase=%u, expected=%u\n",GET(phase),wanted);exit(5);}
}
static void follow(int w,int h) {
    for(unsigned n=0;n<64;n++) {
        int dx=(int32_t)GET(bird_x)-(int32_t)GET(camera_x);
        int dy=(int32_t)GET(bird_y)-(int32_t)GET(camera_y);
        if(abs(dx)>w)tap(dx>0?KEY_RIGHT:KEY_LEFT);
        else if(abs(dy)>h)tap(dy>0?KEY_DOWN:KEY_UP);
        else return;
    }
    fprintf(stderr,"target never centred\n");exit(6);
}
int main(int argc,char **argv) {
    if(argc!=2)return 2;
    FILE *f=fopen(argv[1],"rb");if(!f)return 2;unsigned n=(unsigned)fread(rom,1,sizeof rom,f);fclose(f);
    gba_init(&g,rom,n);step(0,2000000);
    if(gba_read(&g,0x02000000,4)!=0x46454154)return 3;
    edge(0);check_phase(TITLE);
    tap(KEY_START);check_phase(WARDROBE);
    tap(KEY_A);check_phase(TUTORIAL);
    tap(KEY_START);check_phase(OVERWORLD);
    tap(KEY_A);check_phase(NPC_DIALOG);
    tap(KEY_START);check_phase(PLAY);
    for(unsigned n=0;n<100000 && GET(flock_ticks);n++)step(0,2048);
    if(GET(flock_ticks))return 9;
    tap(KEY_A);check_phase(PAN);
    follow(12,8);tap(KEY_A);
    if(GET(phase)==FRAMING){follow(4,3);tap(KEY_A);}
    check_phase(FOCUS);
    /* First bird, day 1. The green band starts at 18 + (day * 3) % 19. */
    for(unsigned n=0;n<10000 && GET(focus_pos)<25;n++)edge(0);
    if(GET(focus_pos)<25)return 7;
    tap(KEY_A);check_phase(HAPPY);
    for(unsigned n=0;n<100000 && GET(phase)==HAPPY;n++)step(0,2048);
    edge(0);check_phase(PLAY);
    if(!(GET(seen)&1u) || !GET(observations))return 8;
    printf("phase=%u score=%u seen=%u instructions=%u\n",gba_read(&g,0x02000004,4),gba_read(&g,0x0200001c,4),gba_read(&g,0x02000020,4),g.instructions);
    f=fopen("build/rom-preview.ppm","wb");if(!f)return 2;fprintf(f,"P6\n240 160\n255\n");
    for(unsigned i=0;i<240*160;i++) {unsigned p=g.vram[2*i]|(g.vram[2*i+1]<<8);unsigned char rgb[3]={(p&31)*8,((p>>5)&31)*8,((p>>10)&31)*8};fwrite(rgb,1,3,f);}fclose(f);
    return !(gba_read(&g,0x02000004,4)==1 && gba_read(&g,0x0200001c,4)>0);
}
