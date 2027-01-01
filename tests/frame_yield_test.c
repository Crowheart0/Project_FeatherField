/* Run with src/gba/{cpu,bus}.c. A completed guest draw must be observable even
 * when the cartridge starts clearing its next frame on the next instruction. */
#include "../src/gba/gba.h"
#include <stdio.h>
static Gba guest;
static const uint32_t code[]={0xe5801000u,0xe5823000u,0xeafffffeu};
int main(void) {
    gba_init(&guest,(const uint8_t *)code,sizeof code);
    guest.r[0]=0x02000000;guest.r[1]=1;
    guest.r[2]=0x06000000;guest.r[3]=0;
    gba_write(&guest,0x06000000,0x12345678,4);
    gba_run(&guest,2048);
    if(gba_read(&guest,0x06000000,4)!=0x12345678 || guest.r[15]!=0x08000004) {
        fputs("FAIL: completed frame must yield before the next VRAM clear\n",stderr);
        return 1;
    }
    puts("PASS complete frame yield");
    return 0;
}
