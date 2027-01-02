/* Appended to a private instrumented native renderer, no writes to the ROM. */
#define VERIFY(c) do {if(!(c)){fprintf(stderr,"FAIL %s line %d: %s\n",label,__LINE__,#c);bad++;}}while(0)
static int drew(const char *s){
    for(int i=0;i<found_n;i++)if(!strcmp(found[i],s))return 1;
    return 0;
}
static void check_page(const char *title,int n){page(title,n);found_n=0;}
int main(void){
    volatile GameState *g=&game_state;
    for(unsigned m=0;m<12;m++){
        unsigned bit=1u<<m;
        rules_init(g);g->region=g->map_book=g->trip_region=g->book_region=m;
        g->phase=BOND;g->bond_page=0;g->cleared_mask=bit;
        check_page("gift due",m);bond_screen();
        VERIFY(drew("A GIFT IS WAITING. FINISH OUR"));
        g->friends[m]=7;
        for(unsigned i=0;i<2;i++){
            g->bond_choice=i;g->request_alt=i?bit:0;
            g->phase=BOND;g->bond_page=2;g->energy=0;g->time=2;g->day=3;
            check_page("too tired",m*2+i);bond_screen();
            VERIFY(drew("NEXT TRIP") && !drew("THIS STOP"));
            g->assist=1;check_page("assisted",m*2+i);bond_screen();
            unsigned id=region_species(m,bond_target(m,i));
            if(birds[id].cost<3 || birds[id].preferred==2)VERIFY(drew("THIS STOP"));
            g->assist=0;
            g->phase=BOND_FILE;g->bond_page=3;g->request_done=bit;
            check_page("archive",m*2+i);bond_screen();
            VERIFY(drew("RETURN") && !drew("CLAIM"));
            g->request_done=0;
        }
        g->phase=PLAY;g->request_ready=g->request_on=bit;g->message=MSG_READY;
        g->reminder_map=m;g->energy=9;g->hide_pass=1;
        for(unsigned slot=0;slot<9;slot++){
            unsigned id=region_species(m,slot);
            g->habitat=slot/3;g->selection=slot%3;g->reminder=slot+1;
            g->time=birds[id].preferred;g->day=g->time+1;
            check_page("appointment",9*m+slot);field_caption();
            VERIFY(drew("DELIVER") && drew(birds[id].cost==3?"ONLY":"BEST"));
            if(!campaign_boss_target(g))VERIFY(drew("GUIDE HERE - YOUR BOOKED BIRD"));
            else if(m==11)VERIFY(drew("BOOKED / BOSS NEEDS CLEAN FLYING GOLD"));
            g->message=MSG_TIRED;
            check_page("low energy",9*m+slot);field_caption();
            VERIFY(drew("LOW ENERGY - B TO REST"));
            g->message=MSG_READY;
        }
        g->phase=FIELD_BOOK;g->book_page=3;g->challenge_slot=4;
        g->region=(m+1)%12;check_page("plan-away",m);book_screen();
        VERIFY(drew("RETURN TO THIS STOP TO CANCEL") && drew(trail_guides[m].province));
        g->region=m;check_page("plan-home",m);book_screen();VERIFY(drew("A CANCEL   NO PENALTY"));
    }
    rules_init(g);g->region=g->map_book=11;g->habitat=1;g->selection=2;g->time=2;g->day=3;
    g->phase=PAN;check_page("pan",0);pan_caption();
    VERIFY(drew("FIND THE BIRD") && preview_pixels[100*240+4]==INK);
    VERIFY(drew("BOSS NEEDS FLIGHT / B BACK"));
    g->phase=FOCUS;g->focus_stage=1;
    check_page("perched",0);focus_panel();
    VERIFY(drew("BOSS REQUIRES FLIGHT") && !drew("GOLD FOR BOSS"));
    g->airborne=1;check_page("flying",0);focus_panel();VERIFY(drew("FLYING GOLD FOR BOSS"));
    g->focus_misses=1;check_page("miss",0);focus_panel();VERIFY(drew("BOSS NEEDS NO MISSES"));
    rules_init(g);g->phase=PAUSE;g->menu_screen=MENU_REPLACE;
    g->save_slots[0]=0x80000100u;
    check_page("map-slot",0);pause_screen();
    VERIFY(drew("MAP") && drew("NO ACTIVE SURVEY AT THIS STOP") && !drew("TRIP SPECIES"));
    g->save_slots[0]|=1u<<16;
    check_page("day-slot",0);pause_screen();VERIFY(drew("TRIP SPECIES") && !drew("MAP"));
    rules_init(g);g->phase=HAPPY;g->habitat=1;g->selection=1;g->request_ready=1;
    g->improved=8;g->photo_flags=7;g->message=MSG_STAMP;
    check_page("simultaneous",0);happy();
    VERIFY(drew("NEW POSE / DELIVER") && drew("OFF TIME /") && drew("SCENE +5  PLAN +4"));
    printf("LAND-UI pages=%d failures=%d\n",pages,bad);
    return bad!=0;
}
