/* Host renderer: the four raptors in the atlas/tile pose, at 3x. */
#define GAME_PREVIEW
#include "game.c"
#include <stdio.h>
#include <stdlib.h>

static void save(const char *path) {
    FILE *f = fopen(path, "wb");
    if (!f) { perror(path); exit(1); }
    fputs("P6\n240 80\n255\n", f);
    for (unsigned i = 0; i < 240 * 160; i++) {
        unsigned v = preview_pixels[i];
        fputc((v & 31) * 255 / 31, f);
        fputc(((v >> 5) & 31) * 255 / 31, f);
        fputc(((v >> 10) & 31) * 255 / 31, f);
    }
    fclose(f);
}

int main(void) {
    for (unsigned i = 0; i < 240 * 160; i++) preview_pixels[i] = RGB(9, 11, 10);
    bird(6, 34, 46, 0);
    bird(8, 90, 46, 0);
    bird(22, 146, 46, 0);
    bird(25, 202, 46, 0);
    bird(0, 34, 118, 0);
    bird(24, 106, 118, 0);
    save("build/badgeshots/raptors.ppm");
    printf("raptors done\n");
    return 0;
}
