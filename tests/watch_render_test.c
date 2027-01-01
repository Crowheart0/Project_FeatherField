/* Host regression for the masked watch compositor.
 * cc -std=c99 -O2 -Ibuild/game_assets tests/watch_render_test.c src/game/rules.c -o watch_render_test
 */
#define GAME_PREVIEW
#include "../src/game/game.c"
#include <stdio.h>
#include <string.h>

static Color saved_watch[98*240];
static unsigned compared;
static int inside(int x,int y) {
    int half=lens_width(y);
    return half>=0 && ((x>=LENS_LEFT-half && x<=LENS_LEFT+half) ||
                        (x>=LENS_RIGHT-half && x<=LENS_RIGHT+half));
}
static void draw_subject(void) {
    if(game_state.phase==PAN)pan_bird();
    else if(game_state.airborne)flight_frame();
    else focus_bird();
}
static int check_frame(void) {
    draw_subject();
    memcpy(saved_watch,preview_pixels,sizeof(saved_watch));
    for(int y=0;y<98;y++)for(int x=0;x<240;x++){
        if(!inside(x,y) && saved_watch[y*240+x]!=INK){
            fprintf(stderr,"Ink mask damaged at %d,%d phase %u\n",x,y,game_state.phase);
            return 0;
        }
    }
    /* Rebuild from a poisoned display, independently of the previous position. */
    for(unsigned i=0;i<98u*240u;i++)preview_pixels[i]=0x7fffu;
    watch_reset();draw_subject();
    if(memcmp(saved_watch,preview_pixels,sizeof saved_watch)){
        fprintf(stderr,"Incremental mismatch, phase %u camera %d,%d subject %d,%d filter %u\n",
                game_state.phase,game_state.camera_x,game_state.camera_y,
                game_state.bird_x,game_state.bird_y,game_state.filter);
        return 0;
    }
    compared++;
    return 1;
}
static int verify_sharp_subject(int bx,int by) {
    Color art[38*27];
    unsigned id=selected_species();
    int flight=game_state.airborne!=0,flip=flight && game_state.flight_dx<0;
    if(flight) bird_flight_pixels(art,id,(game_state.flight_ticks/16)&1u);
    else if(game_state.phase==HAPPY)bird_pixels(art,(int)id,1);
    else activity_pixels(art,id,field_activity(&game_state),field_activity_beat(&game_state));
    unsigned matched=0;
    for(int v=0;v<27;v++)for(int u=0;u<38;u++){
        Color c=art[v*38+u];if(c==0x8000u)continue;
        for(int dy=0;dy<2;dy++)for(int dx=0;dx<2;dx++){
            int x=bx+2*(flip?22-u:u-22)+dx,y=by+2*(v-13)+dy;
            if(!inside(x,y))continue;
            if(flight && x>=game_state.camera_x-FRAME_HALF_W && x<=game_state.camera_x+FRAME_HALF_W &&
                         y>=game_state.camera_y-FRAME_HALF_H && y<=game_state.camera_y+FRAME_HALF_H)continue;
            if(!flight && ((x<bx-26 || x>bx+26) && (y<by-16 || y>by+16)))continue;
            if(game_state.phase==HAPPY && x>=bx+22 && y<=by-15)continue;
            if(preview_pixels[y*240+x]!=lens_filter(c)){
                fprintf(stderr,"Wrong species/scale/position at %d,%d (bird %u)\n",x,y,id);return 0;
            }
            matched++;
        }
    }
    return matched>=100;
}
int main(void) {
    static const int targets[][2]={{120,56},{48,24},{192,24},{48,82},{192,82},{120,5},{120,95},{-20,23},{265,27},{129,61}};
    static const unsigned subjects[][3]={{0,0,0},{3,1,1},{5,0,2},{11,1,2},{SEA_MAP,1,2}};
    rules_init(&game_state);
    for(unsigned s=0;s<sizeof subjects/sizeof subjects[0];s++){
        game_state.region=subjects[s][0];game_state.habitat=subjects[s][1];game_state.selection=subjects[s][2];
        for(unsigned filter=0;filter<=FILTER_INK;filter++){
            game_state.filter=filter;
            watch_reset();
            for(unsigned i=0;i<sizeof targets/sizeof targets[0];i++){
                int bx=targets[i][0],by=targets[i][1];
                game_state.phase=PAN;game_state.airborne=0;
                game_state.camera_x=-18;game_state.camera_y=7;
                game_state.bird_x=bx-120+game_state.camera_x;game_state.bird_y=by-56+game_state.camera_y;
                game_state.idle_ticks=i*61;
                if(!check_frame())return 1;
                game_state.phase=FOCUS;game_state.focus_pos=rules_focus_start(&game_state);
                if(!check_frame())return 1;
                if(i==9 && !verify_sharp_subject(bx,by))return 1;
                game_state.phase=HAPPY;game_state.focus_ticks=0;
                if(!check_frame())return 1;
                if(i==9 && !verify_sharp_subject(bx,by))return 1;
                game_state.focus_ticks=24;
                if(!check_frame())return 1;
                game_state.phase=FRAMING;game_state.airborne=1;
                game_state.bird_x=bx;game_state.bird_y=by;
                game_state.camera_x=(i&1)?20:220;game_state.camera_y=(i&2)?20:86;
                game_state.flight_dx=(i&1)?-2:2;game_state.flight_ticks=i*19;
                if(!check_frame())return 1;
                game_state.phase=FOCUS;game_state.focus_pos=rules_focus_start(&game_state);
                if(!check_frame())return 1;
                if(i==9 && !verify_sharp_subject(bx,by))return 1;
            }
        }
    }
    /* An atlas record from another province must not gild a local name. */
    game_state.region=game_state.habitat=game_state.selection=0;
    game_state.atlas_seen=1;game_state.region_seen[0]=0;
    game_state.phase=PLAY;caption_top();
    unsigned gold_pixels=0,ink_pixels=0;
    for(int y=100;y<107;y++)for(int x=7;x<239;x++){
        gold_pixels+=preview_pixels[y*240+x]==GOLD;
        ink_pixels+=preview_pixels[y*240+x]==INK;
    }
    if(gold_pixels || !ink_pixels){fputs("Global atlas incorrectly gilded local bird\\n",stderr);return 1;}
    game_state.atlas_seen=0;game_state.region_seen[0]=0;caption_top();gold_pixels=0;
    for(int y=100;y<107;y++)for(int x=7;x<239;x++)gold_pixels+=preview_pixels[y*240+x]==GOLD;
    if(!gold_pixels){fputs("Unrecorded bird was not gilded\\n",stderr);return 1;}
    game_state.phase=PLAY;game_state.badge_banner_ticks=0;gameplay();
    Color scene[240*82];
    memcpy(scene,preview_pixels+16*240,sizeof scene);
    game_state.badge_banner_ticks=180;game_state.badge_banner_id=0;badge_banner();
    if(memcmp(scene,preview_pixels+16*240,sizeof scene))return 1;
    for(unsigned beat=0;beat<8;beat++){game_state.idle_ticks+=16;field_idle();}
    game_state.badge_banner_ticks=0;badge_banner_step();
    for(int y=100;y<107;y++)for(int x=7;x<239;x++)
        if(preview_pixels[y*240+x]==GOLD && game_state.atlas_seen)return 1;
    printf("Watch compositor passed %u masked full/incremental frame checks.\n",compared);
    return 0;
}
