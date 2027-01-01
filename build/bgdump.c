/* Dump the three sea backgrounds at 3x so the horizon and water band can be
 * matched by hand. Not part of the build. */
#define GAME_PREVIEW
#include "../src/game/game.c"
#include <stdio.h>
#include <stdlib.h>
int main(void) {
    for (unsigned b=0;b<3;b++) {
        char name[64]; snprintf(name,sizeof(name),"build/seashots/bg%d.ppm",b);
        FILE *f=fopen(name,"wb");
        fputs("P6\n240 80\n255\n",f);
        for(int i=0;i<240*80;i++) {
            unsigned v=backgrounds[3+b][i];
            fputc((v&31)*255/31,f); fputc(((v>>5)&31)*255/31,f); fputc(((v>>10)&31)*255/31,f);
        }
        fclose(f);
    }
    return 0;
}
