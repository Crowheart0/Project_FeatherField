/* Exercise the production PL110 renderer against real mapped register memory.
 * gcc -std=c99 -O2 -ffunction-sections -fdata-sections -Isrc/game -Isrc/gba
 *     -Ibuild tests/frame_present_test.c src/gba/bus.c -Wl,--gc-sections -o test
 */
#define _GNU_SOURCE
#include <sys/mman.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "../src/game/rules.h"
#include "../src/kernel/drivers.c"
static Gba specimen;
static void check(int ok,const char *why) {
    if(!ok) { fprintf(stderr,"FAIL: %s\n",why);exit(1); }
}
int main(void) {
    void *regs=mmap((void *)LCD,4096,PROT_READ|PROT_WRITE,
                    MAP_PRIVATE|MAP_ANONYMOUS|MAP_FIXED,-1,0);
    check(regs!=(void *)-1,"map PL110 registers");
    screen_rect(0,0,640,480,0x123456);
    gba_write(&specimen,0x02000000,0x46454154,4);
    gba_write(&specimen,0x04000000,0x0403,2);
    unsigned seqaddr=0x02000000+offsetof(GameState,render_seq);
    unsigned busyaddr=0x02000000+offsetof(GameState,render_busy);
    gba_write(&specimen,busyaddr,1,4);
    memset(specimen.vram,0,sizeof specimen.vram);
    for(int n=0;n<40;n++)check(!screen_game_present(&specimen),"unfinished frame is never published");
    check(framebuffer[front_buffer][36*640+20]==0x123456,"incomplete clear stays invisible");
    for(unsigned i=0;i<240*160;i++){specimen.vram[2*i]=31;specimen.vram[2*i+1]=0;}
    gba_write(&specimen,busyaddr,0,4);gba_write(&specimen,seqaddr,1,4);
    check(!screen_game_present(&specimen),"first eight rows stay backstage");
    memset(specimen.vram,0,sizeof specimen.vram); /* guest starts next clear */
    gba_write(&specimen,busyaddr,1,4);
    for(int n=1;n<20;n++)screen_game_present(&specimen);
    check(framebuffer[front_buffer][36*640+20]==0xf80000,"top row is complete red frame");
    check(framebuffer[front_buffer][435*640+619]==0xf80000,"last row uses the same immutable frame");
    unsigned before=front_buffer;
    for(int n=0;n<40;n++)check(!screen_game_present(&specimen),"busy guest keeps last frame");
    check(front_buffer==before,"no flip while guest is busy");
    gba_write(&specimen,busyaddr,0,4);gba_write(&specimen,seqaddr,2,4);
    for(int n=0;n<20;n++)screen_game_present(&specimen);
    check(framebuffer[front_buffer][36*640+20]==0,"next complete frame publishes normally");
    puts("PASS immutable complete-frame publication, no partial clears, next-frame delivery");
    return 0;
}
