#include "platform.h"
#include "../game/rules.h"
#include <stddef.h>
extern const unsigned char _binary_build_feather_gba_start[],_binary_build_feather_gba_end[];
extern int journey_tests(void (*out)(const char *,int));
extern int core_tests(void (*out)(const char *,int));
extern int game_rules_selftest(void);
extern int game_extension_tests(void (*emit)(const char*,int));
extern int state_edges(void (*emit)(const char*,int));
Gba game;
/* Read-only observation address for QMP tests; never used to inject game state. */
uint32_t game_state_view;
static EventQueue input, game_keys;
static unsigned keys,release_mask,loops,frames;
static int diagnostic;
static void test_result(const char *id,int ok) {uart_puts("TEST ");uart_puts(id);uart_puts(ok?" PASS\n":" FAIL\n");}
static void status(void) {
    uart_puts("STAT us=");uart_num(clock_us());uart_puts(" ins=");uart_num(game.instructions);
    uart_puts(" audio=");uart_num(audio_count());uart_puts(" loops=");uart_num(loops);
    uart_puts(" frames=");uart_num(frames);uart_puts(" playing=");uart_num(audio_playing());
    uart_puts(" track=");uart_num(audio_track());uart_puts(" trackpos=");uart_num(audio_track_position());
    uart_puts(" effects=");uart_num(audio_fx_count());uart_puts(" switches=");uart_num(audio_switch_count());
    uart_puts(" fxdrop=");uart_num(audio_fx_dropped());uart_puts(" fxstart=");uart_num(audio_fx_started());
    uart_puts(" fxdone=");uart_num(audio_fx_finished());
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
static unsigned audio_off_seen,restore_audio=1;
static void sync_audio_switches(void) {
    const unsigned state=0x02000000u;
    if(gba_read(&game,state,4)!=0x46454154u) return;
    unsigned off=gba_read(&game,state+offsetof(GameState,audio_off),4);
    unsigned diff=off^audio_off_seen;
    if(diff&1u) audio_toggle();
    if(diff&2u) audio_fx_toggle();
    audio_off_seen=off;
}
static void publish_switches(void) {
    if(gba_read(&game,0x02000000u,4)==0x46454154u)
        gba_write(&game,0x02000000u+offsetof(GameState,audio_off),audio_off_seen,4);
}
static unsigned music_map=0xffffffffu,music_bonus,music_phase;
static void clear_sound_queue(void) {
    const unsigned state=0x02000000u;
    for(unsigned i=0;i<4;i++)
        gba_write(&game,state+offsetof(GameState,sound_queue)+i*4,0,4);
}
static void drain_sound_queue(void) {
    const unsigned state=0x02000000u;
    for(unsigned i=0;i<4;i++) {
        unsigned offset=state+offsetof(GameState,sound_queue)+i*4;
        unsigned event=gba_read(&game,offset,4);
        if(!event) continue;
        audio_fx(event);
        gba_write(&game,offset,0,4);
    }
}
static void sync_map_music(void) {
    const unsigned state=0x02000000u;
    if(gba_read(&game,state,4)==0x46454154u) {
        /* rules_init clears GameState. A soft reset is not an unmute action. */
        if(restore_audio) {publish_switches();restore_audio=0;}
        unsigned map=gba_read(&game,state+offsetof(GameState,region),4);
        unsigned bonus=gba_read(&game,state+offsetof(GameState,bonus_track),4);
        /* Track 0 is the title theme, so region tracks start at 1. The sea uses
           track 5. Sichuan and Liaoning unlock tracks 4 and 6. */
        unsigned phase=gba_read(&game,state+offsetof(GameState,phase),4);
        if(phase==PAUSE || (phase==WARDROBE && gba_read(&game,state+offsetof(GameState,menu_screen),4)==8))
            phase=gba_read(&game,state+offsetof(GameState,pause_return),4);
        /* The cover and the field note own the title theme. A keepsake card
           (reward, gifts) must not reselect either: it plays over whatever
           music handed it over, so the cover stays on track 0. */
        if(music_map!=map || music_bonus!=bonus || music_phase!=phase) {
            music_map=map; music_bonus=bonus; music_phase=phase;
            if(phase!=REWARD_ANIM && phase!=GIFTS) {
                /* The deck, the wharf page and the watch share track 5. */
                unsigned sea=(map>=REGION_COUNT || phase==SEA_PORT || phase==TEAM_PICK)?1u:0u;
                unsigned main=(phase==TITLE||phase==ABOUT)?0u:(sea?5u:(1u+map/3u));
                if(main && !sea && map<REGION_COUNT && (bonus&(1u<<map))) main=map==11u?6u:4u;
                audio_select(main);
            }
        }
        /* Only queued events play. Restoring diagnostic counters must stay silent. */
        drain_sound_queue();
    }
    sync_audio_switches();
}
/* The ROM asks for save/load/reset through one request word; the kernel
   performs the copy against the persistent slot area and answers in place. */
static const uint8_t *rom_image;
static uint32_t rom_bytes;
/* The ROM's last clock sample lives in the saved CPU/stack. Resume the
   published time in the same frame of reference, including mid-redraw.
   Advancing the epoch by whole ticks keeps the fractional remainder and
   unsigned subtraction handles the 32-bit hardware timer wrapping. */
static unsigned cartridge_ticks, tick_epoch_us;
static void publish_clock(void) {
    unsigned elapsed=(clock_us()-tick_epoch_us)/16667u;
    tick_epoch_us+=elapsed*16667u;
    cartridge_ticks+=elapsed;
    gba_write(&game,0x02000000u+offsetof(GameState,host_clock),cartridge_ticks,4);
}
static void resume_game(void) {
    const unsigned state=0x02000000u;
    screen_game_reset();
    game_keys.head=game_keys.tail=game_keys.count=0;
    gba_keys(&game,keys&~release_mask);
    game.keys_read=0;
    publish_switches();
    audio_fx_reset(gba_read(&game,state+offsetof(GameState,sound_event),4));
    clear_sound_queue();
    music_map=0xffffffffu;
    sync_map_music();
    cartridge_ticks=gba_read(&game,state+offsetof(GameState,host_clock),4);
    tick_epoch_us=clock_us();
}
/* The disk is intentionally outside an F5 snapshot. Keep a short-lived token
   for the visible list in the kernel, never in the VM or a persistent slot. */
enum { LIST_NONE, LIST_WAIT, LIST_VISIBLE };
static unsigned write_list,listed_tags[SAVE_SLOTS];
static unsigned recovery_mask;
static void hud_counters(void);
static void list_slots(int saving) {
    const unsigned base=0x02000000u+offsetof(GameState,save_slots);
    write_list=saving?LIST_WAIT:LIST_NONE;
    for(unsigned i=0;i<SAVE_SLOTS;i++) {
        unsigned summary=save_slot_summary(i);
        if(saving)listed_tags[i]=save_slot_tag(i,summary);
        gba_write(&game,base+i*4,summary,4);
    }
}
static void refresh_snapshot_menu(void) {
    const unsigned base=0x02000000u;
    write_list=LIST_NONE;
    if(gba_read(&game,base,4)!=0x46454154u ||
       gba_read(&game,base+offsetof(GameState,phase),4)!=PAUSE) return;
    unsigned screen=gba_read(&game,base+offsetof(GameState,menu_screen),4);
    int saving=screen==1 || screen==3 || screen==6 || screen==MENU_REPLACE;
    int loading=screen==2 || screen==4 || screen==7 || screen==MENU_IMPORT;
    if(!saving && !loading && screen!=MENU_QUIT)return;
    /* Drop any old confirmation, including the save-and-quit intent. Screens
       5/6/7 cause the native menu tick to redraw after reading the new list. */
    gba_write(&game,base+offsetof(GameState,save_request),0,4);
    gba_write(&game,base+offsetof(GameState,save_result),0,4);
    gba_write(&game,base+offsetof(GameState,quit_after_save),0,4);
    gba_write(&game,base+offsetof(GameState,menu_screen),saving?6:loading?7:5,4);
    if(screen==MENU_QUIT)gba_write(&game,base+offsetof(GameState,menu_row),0,4);
    list_slots(saving);
}
/* Disk recovery deliberately requires a fresh key in the load list.
   Neither opening the menu nor restoring an F5 snapshot repairs a disk.
   Keep the original DAMAGED flag and refusal on ordinary A/Enter. */
static void recover_selected_slot(void) {
    const unsigned base=0x02000000u;
    if(game.fault || keys || game_keys.count || !recovery_mask ||
       gba_read(&game,base,4)!=0x46454154u ||
       gba_read(&game,base+offsetof(GameState,phase),4)!=PAUSE ||
       gba_read(&game,base+offsetof(GameState,menu_screen),4)!=2 ||
       gba_read(&game,base+offsetof(GameState,save_request),4))return;
    unsigned slot=gba_read(&game,base+offsetof(GameState,menu_row),4);
    if(slot>=SAVE_SLOTS || !(recovery_mask&(1u<<slot)) ||
       gba_read(&game,base+offsetof(GameState,save_slots)+slot*4,4)!=SLOT_DAMAGED)return;
    if(!save_slot_rollback(slot)) {uart_puts("EVENT ROLLBACK REFUSED\n");return;}
    recovery_mask&=~(1u<<slot);
    refresh_snapshot_menu();
    hud_counters();
    uart_puts("EVENT ROLLBACK SLOT ");uart_num(slot+1);uart_puts("\n");
}
static void serve_save_request(void) {
    const unsigned state=0x02000000u;
    if(game.fault || gba_read(&game,state,4)!=0x46454154u) return;
    unsigned request=gba_read(&game,state+offsetof(GameState,save_request),4);
    if(!request) {
        /* A snapshot may have stopped inside an old confirmation handler.
           Do not authorize a write until the VM has returned to the list. */
        if(write_list==LIST_WAIT && gba_read(&game,state+offsetof(GameState,menu_screen),4)==1 &&
           gba_read(&game,state+offsetof(GameState,phase),4)==PAUSE) write_list=LIST_VISIBLE;
        return;
    }
    unsigned cmd=request>>8, slot=request&0xFFu, result=0;
    if(cmd==1 || cmd==6) {
        unsigned summary=slot<SAVE_SLOTS?save_slot_summary(slot):0;
        if(slot<SAVE_SLOTS && write_list==LIST_VISIBLE &&
           summary==gba_read(&game,state+offsetof(GameState,save_slots)+slot*4,4) &&
           listed_tags[slot]==save_slot_tag(slot,summary)) {
            if(!save_slot_write(slot,&game))result=1;
            else if(recovery_mask&(1u<<slot)) {
                recovery_mask&=~(1u<<slot);hud_counters();
            }
        } else {result=1;uart_puts("EVENT WRITE REFUSED STALE SLOT\n");}
    }
    else if(cmd==2) {
        if(save_slot_read(slot,&game)) resume_game();
        else result=1;
    }
    else if(cmd==5) {
        if(save_import_journal(slot,&game)) {
            audio_fx_reset(0);screen_game_reset();
            music_map=0xffffffffu;sync_map_music();
            result=2;uart_puts("EVENT IMPORT JOURNAL\n");
        } else result=1;
    } else if(cmd!=3 && cmd!=4) result=1;
    if(cmd==3 || (cmd==6 && !result)) {
        restore_audio=1;
        gba_init(&game,rom_image,rom_bytes);screen_game_reset();clear_sound_queue();music_map=0xffffffffu;sync_map_music();
    }
    list_slots(cmd==4 && gba_read(&game,state+offsetof(GameState,menu_screen),4)==6);
    gba_write(&game,state+offsetof(GameState,save_result),result,4);
    gba_write(&game,state+offsetof(GameState,save_request),0,4);
}
static void hud_counters(void) {
    unsigned ink=0xbdc6b3;
    screen_rect(20,462,600,9,0x192c28);
    if(diagnostic) {
        screen_text(28,463,"VM",0x9fc6a7,1);screen_number(48,463,game.instructions,ink);
        screen_text(148,463,"PCM",0x9fc6a7,1);screen_number(178,463,audio_count(),ink);
        screen_text(276,463,"TICKS",0x9fc6a7,1);screen_number(318,463,loops,ink);
        screen_text(420,463,snapshot_valid()?"SNAP READY":"SNAP EMPTY",ink,1);
        screen_text(520,463,audio_playing()?"MUSIC ON":"MUSIC OFF",ink,1);
    } else if(recovery_mask) {
        char slots[SAVE_SLOTS+1];
        for(unsigned i=0;i<SAVE_SLOTS;i++)slots[i]=recovery_mask&(1u<<i)?'1'+i:'-';
        slots[SAVE_SLOTS]=0;
        screen_text(20,463,"INTERRUPTED SAVE",0xffce72,1);
        screen_text(132,463,slots,0xffce72,1);
        screen_text(174,463,"OPEN LOAD AND SELECT DAMAGED SLOT   F8 RECOVER",ink,1);
    }
}
static void hud(void) {
    unsigned ink=0xbdc6b3;
    screen_rect(0,438,640,42,0x192c28);
    screen_text(20,446,"P MUSIC    M EFFECTS    F5 SNAPSHOT    F9 RESTORE",ink,1);
    screen_text(530,446,"F10 MONITOR",ink,1);
    hud_counters();
}
void kernel_main(void) {
    platform_init();uart_puts("BOOT FeatherOS ARM926 versatilepb\n");
    unsigned failed=core_tests(test_result);
    int game_result=game_rules_selftest();test_result("GAME-01",game_result==0);failed+=(game_result!=0);
    failed+=game_extension_tests(test_result);
    failed+=state_edges(test_result);
    failed+=journey_tests(test_result);
    failed+=audio_boot_checks(test_result);
    uart_puts("SELFTEST failures=");uart_num(failed);uart_puts("\n");
    gba_init(&game,_binary_build_feather_gba_start,(unsigned)(_binary_build_feather_gba_end-_binary_build_feather_gba_start));
    rom_image=_binary_build_feather_gba_start;
    rom_bytes=(unsigned)(_binary_build_feather_gba_end-_binary_build_feather_gba_start);
    snapshot_clear(); /* the RAM file may carry a stale quick snapshot across reboots */
    recovery_mask=save_pending_rollbacks();
    if(recovery_mask) {uart_puts("EVENT ROLLBACK AVAILABLE ");uart_num(recovery_mask);uart_puts("\n");}
    game_state_view=(uint32_t)game.ewram;
    screen_rect(0,0,640,480,0x192c28);
    screen_text(20,20,"FEATHER FIELD",0xb9c4ad,1);
    screen_rect(18,34,604,404,0x596c5d);hud();
    uart_puts("READY ROM=");uart_num(game.rom_size);uart_puts("\n");
    unsigned last=clock_us(),last_hud=last,snapshot_track=0; int reported=0;
    for(;;) {
        keyboard_poll(&input);unsigned code;
        /* Preserve every guest edge under normal backpressure. A stopped VM
           cannot drain the queue, so continue decoding the system hotkeys. */
        for(unsigned n=0;n<32 && (game_keys.count<32 || game.fault) && queue_pop(&input,&code);n++) {
            unsigned before=keys&~release_mask;
            int command=keyboard_decode(code,&keys);
            release_mask&=keys;
            if(before!=(keys&~release_mask)) queue_push(&game_keys,keys&~release_mask);
            if(command=='M') {audio_fx_toggle();audio_off_seen^=2u;publish_switches();uart_puts("EVENT SOUND EFFECTS\n");}
            if(command=='P') {audio_toggle();audio_off_seen^=1u;publish_switches();uart_puts("EVENT MUSIC\n");}
            if(command=='R') recover_selected_slot();
            if(command=='S' && game.fault) {uart_puts("EVENT SNAPSHOT BLOCKED\n");continue;}
            if(command=='S') {snapshot_save(&game);
                snapshot_track=audio_track();
                uart_puts("EVENT SNAPSHOT SAVED\n");
            }
            if(command=='L') {
                int restored=snapshot_load(&game);
                if(restored) {
                    /* A held A/Enter must not confirm a menu across F9. */
                    release_mask=keys;
                    refresh_snapshot_menu();
                    if(reported)screen_rect(200,17,425,15,0x192c28);
                    reported=0;
                }
                if(restored) resume_game();
                /* Gift pages inherit their track. Keep live mute switches and position. */
                if(restored && music_map!=0xffffffffu && (music_phase==REWARD_ANIM || music_phase==GIFTS))
                    audio_select(snapshot_track);
                uart_puts(restored?"EVENT SNAPSHOT RESTORED\n":"EVENT SNAPSHOT EMPTY\n");
            }
            if(command=='D') {diagnostic=!diagnostic;hud();uart_puts("EVENT MONITOR\n");}
        }
        /* Present each physical edge until the cartridge polls KEYINPUT.
           A quick press during a redraw must reach the game before its release. */
        unsigned next_keys;
        if(!game.fault && game.keys_read && queue_pop(&game_keys,&next_keys)) {
            gba_keys(&game,next_keys);
            game.keys_read=0;
        }
        audio_pump();
        if(gba_read(&game,0x02000000u,4)==0x46454154u) publish_clock();
        gba_run_until_ewram_change(&game,2048,offsetof(GameState,render_seq));
        sync_map_music();serve_save_request();audio_pump();
        frames+=(unsigned)screen_game_present(&game);
        loops++;
        if(game.fault && !reported) {
            uart_puts("FAULT code=");uart_num(game.fault);uart_puts(" pc=");uart_hex(game.fault_pc);
            uart_puts(" op=");uart_hex(game.fault_op);uart_puts("\n");reported=1;
            screen_text(205,20,"VM FAULT - SEE SERIAL LOG",0xa32820,1);
        }
        if(diagnostic && (unsigned)(clock_us()-last_hud)>=200000u) {
            last_hud=clock_us();
            hud_counters();
        }
        if((unsigned)(clock_us()-last)>=1000000) {last=clock_us();status();}
    }
}
