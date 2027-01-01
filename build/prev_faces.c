/* Host renderer: the three OLD FEN expressions side by side, at 3x. */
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
    boatman_portrait(10, 20, 0);
    boatman_portrait(60, 20, 1);
    boatman_portrait(110, 20, 2);
    boatman_portrait(160, 20, 0);
    save("build/badgeshots/faces.ppm");
    printf("faces done\n");
    return 0;
}
