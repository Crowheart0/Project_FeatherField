#include "platform.h"
#include "../game/rules.h"
#include <stddef.h>
extern const unsigned char _binary_build_feather_gba_start[],_binary_build_feather_gba_end[];
extern int core_tests(void (*out)(const char *,int));
extern int game_rules_selftest(void);
Gba game;
/* Read-only observation address for QMP tests; never used to inject game state. */
uint32_t game_state_view;
static EventQueue input, game_keys;
static unsigned keys,loops,frames;
static int diagnostic;
static void test_result(const char *id,int ok) {uart_puts("TEST ");uart_puts(id);uart_puts(ok?" PASS\n":" FAIL\n");}
static void status(void) {
    uart_puts("STAT us=");uart_num(clock_us());uart_puts(" ins=");uart_num(game.instructions);
    uart_puts(" audio=");uart_num(audio_count());uart_puts(" loops=");uart_num(loops);
    uart_puts(" frames=");uart_num(frames);uart_puts(" playing=");uart_num(audio_playing());
    uart_puts(" track=");uart_num(audio_track());uart_puts(" trackpos=");uart_num(audio_track_position());
    uart_puts(" effects=");uart_num(audio_fx_count());uart_puts(" switches=");uart_num(audio_switch_count());
    uart_puts(" snapshot=");uart_num(snapshot_valid());uart_puts(" fault=");uart_num(game.fault);
    uart_puts(" kq=");uart_num(game_keys.count);uart_puts(" iq=");uart_num(input.count);
    uart_puts(" krd=");uart_num(game.keys_read);uart_puts(" kmask=");uart_num(keys);
    uart_puts(" phase=");uart_num(gba_read(&game,0x02000004,4));
    uart_puts(" habitat=");uart_num(gba_read(&game,0x02000008,4));
    uart_puts(" energy=");uart_num(gba_read(&game,0x02000010,4));
    uart_puts(" day=");uart_num(gba_read(&game,0x02000014,4));
    uart_puts(" score=");uart_num(gba_read(&game,0x0200001c,4));
    uart_puts(" seen=");uart_num(gba_read(&game,0x02000020,4));uart_puts("\n");
}
static unsigned audio_off_seen;
static void sync_audio_switches(void) {
    const unsigned state=0x02000000u;
    if(gba_read(&game,state,4)!=0x46454154u) return;
    unsigned off=gba_read(&game,state+offsetof(GameState,audio_off),4);
    unsigned diff=off^audio_off_seen;
    if(diff&1u) audio_toggle();
    if(diff&2u) audio_fx_toggle();
    audio_off_seen=off;
}
static void sync_map_music(void) {
    const unsigned state=0x02000000u;
    if(gba_read(&game,state,4)==0x46454154u) {
        unsigned map=gba_read(&game,state+offsetof(GameState,region),4);
        unsigned bonus=gba_read(&game,state+offsetof(GameState,bonus_track),4);
        /* Track 0 is the title theme, so region tracks start at 1. The sea and
           bonus maps share the last track instead of wrapping onto the title. */
        unsigned phase=gba_read(&game,state+offsetof(GameState,phase),4);
        /* The cover and the field note own the title theme. A keepsake card
           (reward, gifts) must not reselect either: it plays over whatever
           music handed it over, so the cover stays on track 0. */
        if(phase!=18u && phase!=19u) {
            /* The deck, the wharf page and the watch share track 5. */
            unsigned sea=(map>=REGION_COUNT || phase==14u)?1u:0u;
            unsigned main=(phase==0u||phase==17u)?0u:(sea?5u:(1u+map/3u));
            if(main && map<REGION_COUNT && (bonus&(1u<<map))) main=4u;
            audio_select(main);
        }
        static unsigned badge_seen,gift_seen;
        unsigned badge=gba_read(&game,state+offsetof(GameState,badge_ping),4);
        unsigned gift=gba_read(&game,state+offsetof(GameState,gift_ping),4);
        if(badge!=badge_seen) { badge_seen=badge; audio_fx(FX_BADGE); }
        if(gift!=gift_seen) { gift_seen=gift; audio_fx(FX_GIFT); }
        audio_fx(gba_read(&game,state+offsetof(GameState,sound_event),4));
    }
    sync_audio_switches();
}
/* The ROM asks for save/load/reset through one request word; the kernel
   performs the copy against the persistent slot area and answers in place. */
static const uint8_t *rom_image;
static uint32_t rom_bytes;
static void serve_save_request(void) {
    const unsigned state=0x02000000u;
    if(gba_read(&game,state,4)!=0x46454154u) return;
    unsigned request=gba_read(&game,state+offsetof(GameState,save_request),4);
    if(!request) return;
    unsigned cmd=request>>8, slot=request&0xFFu, result=0;
    if(cmd==1) save_slot_write(slot,&game);
    else if(cmd==2) {
        if(save_slot_read(slot,&game)) {
            screen_game_reset();
            game_keys.head=game_keys.tail=game_keys.count=0;
            gba_keys(&game,keys);
            game.keys_read=0;
            audio_fx_reset(gba_read(&game,state+offsetof(GameState,sound_event),4));
            sync_map_music();
        } else result=1;
    } else if(cmd==3) {gba_init(&game,rom_image,rom_bytes);screen_game_reset();}
    for(unsigned i=0;i<SAVE_SLOTS;i++)
        gba_write(&game,state+offsetof(GameState,save_slots)+i*4,save_slot_summary(i),4);
    gba_write(&game,state+offsetof(GameState,save_result),result,4);
    gba_write(&game,state+offsetof(GameState,save_request),0,4);
}
static void hud(void) {
    unsigned ink=0xbdc6b3;
    screen_rect(0,438,640,42,0x192c28);
    screen_text(20,446,"A CONFIRM    B BACK    TAB ATLAS    ENTER MENU",ink,1);
    screen_text(530,446,"F10 MONITOR",ink,1);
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
    rom_image=_binary_build_feather_gba_start;
    rom_bytes=(unsigned)(_binary_build_feather_gba_end-_binary_build_feather_gba_start);
    snapshot_clear(); /* the RAM file may carry a stale quick snapshot across reboots */
    game_state_view=(uint32_t)game.ewram;
    screen_rect(0,0,640,480,0x192c28);
    screen_text(20,20,"FEATHER FIELD",0xb9c4ad,1);
    screen_rect(18,34,604,404,0x596c5d);hud();
    uart_puts("READY ROM=");uart_num(game.rom_size);uart_puts("\n");
    unsigned last=clock_us(); int reported=0;
    for(;;) {
        keyboard_poll(&input);unsigned code;
        for(unsigned n=0;n<32 && game_keys.count<32 && queue_pop(&input,&code);n++) {
            unsigned before=keys;
            int command=keyboard_decode(code,&keys);
            if(before!=keys) queue_push(&game_keys,keys);
            if(command=='M') {audio_fx_toggle();uart_puts("EVENT SOUND EFFECTS\n");}
            if(command=='P') {audio_toggle();uart_puts("EVENT MUSIC\n");}
            if(command=='S') {snapshot_save(&game);uart_puts("EVENT SNAPSHOT SAVED\n");}
            if(command=='L') {
                int restored=snapshot_load(&game);
                if(restored) {
                    screen_game_reset();
                    game_keys.head=game_keys.tail=game_keys.count=0;
                    gba_keys(&game,keys);
                    game.keys_read=0;
                    audio_fx_reset(gba_read(&game,0x02000000u+offsetof(GameState,sound_event),4));
                    sync_map_music();
                }
                uart_puts(restored?"EVENT SNAPSHOT RESTORED\n":"EVENT SNAPSHOT EMPTY\n");reported=0;
            }
            if(command=='D') {diagnostic=!diagnostic;uart_puts("EVENT MONITOR\n");}
        }
        /* Present each physical edge until the cartridge polls KEYINPUT.
           A quick press during a redraw must reach the game before its release. */
        unsigned next_keys;
        if(game.keys_read && queue_pop(&game_keys,&next_keys)) {
            gba_keys(&game,next_keys);
            game.keys_read=0;
        }
        audio_pump();
        if(gba_read(&game,0x02000000u,4)==0x46454154u)
            gba_write(&game,0x02000000u+offsetof(GameState,host_clock),clock_us()/16667u,4);
        gba_run_until_ewram_change(&game,2048,offsetof(GameState,render_seq));
        sync_map_music();serve_save_request();audio_pump();
        frames+=(unsigned)screen_game_present(&game);
        loops++;
        if(game.fault && !reported) {
            uart_puts("FAULT code=");uart_num(game.fault);uart_puts(" pc=");uart_hex(game.fault_pc);
            uart_puts(" op=");uart_hex(game.fault_op);uart_puts("\n");reported=1;
            screen_text(205,20,"VM FAULT - SEE SERIAL LOG",0xa32820,1);
        }
        if((unsigned)(clock_us()-last)>=1000000) {last=clock_us();status();hud();}
    }
}
