/* Native pixel regressions for dialogue pages, keepsakes, and routes.
 * cc -std=c99 -O2 -Ibuild/game_assets tests/ui_pages_render_test.c src/game/rules.c -o /tmp/ui_pages_render_test
 */
#define GAME_PREVIEW
#include "../src/game/game.c"
#include <stdio.h>
#include <string.h>

static Color saved_page[240*160];
static unsigned compared,failed;
static void expect(int ok,const char *why) {
    if(!ok){fprintf(stderr,"FAIL: %s\n",why);failed++;}
}
static void compare_full(void (*full)(void),const char *why) {
    memcpy(saved_page,preview_pixels,sizeof saved_page);
    for(unsigned i=0;i<240u*160u;i++)preview_pixels[i]=0x7fffu;
    full();
    expect(!memcmp(saved_page,preview_pixels,sizeof saved_page),why);
    compared++;
}
static void preserve_header(void (*update)(void)) {
    Color original=preview_pixels[0];
    preview_pixels[0]=0x1234u;
    update();
    expect(preview_pixels[0]==0x1234u,"local page update leaves header untouched");
    preview_pixels[0]=original;
}
static void dialogues(void) {
    for(unsigned id=0;id<REGION_COUNT;id++)for(unsigned mode=0;mode<3;mode++){
        rules_init(&game_state);
        game_state.phase=NPC_DIALOG;game_state.region=game_state.map_book=id;
        if(mode) game_state.cleared_mask=1u<<id;
        if(mode==1) game_state.reward_flags=1u<<id;
        unsigned last=mode==2?7:mode==1?6:5;
        guide_screen();
        for(unsigned branch=0;branch<2;branch++){
            game_state.branch=branch;
            for(unsigned step=0;step<=last;step++){
                game_state.guide_step=step;
                preserve_header(guide_page_update);
                compare_full(guide_screen,"every dialogue step matches a complete frame");
                if(step==2 && mode!=2){
                    game_state.reply^=1;
                    preserve_header(guide_page_update);
                    compare_full(guide_screen,"reply toggle has no stale text or highlights");
                    expect(local_talk[id].question[0] && strlen(local_talk[id].question)<=30,
                           "local choice prompt fits beside the portrait");
                }
            }
            for(unsigned step=last;step;step--){
                game_state.guide_step=step-1;
                preserve_header(guide_page_update);
                compare_full(guide_screen,"backwards dialogue pages restore the full portrait");
            }
        }
    }
    /* Returning from sea must still resolve the NPC belonging to the map. */
    rules_init(&game_state);game_state.phase=NPC_DIALOG;
    game_state.map_book=7;game_state.region=SEA_MAP;game_state.guide_step=2;
    guide_screen();memcpy(saved_page,preview_pixels,sizeof saved_page);
    game_state.region=7;guide_screen();
    expect(!memcmp(saved_page,preview_pixels,sizeof saved_page),"sea region cannot leak wharf dialogue onto a land map");
}
static void keepsakes(void) {
    rules_init(&game_state);game_state.phase=GIFTS;
    gifts_screen();compare_full(gifts_screen,"empty keepsake case renders consistently");
    game_state.reward_flags=(1u<<REGION_COUNT)-1;game_state.about_gift=1;game_state.sea_gift=1;
    gifts_screen();
    expect(gift_slot_count(&game_state)==14,"all fourteen keepsakes are included");
    for(unsigned id=0;id<=REGION_COUNT+1;id++){
        game_state.menu_row=id;preserve_header(gift_details);
        compare_full(gifts_screen,"browsing every gift matches a complete frame");
        for(unsigned y=136;y<139;y++)for(unsigned x=0;x<240;x++)
            expect(preview_pixels[y*240+x]==PAPER,"note and pagination have a clear gap");
        for(unsigned y=144;y<147;y++)for(unsigned x=0;x<240;x++)
            expect(preview_pixels[y*240+x]==PAPER,"pagination and footer have a clear gap");
        /* Render the full note without pagination, then compare all note pixels
           with the actual case to detect even a single covered letter. */
        memcpy(saved_page,preview_pixels,sizeof saved_page);
        rect(0,99,240,37,PAPER);
        const char *rest=notebook_lines_bounded(11,99,36,136,reward_gift_note(id),INK);
        expect(!*rest,"every gift note fits in its bounded text area without truncation");
        expect(!memcmp(saved_page+99*240,preview_pixels+99*240,37*240*sizeof(Color)),
               "gift pagination never overwrites note glyphs");
    }
    /* Adversarial text must stop before the pagination band. */
    rect(0,0,240,160,PAPER);
    const char *rest=notebook_lines_bounded(11,99,36,136,
        "ONE TWO THREE FOUR FIVE SIX SEVEN EIGHT NINE TEN ELEVEN TWELVE THIRTEEN "
        "FOURTEEN FIFTEEN SIXTEEN SEVENTEEN EIGHTEEN NINETEEN TWENTY TWENTY-ONE "
        "TWENTY-TWO TWENTY-THREE TWENTY-FOUR TWENTY-FIVE",INK);
    expect(*rest!=0,"bounded wrapping reports overflow for longer future content");
    for(unsigned y=136;y<160;y++)for(unsigned x=0;x<240;x++)
        expect(preview_pixels[y*240+x]==PAPER,"bounded wrapping cannot paint outside the note area");
}
/* Check the entire label, including every ink pixel and its background.
 * Use the approved deep brown explicitly, independently of CARD_BROWN. */
static void check_route_ink(int x,int y,const char *name,Color bg) {
    int w=(int)strlen(name)*6;
    expect(w>0 && x+w<=240 && y+7<=160,"route name fits");
    if(w<=0 || x+w>240 || y+7>160)return;
    memcpy(saved_page,preview_pixels,sizeof saved_page);
    rect(x,y,w,7,bg);
    text(x,y,name,RGB(13,7,3),1);
    unsigned ink=0,wrong=0;
    for(int j=y;j<y+7;j++)for(int i=x;i<x+w;i++){
        ink+=preview_pixels[j*240+i]==RGB(13,7,3);
        wrong+=preview_pixels[j*240+i]!=saved_page[j*240+i];
    }
    expect(ink>0 && !wrong,"full current route label in deep brown with intact background");
    memcpy(preview_pixels,saved_page,sizeof saved_page);
}
static void routes(void) {
    expect(CARD_BROWN==RGB(13,7,3),"approved high-contrast route brown");
    for(unsigned current=0;current<REGION_COUNT;current++)for(unsigned assist=0;assist<2;assist++){
        rules_init(&game_state);game_state.phase=ROUTES;
        game_state.map_book=current;game_state.assist=assist;game_state.unlocked=current;
        game_state.cleared_mask=(1u<<current)-1;
        route_picker();
        unsigned district=current/3;
        int x=3+(district%2)*119,y=32+(district/2)*48+(current%3)*11;
        check_route_ink(x+12,y+2,trail_guides[current].province,
            game_state.route_cursor==current?RGB(27,24,18):PAPER);
        check_route_ink(x+5,23+(district/2)*48,district_names[district],RGB(28,24,17));
        for(unsigned pass=0;pass<2;pass++)for(unsigned row=0;row<=REGION_COUNT;row++){
            game_state.route_cursor=pass?REGION_COUNT-row:row;
            preserve_header(route_update);
            check_route_ink(x+12,y+2,trail_guides[current].province,
                game_state.route_cursor==current?RGB(27,24,18):PAPER);
            check_route_ink(x+5,23+(district/2)*48,district_names[district],RGB(28,24,17));
            compare_full(route_picker,"route cursor update matches full frame for every province and keepsakes");
        }
    }
    game_state.map_book=3;route_update();
    compare_full(route_picker,"changed route context falls back to a full repaint");
}
int main(void) {
    for(unsigned id=0;id<REGION_COUNT;id++){
        rules_init(&game_state);
        game_state.phase=NPC_DIALOG;game_state.region=game_state.map_book=id;
        game_state.guide_step=1;guide_screen();
        expect(rules_input(&game_state,KEY_A),"next-page input is accepted");
        draw_input_change(NPC_DIALOG);
        compare_full(guide_screen,"entering replies removes previous page text and updates portrait");
    }
    rules_init(&game_state);game_state.phase=ROUTES;route_picker();
    preview_pixels[0]=0x1234u;
    expect(rules_input(&game_state,KEY_DOWN),"route cursor input is accepted");
    draw_input_change(ROUTES);
    expect(preview_pixels[0]==0x1234u,"moving the route cursor does not repaint the header");
    dialogues();keepsakes();routes();
    rules_init(&game_state);
    game_state.phase=ACHIEVEMENTS;
    rules_input(&game_state,KEY_LEFT);
    expect(game_state.badge_page==4,"page five exposes both sea badges");
    campaign_badges();
    rules_input(&game_state,KEY_RIGHT);
    expect(game_state.badge_page==0,"wrap from last page");
    game_state.phase=WARDROBE;
    game_state.reward_flags=(1u<<REGION_COUNT)-1;
    game_state.shirt=4;
    wardrobe_screen();
    unsigned reed=0;
    for(int y=37;y<117;y++)for(int x=15;x<88;x++)
        reed+=preview_pixels[y*240+x]==RGB(19,22,12);
    expect(reed>0,"the fifth unlocked shirt has its own mirror palette");
    route_picker();
    expect(!strcmp(wardrobe_row_value(3),"REED"),"the fifth shirt is labelled");
    printf("UI pages regression: %u frame comparisons, %u failures.\n",compared,failed);
    return failed?1:0;
}
