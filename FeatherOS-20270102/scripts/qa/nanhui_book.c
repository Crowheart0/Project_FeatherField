#define GAME_PREVIEW
#include <stdio.h>
#include "game.c"
int main(void) {
    rules_init(&game_state);
    game_state.phase=FIELD_BOOK;
    game_state.journal_return=PLAY;
    game_state.region=game_state.book_region=game_state.trip_region=0;
    game_state.trail_mode=1;
    game_state.wish=1;
    if(!(plan_options(&game_state)&2))return 2;
    for(int page=1;page<=3;page+=2){
        game_state.book_page=page;
        book_screen();
        for(int i=0;i<240*160;i++)
            for(int shift=0;shift<=10;shift+=5)
                putchar(((preview_pixels[i]>>shift)&31)<<3);
    }
    return ferror(stdout);
}
