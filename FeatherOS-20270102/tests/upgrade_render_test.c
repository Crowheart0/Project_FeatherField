#define GAME_PREVIEW
#include "../src/game/game.c"
#include <stdio.h>
#include <string.h>
static int errors;
#define CHECK(c) do{ if(!(c)){printf("FAIL line %d: %s\n",__LINE__,#c);errors++;} }while(0)
/* Draw each expected glyph separately and check its ink on the prior frame. */
static int label(int x,int y,const char *s,Color c) {
    static Color old[240*160];memcpy(old,preview_pixels,sizeof old);
    for(int i=0;i<240*160;i++)preview_pixels[i]=0x8000;
    text(x,y,s,c,1);int n=0,valid=1;
    for(int i=0;i<240*160;i++)if(preview_pixels[i]!=0x8000){n++;if(old[i]!=c)valid=0;}
    memcpy(preview_pixels,old,sizeof old);return n>0 && valid;
}
int main(void) {
    rules_init(&game_state);
    game_state.phase=RESULTS;game_state.seen=3;game_state.region_seen[0]=511;
    redraw(); CHECK(label(16,78,"TRIP",PAPER));CHECK(label(128,78,"SITE",PAPER));
    CHECK(label(60,78,"2",GOLD));CHECK(label(172,78,"9",GOLD));
    game_state.region=3;game_state.phase=FOCUS;game_state.habitat=0;game_state.selection=0;
    CHECK(gold_visible());redraw();CHECK(label(8,113,"GOLD +1 ENERGY",INK));
    /* Moving both labels up one row must leave a gap above the pointer. */
    for(int x=0;x<240;x++)CHECK(preview_pixels[120*240+x]==PAPER);
    game_state.focus_misses=1;CHECK(!gold_visible());
    game_state.focus_misses=0;game_state.selection=1;CHECK(!gold_visible());
    game_state.focus_stage=1;CHECK(gold_visible());
    game_state.phase=HAPPY;game_state.energy_earned=1;redraw();
    CHECK(label(136,125,"+1 ENERGY",GREEN));
    game_state.energy_earned=0;redraw();CHECK(!label(136,125,"+1 ENERGY",GREEN));
    game_state.region=9;game_state.message=MSG_STAMP;redraw();CHECK(label(136,125,"BIRCH GUARD",GREEN));
    game_state.region=10;redraw();CHECK(label(136,125,"MIRROR +4",GREEN));
    game_state.region=game_state.map_book=SEA_MAP;game_state.phase=NPC_DIALOG;
    game_state.guide_step=2;redraw();
    CHECK(label(13,112,"INNER CHANNEL",WHITE));CHECK(label(13,124,"OPEN WATER",INK));
    CHECK(label(130,112,"5 SPECIES",WHITE));CHECK(label(130,124,"9 SPECIES",INK));
    game_state.reply=1;guide_page_update();CHECK(label(130,124,"9 SPECIES",WHITE));
    game_state.guide_step=6;guide_page_update();CHECK(label(215,70,"/7",INK));
    printf("Upgrade renderer: %d failures\n",errors);
    return errors!=0;
}
