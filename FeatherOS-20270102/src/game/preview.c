/* Native renderer for inspecting every screen without emulator dependencies.
 * gcc -std=c99 -O2 -Ibuild/game_assets src/game/preview.c src/game/rules.c -o build/game_preview
 * build/game_preview build/game_assets
 * This is a preview only; device acceptance tests run the actual ROM in QEMU.
 */
#define GAME_PREVIEW
#include "game.c"
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static void save(const char *dir,const char *name) {
    char path[1024]; snprintf(path,sizeof(path),"%s/%s.ppm",dir,name);
    FILE *f=fopen(path,"wb"); if(!f) {perror(path);exit(1);}
    fputs("P6\n240 160\n255\n",f);
    for(unsigned i=0;i<240*160;i++) {
        unsigned v=preview_pixels[i];
        fputc((v&31)*255/31,f); fputc(((v>>5)&31)*255/31,f); fputc(((v>>10)&31)*255/31,f);
    }
    fclose(f);
}
/* Check the actual framebuffer, including field -> camera selection changes. */
static void check_subject(unsigned id,int flying) {
    Color art[38*27];unsigned checked=0;
    if(flying) bird_flight_pixels(art,id,(game_state.flight_ticks/16)&1);
    else bird_pixels(art,(int)id,0);
    int cx=lens_flight_x(game_state.camera_x),cy=lens_flight_y(game_state.camera_y)+18;
    for(int y=0;y<27;y++) for(int x=0;x<38;x++) {
        if(art[y*38+x]==0x8000u) continue;
        int px=FOCUS_AREA_X+12+2*x,py=FOCUS_AREA_Y+4+2*y;
        if(game_state.phase!=PLAY) {
            int bx=flying?game_state.bird_x:watch_bird_x();
            int by=flying?game_state.bird_y:watch_bird_y();
            px=bx+2*(flying && game_state.flight_dx<0?22-x:x-22);
            py=by+2*(y-13);
            if(flying && abs(px-cx)<=FRAME_HALF_W && abs(py-cy)<=FRAME_HALF_H) continue;
            if(!flying && abs(px-bx)>26 && abs(py-by)>16) continue;
        } else {
            int offset=(int)(game_state.bird_x-game_state.camera_x);
            if(offset<-20)offset=-20;
            if(offset>20)offset=20;
            int lift=(int)game_state.bird_y;
            if(lift<-6)lift=-6;
            if(lift>6)lift=6;
            px=FOCUS_AREA_X+12+x+offset;
            py=FOCUS_AREA_Y+4+y+lift;
        }
        int half=lens_width(py);
        if(half<0 || (abs(px-LENS_LEFT)>half && abs(px-LENS_RIGHT)>half)) continue;
        if(preview_pixels[py*240+px]!=art[y*38+x]) {
            fprintf(stderr,"Wrong species %u pixel at %d,%d (%s)\n",id,px,py,flying?"flying":"perched");
            exit(1);
        }
        checked++;
    }
    if(checked<75) {fprintf(stderr,"Too few subject pixels in lens: %u (phase %u bird %d,%d cam %d,%d idle %u)\n",
                            checked,game_state.phase,game_state.bird_x,game_state.bird_y,
                            game_state.camera_x,game_state.camera_y,game_state.idle_ticks);exit(1);}
}
static void verify_field_changes(const char *dir) {
    GameState original=game_state;
    game_state.region=game_state.habitat=game_state.selection=game_state.idle_ticks=0;
    game_state.random_state=0;game_state.phase=PLAY;
    redraw();check_subject(0,0);
    rules_input(&game_state,KEY_A);            /* PLAY -> PAN, the spot rolls */
    game_state.camera_x=game_state.bird_x;
    game_state.camera_y=game_state.bird_y;
    rules_input(&game_state,KEY_A);            /* PAN -> the watch */
    game_state.focus_pos=rules_focus_start(&game_state);
    redraw();check_subject(0,0);
    rules_input(&game_state,KEY_A);
    if(game_state.phase!=HAPPY) exit(1);
    redraw();
    while(game_state.phase==HAPPY) rules_tick(&game_state,0);
    /* Use the actual input path after recording the robin. */
    rules_input(&game_state,KEY_RIGHT);
    if(selected_species()!=3) exit(1);
    game_state.idle_ticks=0;
    redraw();check_subject(3,0);save(dir,"field-duck");
    /* Each species now holds its own activity through search and shutter. */
    GameState duck=game_state;
    static const unsigned actors[]={3,0,2,8};
    static const char *const names[]={"idle-eating","idle-singing","idle-sleeping","idle-flight"};
    uint32_t hashes[4];
    for(unsigned i=0;i<4;i++) {
        game_state.habitat=actors[i]/3;game_state.selection=actors[i]%3;
        game_state.time=birds[actors[i]].preferred;game_state.idle_ticks=32;
        if(field_activity(&game_state)!=i){fprintf(stderr,"Wrong activity %u\n",i);exit(1);}
        redraw();save(dir,names[i]);
        uint32_t hash=2166136261u;
        for(int y=FOCUS_AREA_Y;y<FOCUS_AREA_Y+FOCUS_AREA_H;y++)
            for(int x=FOCUS_AREA_X;x<FOCUS_AREA_X+FOCUS_AREA_W;x++)
                hash=(hash^preview_pixels[y*240+x])*16777619u;
        for(unsigned j=0;j<i;j++) if(hashes[j]==hash) exit(1);
        hashes[i]=hash;
    }
    game_state=duck;game_state.idle_ticks=game_state.random_state=0;
    rules_input(&game_state,KEY_A);            /* PLAY -> PAN, the spot rolls */
    game_state.camera_x=game_state.bird_x;
    game_state.camera_y=game_state.bird_y;
    rules_input(&game_state,KEY_A);            /* PAN -> the watch */
    game_state.focus_pos=rules_focus_start(&game_state);
    redraw();check_subject(3,0);save(dir,"camera-duck");
    rules_input(&game_state,KEY_B);game_state.random_state=1024;
    rules_input(&game_state,KEY_A);            /* PLAY -> PAN, the spot rolls */
    game_state.camera_x=game_state.bird_x;
    game_state.camera_y=game_state.bird_y;
    game_state.random_state=0x80000000u;
    rules_input(&game_state,KEY_A);            /* PAN -> the flight watch */
    if(game_state.phase!=FRAMING) exit(1);
    game_state.camera_x=game_state.bird_x;game_state.camera_y=game_state.bird_y;
    redraw();check_subject(3,1);save(dir,"flight-duck");
    rules_input(&game_state,KEY_B);rules_input(&game_state,KEY_DOWN);
    game_state.idle_ticks=0;
    game_state.time=0;game_state.idle_ticks=0;
    redraw();check_subject(4,0);
    if(preview_pixels[0]!=INK || preview_pixels[50*240+5]!=INK ||
       preview_pixels[5*240+120]!=INK || preview_pixels[94*240+120]!=INK)
        {fprintf(stderr,"Binocular mask mismatch\n");exit(1);}
    game_state=original;redraw();
}
int main(int argc,char **argv) {
    const char *dir=argc>1?argv[1]:".";
    rules_init(&game_state); redraw(); save(dir,"title");
    rules_input(&game_state,KEY_A);redraw();save(dir,"wardrobe");
    rules_input(&game_state,KEY_START);redraw();save(dir,"tutorial");
    rules_input(&game_state,KEY_START);redraw();save(dir,"map-east");
    rules_input(&game_state,KEY_A);redraw();save(dir,"birder-dialogue");
    rules_input(&game_state,KEY_A);rules_input(&game_state,KEY_A);redraw();save(dir,"guide-choice");
    rules_input(&game_state,KEY_START);redraw();
    if(game_state.phase!=PLAY) {fprintf(stderr,"Guide did not start survey\n");return 1;}
    verify_field_changes(dir);
    for(unsigned i=0;i<9;i++) {
        char name[20]; game_state.habitat=i/3; game_state.selection=i%3;
        redraw(); snprintf(name,sizeof(name),"bird-%u",i);save(dir,name);
    }
    game_state.habitat=1;game_state.selection=2;game_state.time=2;
    game_state.flock_ticks=0;game_state.random_state=0;
    rules_input(&game_state,KEY_A);
    game_state.camera_x=game_state.bird_x;game_state.camera_y=game_state.bird_y;
    rules_input(&game_state,KEY_A);game_state.focus_pos=rules_focus_start(&game_state)+3;
    redraw();save(dir,"focus");
    for(unsigned level=0;level<6;level++) {
        static const unsigned distances[6]={0,1,2,4,7,11};char name[24];
        game_state.focus_pos=rules_focus_start(&game_state)-distances[level];
        redraw();snprintf(name,sizeof name,"focus-blur-%u",level);save(dir,name);
    }
    /* Incremental cursor movement must match a fresh full render, including bounces. */
    static Color incremental[240*160];
    for(unsigned tick=0;tick<600;tick++) {
        unsigned previous_pos=game_state.focus_pos;
        if(rules_tick(&game_state,0)) {
            focus_cursor(previous_pos);memcpy(incremental,preview_pixels,sizeof incremental);
            focusing();
            if(memcmp(incremental,preview_pixels,sizeof incremental)) {
                fprintf(stderr,"Focus cursor rendering mismatch at tick %u\n",tick);return 1;
            }
        }
    }
    game_state.focus_pos=rules_focus_start(&game_state);rules_input(&game_state,KEY_A);
    if(game_state.phase!=FOCUS || game_state.focus_stage!=1) return 1;
    draw_input_change(FOCUS);
    memcpy(incremental,preview_pixels,sizeof incremental);
    focusing();
    if(memcmp(incremental,preview_pixels,sizeof incremental)) return 1;
    save(dir,"follow-shutter");
    game_state.focus_pos=rules_focus_start(&game_state);rules_input(&game_state,KEY_A);
    if(game_state.phase!=HAPPY) {fprintf(stderr,"Missing success feedback\n");return 1;}
    for(unsigned frame=0;frame<6;frame++) {
        char name[24];game_state.focus_ticks=frame*12;redraw();
        snprintf(name,sizeof name,"focus-happy-%u",frame);save(dir,name);
    }
    game_state.seen=341;game_state.phase=JOURNAL;redraw();save(dir,"journal");
    game_state.seen=511;game_state.score=76;game_state.stamps=7;game_state.phase=RESULTS;redraw();save(dir,"results");
    game_state.unlocked=REGION_COUNT-1;
    game_state.cleared_mask|=1;game_state.reward_flags&=~1u;
    game_state.region=game_state.map_book=0;game_state.phase=NPC_DIALOG;
    game_state.guide_step=3;redraw();save(dir,"reward-talk");
    game_state.guide_step=7;redraw();save(dir,"reward-gift");
    game_state.reward_flags|=1;game_state.pin=PRIZE_PIN_TIDE;
    game_state.filter=0;game_state.phase=WARDROBE;game_state.wardrobe_row=5;
    redraw();save(dir,"wardrobe-pin");
    game_state.reward_flags|=1u<<2;game_state.filter=FILTER_SEPIA;
    game_state.wardrobe_row=6;redraw();save(dir,"wardrobe-lens");
    game_state.phase=PLAY;game_state.habitat=0;game_state.selection=0;
    game_state.idle_ticks=0;redraw();save(dir,"field-sepia");
    game_state.filter=FILTER_MOON;redraw();save(dir,"field-moon");
    game_state.filter=FILTER_INK;redraw();save(dir,"field-ink");
    game_state.filter=0;game_state.pin=0;game_state.reward_flags=0;
    game_state.region=game_state.map_book=SEA_MAP;game_state.phase=OVERWORLD;
    game_state.map_x=world_spawn_x(SEA_MAP);game_state.map_y=world_spawn_y(SEA_MAP);
    game_state.crew=(1u<<0)|(1u<<3)|(1u<<6)|(1u<<9);
    redraw();save(dir,"map-12-sea");
    game_state.phase=SEA_PORT;redraw();save(dir,"sea-port");
    game_state.phase=PLAY;game_state.habitat=0;game_state.selection=0;game_state.idle_ticks=0;
    redraw();save(dir,"bird-30-booby");
    game_state.habitat=1;game_state.selection=1;redraw();save(dir,"bird-33-tropicbird");
    game_state.habitat=2;game_state.selection=2;redraw();save(dir,"bird-36-petrel");
    /* The hang-state repro: the sea field with a full trip state on day 3. */
    game_state.habitat=0;game_state.selection=0;game_state.day=3;game_state.time=2;
    game_state.seen=7;game_state.stamps=4;game_state.score=22;game_state.filter=1;
    redraw();save(dir,"sea-hang-repro");
    game_state.habitat=1;game_state.selection=2;redraw();save(dir,"sea-hang-repro-2");
    game_state.phase=SEAWATCH;game_state.sea_day=1;game_state.sea_clock=120;
    game_state.scope=0;game_state.sea_count=3;game_state.sea_best=5;
    game_state.flock[0].state=SEA_MARK;game_state.flock[0].x=90*16;game_state.flock[0].y=40;
    game_state.flock[0].size=0;game_state.flock[0].speed=10;game_state.flock[0].species=37;
    game_state.flock[1].state=SEA_MARK;game_state.flock[1].x=150*16;game_state.flock[1].y=70;
    game_state.flock[1].size=2;game_state.flock[1].speed=-28;game_state.flock[1].species=33;
    game_state.flock[2].state=SEA_TALLIED;game_state.flock[2].x=205*16;game_state.flock[2].y=92;
    game_state.flock[2].size=1;game_state.flock[2].speed=-19;game_state.flock[2].species=36;
    redraw();save(dir,"seawatch-binocular");
    game_state.scope=1;redraw();save(dir,"seawatch-monocular");
    game_state.phase=TITLE;game_state.idle_ticks=0;game_state.menu_row=0;
    redraw();save(dir,"title-new");
    game_state.menu_row=2;redraw();save(dir,"title-menu");
    game_state.phase=ABOUT;redraw();save(dir,"about");
    game_state.phase=PAN;game_state.bird_x=-20;game_state.bird_y=4;game_state.camera_x=0;
    game_state.habitat=0;game_state.selection=0;game_state.idle_ticks=0;
    redraw();save(dir,"field-pan");
    game_state.reward_flags=(1u<<0)|(1u<<3)|(1u<<6);
    game_state.phase=GIFTS;game_state.menu_row=0;redraw();save(dir,"gifts");
    game_state.phase=PAUSE;game_state.menu_row=4;game_state.menu_screen=0;redraw();save(dir,"pause-keepsakes");
    game_state.phase=ROUTES;game_state.route_cursor=REGION_COUNT;redraw();save(dir,"routes-keepsakes");
    game_state.phase=REWARD_ANIM;game_state.focus_ticks=42;game_state.region=0;
    redraw();save(dir,"reward-anim");
    game_state.focus_ticks=0;game_state.phase=OVERWORLD;game_state.region=game_state.map_book=0;
    game_state.map_x=2;game_state.map_y=4;redraw();save(dir,"map-00");
    for(unsigned map=0;map<REGION_COUNT;map++) {
        char name[20];
        game_state.region=game_state.map_book=map;game_state.phase=OVERWORLD;
        game_state.map_x=world_guide_x(map)-1;game_state.map_y=world_guide_y(map);
        redraw();snprintf(name,sizeof name,"map-%02u",map);save(dir,name);
    }
    game_state.phase=ROUTES;redraw();save(dir,"routes");
    game_state.phase=ACHIEVEMENTS;game_state.badges=1;redraw();save(dir,"badges");
    game_state.atlas_seen=((1u<<30)-1)|(3u<<30);game_state.atlas_high=0x7fu;game_state.phase=JOURNAL;
    for(unsigned page=0;page<(SPECIES_COUNT+5)/6;page++) {char name[16];game_state.atlas_page=page;redraw();snprintf(name,sizeof name,"atlas-%u",page);save(dir,name);}
    /* The fourth title row is the free test walk; it lands on the route picker. */
    rules_init(&game_state);
    for(unsigned i=0;i<3;i++) rules_input(&game_state,KEY_DOWN);
    redraw();save(dir,"title-test");
    rules_input(&game_state,KEY_A);redraw();save(dir,"routes-test");
    if(game_state.phase!=ROUTES || !game_state.assist) {
        fprintf(stderr,"Test mode did not open the routes\n");return 1;
    }
    game_state.phase=SEA_PORT;redraw();save(dir,"sea-port-assist");
    game_state.phase=OVERWORLD;game_state.map_book=game_state.region=0;
    game_state.map_x=world_dock_x(0);game_state.map_y=world_dock_y(0)+1;
    redraw();save(dir,"map-dock-assist");
    return 0;
}
