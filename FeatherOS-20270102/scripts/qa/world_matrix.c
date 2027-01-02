/* Supplemental C cases. These fixtures use the unmodified cartridge rules.
   Only WORLD_ARM is linked to the separate test kernel, for T67. */
#if defined(WORLD_VIEW)
#define GAME_PREVIEW
#include "game.c"
#include <string.h>
int exhibition_caption(const GameState *src,const char *want) {
    game_state=*src;game_state.book_page=4;game_state.book_region=src->region;
    book_screen();
    Color row[7*240];
    memcpy(row,preview_pixels+119*240,sizeof row);
    /* On cream, the measured high-contrast caption uses pine (3,13,10).
       Check the actual colour and all 1680 pixels, including the margins. */
    if(PINE!=RGB(3,13,10))return 0;
    rect(0,119,240,7,PAPER);text_center(119,want,PINE,1);
    return !memcmp(row,preview_pixels+119*240,sizeof row);
}
#else
#include "rules.c"
#ifdef WORLD_ARM
#include "platform.h"
/* Independent oracle expressed as encounter ranges, not the game tables. */
static unsigned expected_seabird(unsigned byte,unsigned leg,unsigned outer) {
    unsigned n=byte&15u;
    if(leg==3)return n>=14?37:n%2?38:36;
    if(!outer)return n<10?37:n<13?33:n<15?38:31;
    if(byte%64==63)return 35;
    if(n<4)return 37;
    if(n<7)return 36;
    if(n<10)return 38;
    if(n<12)return 33;
    return n==12?30:n==13?31:n==14?32:34;
}
void world_probe(void) {
    unsigned checked=0,errors=0;
    for(unsigned route=0;route<=1;route++)for(unsigned leg=1;leg<=3;leg++){
        unsigned mask=0,rare=0;
        for(unsigned i=0;i<256;i++){
            volatile unsigned byte=i;
            unsigned id=sea_pick(byte,leg,route);
            checked++;
            if(id!=expected_seabird(i,leg,route))errors++;
            if(id>=30 && id<=38)mask|=1u<<(id-30);
            if(id==35){
                rare++;
                if(!(route && leg!=3 && (i==63 || i==127 || i==191 || i==255)))errors++;
            }
        }
        if(rare!=(route && leg!=3?4u:0u))errors++;
        uart_puts("WATER route=");uart_num(route);uart_puts(" leg=");uart_num(leg);
        uart_puts(" id30mask=");uart_num(mask);uart_puts(" rare=");uart_num(rare);uart_puts("\n");
    }
    uart_puts("T67 ARM cases=");uart_num(checked);uart_puts(" errors=");uart_num(errors);uart_puts("\n");
}
#else
#include <stdio.h>
#include <string.h>
#include <math.h>
int exhibition_caption(const GameState *,const char *);
static unsigned checks,failures,cases,m,v;
#define CHECK(cond) do { ++checks; if(!(cond) && ++failures<12)fprintf(stderr,"%s:%d m=%u variant=%u %s\n",__func__,__LINE__,m,v,#cond); } while(0)
static void key(GameState *g,unsigned k){rules_input(g,k);}
static void init(GameState *g,unsigned station,unsigned t){
    rules_init(g);map_arrival(g,station);start_trip(g);
    g->time=t;g->day=t+1;g->flock_ticks=0;
}
static void pick(GameState *g,unsigned s){g->habitat=s/3;g->selection=s%3;}
/* Place the lens and meter at their known centres. No claim about reaction time. */
static int click(GameState *g,unsigned s,int fly,int center) {
    pick(g,s);g->flock_ticks=0;key(g,KEY_A);
    if(g->phase!=PAN)return 0;
    g->camera_x=g->bird_x;g->camera_y=g->bird_y;g->random_state=fly?0x80000000u:0;
    key(g,KEY_A);
    if(g->phase==FRAMING){g->camera_x=g->bird_x;g->camera_y=g->bird_y;key(g,KEY_A);}
    for(unsigned n=0;n<2 && g->phase==FOCUS;n++){
        g->focus_pos=center?rules_gold_start(g):rules_focus_start(g)+rules_focus_width(g)-1;
        key(g,KEY_A);
    }
    if(g->phase!=HAPPY)return 0;
    for(unsigned i=0;i<HAPPY_TICKS;i++)rules_tick(g,0);
    return 1;
}
static void ocean(GameState *g,unsigned outer) {
    rules_init(g);map_arrival(g,SEA_MAP);g->sea_route=outer;start_trip(g);
    g->sea_spawn=900;
}
static void place(GameState *g,unsigned i,unsigned id,int x,int y,unsigned size){
    g->flock[i].x=x*16;g->flock[i].y=y;g->flock[i].species=id;
    g->flock[i].state=SEA_MARK;g->flock[i].size=size;g->flock[i].speed=0;
}
static void t61(void){
    /* These stations have no new species by route order. Require the
       actual local condition, not just a previously discovered hide. */
    const unsigned stations[]={7,8,10},slots[]={4,0,3};
    for(unsigned i=0;i<3;i++)for(v=0;v<2;v++){
        m=stations[i];
        GameState g;init(&g,m,0);g.hide_found=LAND_MASK;g.trail_mode=1;
        unsigned s=slots[i];
        if(m==7 && !v)g.location=s/3;
        CHECK(click(&g,s,m==7,m==7 || v));
        CHECK(g.trail_marks==(v<<m) && g.trip_marks==(v<<m) && (g.photo_flags&1)==v);
        CHECK(g.hide_found==LAND_MASK);
        cases++;
    }
}
/* Independent ledger of the two one-use discounts, a same-place alert,
   the first-shot gold rebate and the alternate mountain time-chain rebate. */
typedef struct {unsigned energy,at,alert,hide,tide,chain;} Wallet;
static int debit(Wallet *w,unsigned map,unsigned slot,unsigned t,unsigned assist,unsigned center) {
    unsigned d=map/3,h=slot/3,id=region_species(map,slot);
    if(birds[id].cost==3 && birds[id].preferred!=t)return 0;
    unsigned move=h!=w->at,fee=birds[id].cost,use_hide=0,use_tide=0;
    if(assist)fee=0;
    else if(move && d!=1){
        if(d==0 && w->tide)use_tide=1;
        else if(w->hide)use_hide=1;
        else fee++;
    }else if(!move){
        if(d==1 && w->alert && w->hide)use_hide=1;
        else fee+=w->alert-(d==2 && w->alert);
    }
    if(fee>w->energy)return 0;
    w->energy-=fee;w->hide-=use_hide;w->tide-=use_tide;
    w->alert=move?1:w->alert<2?w->alert+1:2;w->at=h;
    if(d==1 && center)w->energy++;
    if(d==2){
        w->chain=birds[id].preferred==t?w->chain+1:0;
        if(w->chain==2){w->energy+=2;w->chain=0;}
    }
    if(w->energy>DAY_ENERGY)w->energy=DAY_ENERGY;
    return 1;
}
static void t65(void) {
    unsigned below=0,exact=0,above=0,free_orders=0;
    for(m=0;m<12;m++)for(unsigned t=0;t<3;t++)
    for(unsigned a=0;a<9;a++)for(unsigned b=a+1;b<9;b++)for(v=0;v<8;v++){
        GameState base;init(&base,m,t);
        base.journal_return=PLAY;base.seen=511u^(1u<<a)^(1u<<b);
        base.location=(a+b+t)%3;base.alert=(a+b)%3;
        base.assist=(v>>2)&1;base.hide_pass=v&1;base.tide_pass=(v>>1)&1;
        base.hide_found=base.hide_pass<<m;base.time_chain=m/3==2 && (a&1);
        /* Test both orders at each order's own minimum budget +/- one. */
        unsigned possible[2]={0,0},threshold[2][2];
        for(unsigned rev=0;rev<2;rev++)for(unsigned center=0;center<2;center++){
            unsigned first=rev?b:a,last=rev?a:b;
            unsigned limit=DAY_ENERGY+1;
            for(unsigned e=0;e<=DAY_ENERGY;e++){
                Wallet w={e,base.location,base.alert,base.hide_pass,base.tide_pass,base.time_chain};
                if(debit(&w,m,first,t,base.assist,center) && debit(&w,m,last,t,base.assist,1)){
                    limit=e;break;
                }
            }
            threshold[rev][center]=limit;
            if(limit<=DAY_ENERGY)possible[center]|=1u<<rev;
        }
        if(!possible[1])continue;
        for(unsigned rev=0;rev<2;rev++)for(unsigned center=0;center<2;center++){
            unsigned limit=threshold[rev][center];
            if(limit>DAY_ENERGY)continue;
            for(int delta=-1;delta<=1;delta++){
                int e=(int)limit+delta;if(e<0 || e>DAY_ENERGY)continue;
                below+=delta<0;above+=delta>0;exact+=delta==0;free_orders+=base.assist;
                GameState g=base;g.energy=(unsigned)e;
                unsigned plan=1u<<(a/3==b/3?a/3:3);
                int paid=(int)threshold[0][1]<=e || (int)threshold[1][1]<=e;
                int plain=(int)threshold[0][0]<=e || (int)threshold[1][0]<=e;
                CHECK(plan_options(&g)==(paid?plan:0));
                CHECK(plan_gold_only(&g)==(paid && !plain?plan:0));
                Wallet w={g.energy,g.location,g.alert,g.hide_pass,g.tide_pass,g.time_chain};
                for(unsigned n=0;n<2;n++){
                    unsigned s=(rev^n)?b:a,c=n?1:center;
                    int ok=debit(&w,m,s,t,g.assist,c);
                    CHECK(click(&g,s,0,c)==ok);
                    CHECK(g.energy==w.energy && g.tide_pass==w.tide && g.hide_pass==w.hide);
                    CHECK(g.alert==w.alert && g.location==w.at && g.time_chain==w.chain);
                    if(!ok)break;
                }
                CHECK((g.seen==511)==(delta>=0));
                cases++;
            }
        }
    }
    printf("budget below=%u exact=%u above=%u assisted=%u\n",below,exact,above,free_orders);
    CHECK(below && exact && above && free_orders);
}
static void t68(void){
    for(v=0;v<2;v++)for(unsigned size=0;size<3;size++){
        unsigned visible=0,shots=0,center=0,tracked=0;
        for(int y=44;y<=95;y++){
            GameState g;ocean(&g,v);place(&g,0,37,120,y,size);
            CHECK(g.scope==0 && sea_bird_visible(&g,0));visible++;
            unsigned eligible=y>=54 && y<=106;
            CHECK(sea_target(&g,0,0)==1 && sea_target(&g,1,0)==eligible);
            center+=eligible;
            for(unsigned step=0;step<24;step++){
                if(step==1){g.sea_pan=6;g.flock[0].x=126*16;}
                deck_track(&g);
            }
            unsigned bonus=(v && eligible)?6:0;
            CHECK(!!deck_ready(&g)==!!bonus && g.track_ticks==(eligible?23u:0u));
            key(&g,KEY_A);
            CHECK(g.last_id==38 && g.sea_mark_id==37 && g.sea_count==1 && g.flock[0].state==SEA_TALLIED);
            CHECK(g.deck_stamps==!!bonus && g.deck_bonus==bonus && g.score==8+!v+bonus);
            tracked+=g.deck_stamps;shots+=g.sea_count;cases++;
        }
        printf("height route=%u size=%u visible=%u captures=%u center=%u tracked=%u\n",v,size,visible,shots,center,tracked);
        CHECK(shots==52 && center==42 && tracked==42*v);
    }
}
static void t71(void){
    for(unsigned j=0;j<5;j++)for(v=0;v<=20;v+=20){
        unsigned values[5]={9,9,9,9,9};values[j]=v;
        unsigned p=five_scores(values[0],values[1],values[2],values[3],values[4]);
        CHECK(print_total(p)==36+v && print_stars(p)==(v?2u:1u));
        for(unsigned k=0;k<5;k++)CHECK(((p>>(k*5))&31)==values[k]);
        cases++;
    }
    for(m=0;m<12;m++)for(unsigned slot=0;slot<9;slot++){
        GameState a;init(&a,m,birds[region_species(m,slot)].preferred);pick(&a,slot);
        a.phase=FOCUS;a.focus_stage=birds[region_species(m,slot)].cost>1;
        a.follow_left=24;a.focus_pos=rules_gold_start(&a);a.active_pan=1;
        GameState b=a;b.bird_x=21;b.bird_y=10;b.active_pan=0;
        key(&a,KEY_A);key(&b,KEY_A);
        CHECK(a.phase==HAPPY && b.phase==HAPPY);
        CHECK(print_total(a.last_print.points)>print_total(b.last_print.points));
        CHECK(a.score==b.score && a.energy==b.energy && a.stamps==b.stamps);
        CHECK(a.boss_mask==b.boss_mask && a.cleared_mask==b.cleared_mask && a.badges==b.badges);
        cases++;
    }
}
static void earn_last(GameState *g,unsigned k){
    if(k<12){
        map_arrival(g,k);g->phase=NPC_DIALOG;g->guide_step=0;
        for(unsigned n=0;n<8;n++)key(g,KEY_A);
        CHECK(g->phase==REWARD_ANIM && (g->friends[k]&2));
        key(g,KEY_A);CHECK(!reward_due(g));
        reward_grant(g);CHECK(!reward_due(g));
    }else if(k==12){
        g->phase=TITLE;g->menu_row=2;key(g,KEY_A);
        CHECK(g->about_gift && g->phase==REWARD_ANIM);key(g,KEY_A);
        CHECK(g->phase==ABOUT);key(g,KEY_B);g->menu_row=2;key(g,KEY_A);
        CHECK(g->phase==ABOUT);
    }else{
        map_arrival(g,SEA_MAP);start_trip(g);
        for(unsigned n=0;n<2;n++){
            place(g,n,37,120,80,1);key(g,KEY_A);
        }
        key(g,KEY_B);
        CHECK(g->productive_legs==1 && !g->sea_gift && g->sea_day==2);
        place(g,0,37,120,80,1);key(g,KEY_A);key(g,KEY_B);
        CHECK(g->productive_legs==2 && g->sea_gift && g->gift_ping==1);
        place(g,0,37,120,80,1);key(g,KEY_A);key(g,KEY_B);
        CHECK(g->productive_legs==3 && g->gift_ping==1);
    }
}
static void t78(void){
    for(v=0;v<14;v++){
        GameState g;rules_init(&g);g.cleared_mask=LAND_MASK;g.reward_flags=LAND_MASK&~(1u<<v);
        g.about_gift=v!=12;g.sea_gift=v!=13;
        CHECK(!gift_owned(&g,v) && gift_slot_count(&g)==13);
        earn_last(&g,v);
        CHECK(gift_slot_count(&g)==14);
        for(unsigned k=0;k<14;k++)CHECK(gift_owned(&g,k));
        cases++;
    }
    for(unsigned id=0;id<18;id++)for(v=0;v<2;v++){
        GameState g;init(&g,0,0);m=id;
        CHECK(!!campaign_badge_hidden(&g,id)==(id>=13 && id<=15));
        if(id<4){
            unsigned count=(unsigned[]){1,10,20,39}[id]+v-1;
            for(unsigned n=0;n<count;n++){
                if(n<32)g.atlas_seen|=1u<<n;else g.atlas_high|=1u<<(n-32);
            }
            atlas_badges(&g);
        }else if(id==16){
            ocean(&g,1);
            for(unsigned leg=0;leg<3;leg++){
                if(leg<2 || v){place(&g,0,37,120,80,1);key(&g,KEY_A);}
                key(&g,KEY_B);
            }
            CHECK(g.productive_legs==2+v);
        }else if(id==17){
            ocean(&g,1);
            for(unsigned n=30;n<38+v;n++)sea_record(&g,n);
        }else{
            unsigned station=0,s=0;
            if(id==4){station=3;s=2;}
            if(id>=8 && id<=11){station=3*(id-8)+2;s=campaign_boss_slot(station);}
            init(&g,station,birds[region_species(station,s)].preferred);
            if(id==4)g.atlas_seen=(1u<<24)|(1u<<26)|(v<<28);
            if(id==5)g.clean_count=8+v;
            if(id==6){g.flight_count=3+v;g.airborne=1;}
            if(id==7)g.region_seen[0]=508u|(v<<1);
            if(id>=8 && id<=11){g.airborne=1;g.focus_misses=!v;}
            if(id==12){g.cleared_mask=LAND_MASK^1u;g.region_seen[0]=2u|(v<<2);}
            if(id==13){g.time=2;g.day=3;s=rules_subject(&g);g.stamps=1u|(v<<1);}
            if(id==14)g.airborne=v;
            if(id==15){g.tide_pass=1;g.location=v;}
            pick(&g,s);g.focus_pos=rules_gold_start(&g);campaign_record(&g,s);
        }
        CHECK(((g.badges>>id)&1u)==v);
        CHECK(!!campaign_badge_hidden(&g,id)==(!v && id>=13 && id<=15));
        cases++;
    }
}
static void t79(void){
    for(v=0;v<2;v++){
        GameState g;init(&g,0,1);g.season=3;
        g.hide_found=LAND_MASK;g.trail_marks=LAND_MASK^1u;
        for(unsigned i=0;i<3;i++)g.seasonal[i]=2;
        CHECK(exhibition_caption(&g,"NEW SURVEY / NEXT SEASON"));
        for(unsigned step=0;step<2;step++){
            int stamp=step==v;
            g.trail_mode=stamp;
            CHECK(click(&g,stamp?3:0,!stamp,1));
            if(!step){
                CHECK(exhibition_caption(&g,stamp?"ALL LOCAL STAMPS":"FOUR SEASONS COMPLETE"));
                CHECK(!!(g.trail_marks&1u)==stamp && !!(g.seasonal[3]&1u)==!stamp);
            }else CHECK(exhibition_caption(&g,"EXHIBITION COMPLETE"));
        }
        CHECK(g.trail_marks==LAND_MASK && g.seasonal[3]==1);
        CHECK(exhibition_caption(&g,"EXHIBITION COMPLETE"));
        cases++;
    }
    for(m=0;m<12;m++)for(v=0;v<2;v++){
        GameState g;init(&g,m,0);
        for(unsigned year=0;year<9;year++){
            unsigned season=year%4;
            CHECK(g.visits[m]==year+1 && g.season==season);
            key(&g,KEY_B);key(&g,KEY_B);
            CHECK(g.day==3 && g.season==season && g.visits[m]==year+1);
            if(v){
                key(&g,KEY_START);key(&g,KEY_A);
            }else{
                key(&g,KEY_B);key(&g,KEY_B);
                map_arrival(&g,(m+1)%12);start_trip(&g);
                CHECK(g.visits[m]==year+1 && g.season==year%4);
                map_arrival(&g,m);start_trip(&g);
            }
            CHECK(g.day==1 && g.season==(year+1)%4);
            cases++;
        }
    }
}
/* Bijective unsigned operations give disjoint 32-bit starting states.
   Replaying each state is a determinism check, not an extra sample. */
static unsigned distinct_seed(unsigned x){
    x^=x>>16;x*=0x7feb352du;x^=x>>15;x*=0x846ca68bu;return x^(x>>16);
}
static void t81(void){
    static const struct {unsigned map,slot,trail,wait; const char *label;} groups[]={
        {0,0,0,0,"ordinary"},{3,1,1,48,"trail"},{2,5,0,0,"boss"},
        {11,5,0,48,"liaoning-normal"},{11,5,1,47,"liaoning-47"},
        {11,5,1,48,"liaoning-48"},{11,0,1,48,"liaoning-nonboss-48"}};
    for(v=0;v<sizeof groups/sizeof groups[0];v++){
        m=groups[v].map;
        GameState base;init(&base,m,birds[region_species(m,groups[v].slot)].preferred);
        pick(&base,groups[v].slot);base.trail_mode=groups[v].trail;
        base.encounter_ticks=groups[v].wait;
        unsigned total=0,force=m==11 && base.trail_mode && base.encounter_ticks>=48;
        printf("flight %s batches=",groups[v].label);
        for(unsigned batch=0;batch<8;batch++){
            unsigned airborne=0;
            for(unsigned j=0;j<1024;j++){
                GameState a=base;
                a.random_state=distinct_seed((v*8+batch)*1024+j+1);
                GameState b=a;unsigned next=a.random_state*1664525u+1013904223u;
                rules_watch_attempt(&a);rules_watch_attempt(&b);
                CHECK(!memcmp(&a,&b,sizeof a) && a.random_state==next);
                CHECK(a.airborne==(force || (next>>31)) && a.phase==(a.airborne?FRAMING:FOCUS));
                airborne+=a.airborne;cases++;
            }
            total+=airborne;printf("%s%u",batch?",":"",airborne);
        }
        /* Wilson 95% reference intervals describe these seeded draws only. */
        double n=8192.0,p=total/n,z=1.96,d=1+z*z/n;
        double mid=(p+z*z/(2*n))/d,span=z*sqrt((p*(1-p)+z*z/(4*n))/n)/d;
        printf(" airborne=%u/8192 rate=%.5f Wilson95=[%.5f,%.5f]\n",total,p,mid-span,mid+span);
    }
}

static void t82(void){
    const unsigned keys[]={KEY_LEFT,KEY_RIGHT,KEY_UP,KEY_DOWN};
    const unsigned opposite[]={KEY_RIGHT,KEY_LEFT,KEY_DOWN,KEY_UP};
    unsigned wake=0,turn=0,hides=0,dock=0,talk=0;
    for(m=0;m<12;m++)for(unsigned y=1;y<=5;y++)for(unsigned x=1;x<=13;x++){
        if(!world_walkable(m,x,y))continue;
        GameState at;init(&at,m,0);at.phase=OVERWORLD;at.map_x=x;at.map_y=y;
        approach_perch(&at);
        GameState route=at;
        for(unsigned pass=0;pass<4;pass++){
            key(&route,KEY_B);CHECK(route.phase==ROUTES && route.route_cursor==m);
            key(&route,KEY_B);CHECK(route.phase==OVERWORLD && route.map_x==x && route.map_y==y);
            CHECK(route.encounter==at.encounter && route.flush_ticks==at.flush_ticks);
        }
        if(at.flush_ticks){
            GameState timeout=at;
            for(unsigned j=0;j<1799;j++)world_tick(&timeout);
            CHECK(timeout.flush_ticks==1);CHECK(world_tick(&timeout) && !timeout.flush_ticks);
            wake++;
        }
        for(v=0;v<4;v++){
            GameState a=at,b=at,c=at;key(&a,KEY_A);key(&b,KEY_A|keys[v]);
            CHECK(a.phase==b.phase && a.map_x==b.map_x && a.map_y==b.map_y);
            CHECK(a.tide_pass==b.tide_pass && a.start_habitat==b.start_habitat && a.selection==b.selection);
            CHECK(a.hide_found==b.hide_found && a.guide_step==b.guide_step);
            if(a.phase==HIDE)hides++;
            if(a.phase==SEA_PORT)dock++;
            if(a.phase==NPC_DIALOG)talk++;
            key(&c,keys[v]);
            if(c.phase==OVERWORLD && c.map_book==m){
                GameState edge=c;
                key(&c,KEY_A);
                if(beside(&edge,world_guide_x(m),world_guide_y(m)))CHECK(c.phase==NPC_DIALOG);
                else if(hide_here(m,edge.map_x,edge.map_y))CHECK(c.phase==HIDE);
                else if(world_observe_here(&edge)>0)CHECK(c.phase==PLAY);
                else if(!m && beside(&edge,world_dock_x(m),world_dock_y(m)))CHECK(c.phase==SEA_PORT);
                if((x!=edge.map_x || y!=edge.map_y) && at.encounter && !edge.encounter){
                    key(&edge,opposite[v]);
                    CHECK(edge.map_x==x && edge.map_y==y);
                    if(edge.encounter){
                        CHECK(edge.encounter==at.encounter && edge.wild_slot==at.wild_slot);
                        CHECK(edge.flush_ticks==1800);turn++;
                    }
                }
            }
            cases++;
        }
    }
    printf("map wake=%u turns=%u combined_hide=%u combined_dock=%u combined_guide=%u\n",wake,turn,hides,dock,talk);
    CHECK(wake && turn && hides==48 && dock && talk);
}
static void t83(void) {
    unsigned pairs=0,switches=0;
    /* All rosters have four members. Crew 8 adds a separate point on a
       tracked shot, so compare both with and without that extra ability. */
    for(unsigned lan=0;lan<=1;lan++)for(unsigned crew8=0;crew8<=1;crew8++)
    for(unsigned event=0;event<=1;event++)for(unsigned hold=17;hold<=24;hold++){
        if(hold!=17 && hold!=18 && hold!=23 && hold!=24)continue;
        unsigned points[2]={0,0};v=hold;m=lan;
        for(unsigned follow=5;follow<=6;follow++){
            GameState g;ocean(&g,1);
            g.crew=g.squad=1u|4u|(lan?8u:32u)|(crew8?256u:64u);
            CHECK(rules_count(g.squad)==4);
            if(event){g.sea_clock=SEA_EVENT_AT-1;rules_tick(&g,0);CHECK(g.sea_event==4 && g.event_points==3);}
            place(&g,1,37,120,80,1);
            for(unsigned step=0;step<hold;step++){
                if(step==hold-follow){g.sea_pan=6;g.flock[1].x=126*16;}
                deck_track(&g);
            }
            int ready=hold>=(lan?18u:24u) && follow==6;
            CHECK(g.deck_target==2 && g.deck_hold==hold && g.deck_follow==follow);
            CHECK(deck_ready(&g)==ready);
            GameState cross=g;place(&cross,3,38,126,80,1);
            /* A second individual crosses the same centre. A stale ready
               target must not score on the newcomer, even before the tick. */
            CHECK(!deck_ready(&cross));deck_track(&cross);
            CHECK(cross.deck_target==4 && cross.deck_hold==1 && !cross.deck_follow);
            key(&cross,KEY_A);
            CHECK(!cross.deck_stamps && cross.sea_mark_id==38 && cross.last_id==39);
            CHECK(cross.flock[1].state==SEA_MARK && cross.flock[3].state==SEA_TALLIED);
            switches++;
            key(&g,KEY_A);
            CHECK(g.sea_mark_id==37 && g.last_id==38 && ((g.last_print.scene>>10)&7u)==1);
            CHECK(g.deck_stamps==(unsigned)ready && g.deck_bonus==1+(unsigned)ready*(6+crew8));
            CHECK(g.score==g.deck_bonus+8+3*event && g.flock[1].state==SEA_TALLIED);
            points[follow-5]=g.score;cases++;
        }
        CHECK(points[1]-points[0]==(hold>=(lan?18u:24u)?6+crew8:0));
        pairs++;
    }
    printf("tracking pairs=%u retargets=%u\n",pairs,switches);
}
int main(int argc,char **argv){
    static const struct {const char *id; void (*fn)(void);} suite[]={
        {"T61",t61},{"T65",t65},{"T68",t68},{"T71",t71},{"T78",t78},{"T79",t79},
        {"T81",t81},{"T82",t82},{"T83",t83}};
    if(argc!=2)return 2;
    for(unsigned i=0;i<sizeof suite/sizeof suite[0];i++)if(!strcmp(argv[1],suite[i].id)){
        suite[i].fn();
        CHECK(cases>0);
        printf("%s %s cases=%u assertions=%u errors=%u\n",argv[1],failures?"FAIL":"PASS",cases,checks,failures);
        return failures!=0;
    }
    return 2;
}
#endif
#endif
