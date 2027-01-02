/* Independent of the guide briefing and the one-shot appointment. */
#include "bond_data.h"
unsigned bond_target(unsigned map,unsigned choice) {
    return map<REGION_COUNT && choice<2 ? bond_slots[map][choice] : 9;
}
static void choose_request(volatile GameState *g,unsigned bit) {
    if(g->bond_choice)g->request_alt|=bit;
    else g->request_alt&=~bit;
}
static int bond_input(volatile GameState *g,unsigned keys) {
    unsigned m=g->map_book;
    if(m>=REGION_COUNT)return 0;
    unsigned bit=1u<<m;
    if(keys&KEY_B) {
        g->phase=NPC_DIALOG;
        return 1;
    }
    if(keys&KEY_SELECT) {
        g->bond_page=0;
        return 1;
    }
    if((g->bond_page==1 || g->bond_page==2) &&
       (keys&(KEY_LEFT|KEY_RIGHT|KEY_UP|KEY_DOWN))) {
        g->bond_choice^=1;
        if(g->bond_page==2)choose_request(g,bit);
        return 1;
    }
    if(!(keys&KEY_A))return 0;
    switch(g->bond_page) {
    case 0:
        if(!(g->friends[m]&7u))g->phase=NPC_DIALOG;
        else if(g->request_done&bit)g->bond_page=4;
        else if(g->request_ready&bit)g->bond_page=3;
        else g->bond_page=(g->request_on&bit)?2:1;
        break;
    case 1:
        if(!(g->friends[m]&7u) || (g->request_done&bit))return 0;
        choose_request(g,bit);
        g->request_on|=bit;
        g->bond_page=2;
        sound(g,FX_LOCK);
        break;
    case 2: {
        /* Highlight, never grant a sighting or reset a running survey. */
        unsigned slot=bond_target(m,g->bond_choice);
        if(slot>=9 || !(g->request_on&bit))return 0;
        finish_briefing(g,0);
        g->habitat=slot>=6?2:slot>=3?1:0;g->selection=slot-3*g->habitat;
        g->message=MSG_READY;
        break;
    }
    case 3:
        if(!(g->request_ready&g->request_on&bit) || (g->request_done&bit))return 0;
        g->request_done|=bit;
        g->request_on&=~bit;g->request_ready&=~bit;
        g->bond_page=4;
        sound(g,FX_GIFT);
        break;
    default:g->phase=NPC_DIALOG;break;
    }
    return 1;
}
static void discover_hide(volatile GameState *g,unsigned m) {
    unsigned bit=1u<<m;
    g->hide_new=!(g->hide_found&bit);
    if(g->hide_new) {
        g->hide_found|=bit;
        if(g->trip_region==m)g->hide_pass=1;
        sound(g,FX_BADGE);
    }
    g->phase=HIDE;
}
