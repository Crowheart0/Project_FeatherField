#include "platform.h"
#include "../game/rules.h"
#include <stddef.h>
extern const unsigned char _binary_build_feather_gba_start[],_binary_build_feather_gba_end[];
extern int core_tests(void (*out)(const char *,int));
extern int game_rules_selftest(void);
Gba game;
/* Read-only observation address for QMP tests; never used to inject game state. */
uint32_t game_state_view;
static EventQueue input;
static unsigned keys,loops,frames;
static int diagnostic=1;
static void test_result(const char *id,int ok) {uart_puts("TEST ");uart_puts(id);uart_puts(ok?" PASS\n":" FAIL\n");}
static void status(void) {
    uart_puts("STAT us=");uart_num(clock_us());uart_puts(" ins=");uart_num(game.instructions);
    uart_puts(" audio=");uart_num(audio_count());uart_puts(" loops=");uart_num(loops);
    uart_puts(" frames=");uart_num(frames);uart_puts(" playing=");uart_num(audio_playing());
    uart_puts(" track=");uart_num(audio_track());uart_puts(" trackpos=");uart_num(audio_track_position());
    uart_puts(" switches=");uart_num(audio_switch_count());
    uart_puts(" snapshot=");uart_num(snapshot_valid());uart_puts(" fault=");uart_num(game.fault);
    uart_puts(" phase=");uart_num(gba_read(&game,0x02000004,4));
    uart_puts(" habitat=");uart_num(gba_read(&game,0x02000008,4));
    uart_puts(" energy=");uart_num(gba_read(&game,0x02000010,4));
    uart_puts(" day=");uart_num(gba_read(&game,0x02000014,4));
    uart_puts(" score=");uart_num(gba_read(&game,0x0200001c,4));
    uart_puts(" seen=");uart_num(gba_read(&game,0x02000020,4));uart_puts("\n");
}
static void sync_map_music(void) {
    const unsigned state=0x02000000u;
    if(gba_read(&game,state,4)==0x46454154u) {
        unsigned map=gba_read(&game,state+offsetof(GameState,region),4);
        audio_select(map/3);
    }
}
static void hud(void) {
    unsigned ink=0xe8e6cf;
    screen_rect(0,420,640,60,0x193b36);
    screen_text(28,431,"ARROWS EXPLORE   Z OBSERVE   X REST   ENTER NEW TRIP",ink,1);
    screen_text(28,445,"P MUSIC   F5 SNAPSHOT   F9 RESTORE   F10 MONITOR",ink,1);
    if(diagnostic) {
        screen_text(28,463,"VM",0x9fc6a7,1);screen_number(48,463,game.instructions,ink);
        screen_text(148,463,"PCM",0x9fc6a7,1);screen_number(178,463,audio_count(),ink);
        screen_text(276,463,"TICKS",0x9fc6a7,1);screen_number(318,463,loops,ink);
        screen_text(420,463,snapshot_valid()?"SNAP READY":"SNAP EMPTY",ink,1);
        screen_text(520,463,audio_playing()?"MUSIC ON":"MUSIC OFF",ink,1);
    }
}
void kernel_main(void) {
    platform_init();uart_puts("BOOT FeatherOS ARM926 versatilepb\n");
    unsigned failed=core_tests(test_result);
    int game_result=game_rules_selftest();test_result("GAME-01",game_result==0);failed+=(game_result!=0);
    uart_puts("SELFTEST failures=");uart_num(failed);uart_puts("\n");
    gba_init(&game,_binary_build_feather_gba_start,(unsigned)(_binary_build_feather_gba_end-_binary_build_feather_gba_start));
    game_state_view=(uint32_t)game.ewram;
    screen_rect(0,0,640,480,0xe8e6cf);screen_rect(0,0,640,70,0x193b36);
    screen_text(28,18,"FEATHER OS",0xe8e6cf,3);screen_text(400,22,"A FIELD GUIDE TO SLOW DAYS",0xb8c9a5,1);
    screen_text(400,39,"ARM KERNEL / GBA / PCM",0xb8c9a5,1);
    screen_rect(76,86,488,328,0x193b36);hud();
    uart_puts("READY ROM=");uart_num(game.rom_size);uart_puts("\n");
    unsigned last=clock_us(),row=0; int reported=0;
    for(;;) {
        keyboard_poll(&input);unsigned code;
        for(unsigned n=0;n<32 && queue_pop(&input,&code);n++) {
            int command=keyboard_decode(code,&keys);
            if(command=='P') {audio_toggle();uart_puts("EVENT MUSIC\n");}
            if(command=='S') {snapshot_save(&game);uart_puts("EVENT SNAPSHOT SAVED\n");}
            if(command=='L') {
                int restored=snapshot_load(&game);
                if(restored) sync_map_music();
                uart_puts(restored?"EVENT SNAPSHOT RESTORED\n":"EVENT SNAPSHOT EMPTY\n");reported=0;
            }
            if(command=='D') {diagnostic=!diagnostic;uart_puts("EVENT MONITOR\n");}
        }
        gba_keys(&game,keys);audio_pump();
        gba_run(&game,2048);sync_map_music();audio_pump();
        screen_game_rows(&game,row,8);row+=8;if(row==160){row=0;frames++;}
        loops++;
        if(game.fault && !reported) {
            uart_puts("FAULT code=");uart_num(game.fault);uart_puts(" pc=");uart_hex(game.fault_pc);
            uart_puts(" op=");uart_hex(game.fault_op);uart_puts("\n");reported=1;
            screen_text(100,75,"VM FAULT - SEE SERIAL LOG",0xa32820,1);
        }
        if((unsigned)(clock_us()-last)>=1000000) {last=clock_us();status();hud();}
    }
}
