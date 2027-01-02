/* T08: test-only ARM kernel fixture. It owns an empty, disposable 128 MiB
   file. No input-device or live CPU replay claim: movement, framing and
   timing are constructed. Requests and rewards use the actual game rules,
   and all cold-boot records use FeatherOS's production slot implementation. */
#include "platform.h"
#include "services.h"
#include "rules.c"
extern Gba game;
static unsigned assertions,failures;
static GameState current;
static const unsigned order[12]={5,0,10,3,7,11,1,8,4,6,9,2};
#define TEST(c) do{assertions++;if(!(c)){if(!failures){uart_puts("REQUEST_FAIL line=");uart_num(__LINE__);uart_puts("\n");}failures++;}}while(0)
static void key(unsigned k) {rules_input(&current,k);}
static void station(unsigned m) {
    map_arrival(&current,m);
    current.phase=OVERWORLD;
}
static void visit(unsigned m){
    GameState *g=&current;
    station(m);key(KEY_A);TEST(g->phase==NPC_DIALOG);
    for(unsigned n=0;n<6;n++)key(KEY_A);
    TEST(g->phase==PLAY && (g->friends[m]&1u));
    station(m);
    g->map_x=hide_tiles[m][2];g->map_y=hide_tiles[m][3];
    unsigned x=hide_tiles[m][0],y=hide_tiles[m][1];
    key(x<g->map_x?KEY_LEFT:x>g->map_x?KEY_RIGHT:y<g->map_y?KEY_UP:KEY_DOWN);
    key(KEY_A);TEST(g->phase==HIDE && g->hide_new && (g->hide_found&(1u<<m)));
    key(KEY_B);
    station(m);
    key(KEY_A);key(KEY_SELECT);key(KEY_A);
    TEST(g->phase==BOND && g->bond_page==1);
    key(KEY_RIGHT);key(KEY_A);
    TEST(g->bond_page==2 && g->bond_choice==1 && !(g->request_ready&(1u<<m)));
    key(KEY_A);
    unsigned slot=bond_target(m,1),id=region_species(m,slot);
    TEST(g->phase==PLAY && g->habitat*3+g->selection==slot);
    for(unsigned t=0;t<birds[id].preferred;t++)key(KEY_B);
    g->flock_ticks=0;key(KEY_A);TEST(g->phase==PAN);
    g->camera_x=g->bird_x;g->camera_y=g->bird_y;key(KEY_A);
    if(g->phase==FRAMING){g->camera_x=g->bird_x;g->camera_y=g->bird_y;key(KEY_A);}
    for(unsigned k=0;k<2 && g->phase==FOCUS;k++){g->focus_pos=rules_gold_start(g);key(KEY_A);}
    TEST(g->phase==HAPPY && (g->request_ready&(1u<<m)));
    for(unsigned k=0;k<HAPPY_TICKS;k++)rules_tick(g,0);
    TEST(g->phase==PLAY);
}
static void masks(unsigned visited,unsigned delivered){
    const GameState *g=&current;
    unsigned all=(1u<<visited)-1,handed=0;
    for(unsigned i=0;i<delivered;i++)handed|=1u<<order[i];
    TEST(g->magic==0x46454154u && !g->assist);
    TEST(g->request_on==(all^handed) && g->request_ready==g->request_on);
    TEST(g->request_alt==all && g->request_done==handed && !(g->request_ready&handed));
    TEST(g->hide_found==all && g->record_count==visited);
    for(unsigned i=0;i<visited;i++){
        TEST(g->friends[i]&1u);
        TEST(g->region_seen[i]&(1u<<bond_target(i,1)));
    }
}
static void give(unsigned n){
    GameState *g=&current;unsigned m=order[n];
    station(m);key(KEY_A);key(KEY_SELECT);key(KEY_A);
    TEST(g->phase==BOND && g->bond_page==3 && g->bond_choice==1);
    key(KEY_A);TEST(g->bond_page==4 && (g->sound_event&255u)==FX_GIFT);
    masks(12,n+1);
    key(KEY_A);TEST(g->phase==NPC_DIALOG && (g->sound_event&255u)!=FX_GIFT);
    key(KEY_SELECT);key(KEY_A);TEST(g->phase==BOND && g->bond_page==4);
    masks(12,n+1);
}
static void reload(unsigned slot){
    TEST(save_slot_valid(slot));
    TEST(save_slot_read(slot,&game));
    current=*(GameState *)game.ewram;
    masks(slot?12:6,slot<2?0:slot==2?6:12);
    uart_puts("REQUEST read slot=");uart_num(slot+1);
    uart_puts(" active=");uart_num(current.request_on);uart_puts(" delivered=");uart_num(current.request_done);
    uart_puts(" hides=");uart_num(current.hide_found);uart_puts(" photos=");uart_num(current.record_count);uart_puts("\n");
}
static void commit(unsigned slot){
    /* No title code runs here. These are diagnostic records, not playable saves. */
    *(GameState *)game.ewram=current;
    TEST(save_slot_write(slot,&game));
    GameState saved=current;current.magic=0;((GameState *)game.ewram)->magic=0;
    reload(slot);
    unsigned changed=0;
    for(unsigned j=0;j<sizeof current;j++)changed|=((unsigned char *)&saved)[j]^((unsigned char *)&current)[j];
    TEST(!changed);
}
void request_probe(void){
    unsigned stage=0;
    while(stage<4 && save_slot_valid(stage))stage++;
    uart_puts("REQUEST FIXTURE stage=");uart_num(stage);uart_puts("\n");
    for(unsigned n=0;n<stage;n++)reload(n);
    if(stage<2){
        if(!stage)rules_init(&current);
        for(unsigned m=stage*6;m<(stage+1)*6;m++){visit(m);masks(m+1,0);}
    }else if(stage<4){
        for(unsigned i=(stage-2)*6;i<(stage-1)*6;i++)give(i);
    }else{
        for(unsigned n=4;n;n--)reload(n-1);
    }
    if(stage<4 && !failures)commit(stage);
    uart_puts("T08 checks=");uart_num(assertions);uart_puts(" errors=");uart_num(failures);uart_puts("\n");
    for(;;){}
}
