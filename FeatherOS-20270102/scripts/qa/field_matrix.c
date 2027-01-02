/* Host-side rules / renderer matrix. No simulated disk, snapshots or kernel.
   Test setup injects time, coordinates, unlocks, focus position and RNG seed.
   Only the real rules_input/tick routines perform the tested transitions. */
#include <stdio.h>
#include <string.h>
#include <stdlib.h>
#ifdef MATRIX_VIEW
#define GAME_PREVIEW
#include "game.c"
/* Independently count the rendered meter cells away from the cursor. */
int meter_matches(const GameState *g) {
    game_state=*g;game_state.focus_pos=0;
    focus_panel();
    unsigned begin=rules_focus_start(g),end=begin+rules_focus_width(g),gold=rules_gold_start(g);
    for(unsigned i=1;i<=FOCUS_MAX;i++){
        Color c=preview_pixels[131*240+30+i*3];
        Color want=i>=gold && i<gold+2?GOLD:i>=begin && i<end?GREEN:INK;
        if(c!=want)return 0;
    }
    return 1;
}
#else
#include "rules.c"
int meter_matches(const GameState *);
static unsigned checks,failures,scenarios;
static unsigned m,variant;
#define TEST(cond) do {checks++;if(!(cond)){if(++failures<12)fprintf(stderr,"%s:%d station=%u variant=%u %s\n",__func__,__LINE__,m,variant,#cond);}}while(0)
static void key(GameState *g,unsigned k){rules_input(g,k);}
static void wait_for(GameState *g,unsigned n){while(n--)rules_tick(g,0);}
static void init(GameState *g,unsigned place,unsigned t) {
    rules_init(g);map_arrival(g,place);start_trip(g);
    g->time=t;g->day=t+1;g->flock_ticks=0;g->unlocked=11;
}
static unsigned preferred(unsigned place,unsigned slot){return birds[region_species(place,slot)].preferred;}
static void select_slot(GameState *g,unsigned slot){g->habitat=slot/3;g->selection=slot%3;}
static int aim(GameState *g,unsigned slot,int burst,int air){
    if(g->phase!=PLAY)return 0;
    select_slot(g,slot);g->flock_ticks=0;key(g,KEY_A);
    if(g->phase!=PAN)return 0;
    g->camera_x=g->bird_x;g->camera_y=g->bird_y;
    g->random_state=air?0x80000000u:0;
    key(g,burst?KEY_START:KEY_A);
    if(g->phase==FRAMING){g->camera_x=g->bird_x;g->camera_y=g->bird_y;key(g,KEY_A);}
    return g->phase==FOCUS && g->airborne==(unsigned)air;
}
static int shoot(GameState *g,unsigned slot,int gold){
    if(!aim(g,slot,0,0))return 0;
    for(unsigned k=0;k<2 && g->phase==FOCUS;k++){
        g->focus_pos=gold?rules_gold_start(g):rules_focus_start(g)+rules_focus_width(g)-1;
        key(g,KEY_A);
    }
    if(g->phase!=HAPPY)return 0;
    wait_for(g,HAPPY_TICKS);
    return 1;
}
static void arrive(GameState *g,unsigned place){
    map_arrival(g,place);g->phase=OVERWORLD;
}
static void story(GameState *g){
    key(g,KEY_A);TEST(g->phase==NPC_DIALOG);
    key(g,KEY_SELECT);TEST(g->phase==BOND && !g->bond_page);
    key(g,KEY_A);
}
static void accept(GameState *g,unsigned place,unsigned choice){
    arrive(g,place);g->friends[place]|=1;
    story(g);TEST(g->bond_page==1);
    if(choice!=g->bond_choice)key(g,KEY_RIGHT);
    key(g,KEY_A);TEST(g->phase==BOND && g->bond_page==2);
    TEST(g->request_on&(1u<<place));
}
static void target(GameState *g,unsigned place,unsigned choice){
    unsigned s=bond_target(place,choice);
    key(g,KEY_A);
    TEST(g->phase==PLAY && g->region==place && g->habitat*3+g->selection==s);
    TEST(!(g->request_ready&(1u<<place)));
    for(unsigned i=0;i<preferred(place,s);i++)key(g,KEY_B);
    TEST(shoot(g,s,1));
    TEST(g->request_ready&(1u<<place));
}
static void deliver(GameState *g,unsigned place,unsigned choice){
    unsigned bit=1u<<place;
    arrive(g,place);story(g);
    TEST(g->bond_page==3 && g->bond_choice==choice);
    key(g,KEY_A);
    TEST(g->bond_page==4 && (g->sound_event&255u)==FX_GIFT);
    TEST((g->request_done&bit) && !(g->request_on&bit) && !(g->request_ready&bit));
}
static void t08(void){
    GameState g;rules_init(&g);g.hide_found=LAND_MASK;
    for(m=0;m<12;m++){
        accept(&g,m,1);target(&g,m,1);
        TEST(g.request_on==(2u<<m)-1 && g.request_ready==g.request_on);
        TEST(!g.request_done && g.request_alt==g.request_on && g.hide_found==LAND_MASK);
        scenarios++;
    }
    for(unsigned k=0;k<12;k++){
        m=11-k;deliver(&g,m,1);
        TEST(g.request_on==(1u<<m)-1 && g.request_ready==g.request_on);
        TEST(g.request_done==(LAND_MASK^g.request_on) && g.request_alt==LAND_MASK);
        TEST(g.hide_found==LAND_MASK && g.record_count==12);
        scenarios++;
    }
}
static void t09(void){
    /* Branch copies exercise isolation of two histories, not physical slots. */
    for(m=2;m<12;m+=3)for(unsigned b=3;b<=5;b++)if(m!=b){
        GameState g;rules_init(&g);variant=b;
        accept(&g,m,0);accept(&g,b,0);
        GameState original=g;
        arrive(&g,m);story(&g);key(&g,KEY_RIGHT);
        TEST(g.bond_choice==1 && g.request_alt==(1u<<m));
        arrive(&g,b);story(&g);target(&g,b,0);deliver(&g,b,0);
        GameState later=g;
        for(unsigned i=0;i<4;i++){
            GameState replay=i%2?later:original;
            TEST(replay.request_done==(i%2?1u<<b:0));
            TEST(replay.request_on==((1u<<m)|(i%2?0:1u<<b)));
            arrive(&replay,m);story(&replay);
            TEST(replay.bond_page==2 && replay.bond_choice==i%2);
            target(&replay,m,i%2);deliver(&replay,m,i%2);
            TEST(replay.request_done==((1u<<m)|(i%2?1u<<b:0)));
            scenarios++;
        }
    }
}
static void paused_page(GameState original){
    GameState g=original;
    key(&g,KEY_R);
    TEST(g.phase==PAUSE && g.pause_return==original.phase && g.menu_screen==5 && g.save_request==1024);
    /* Only acknowledge the menu's list request. No kernel or disk is attached. */
    g.save_request=0;rules_tick(&g,0);
    GameState save=g;
    key(&save,KEY_DOWN);key(&save,KEY_A);
    TEST(save.menu_screen==6 && save.save_request==1024);
    save.save_request=0;rules_tick(&save,0);key(&save,KEY_A);
    TEST(save.menu_screen==3 && save.save_request==256);
    key(&g,KEY_R);
    TEST(g.phase==original.phase && g.bond_page==original.bond_page && g.bond_choice==original.bond_choice);
    TEST(g.request_on==original.request_on && g.request_done==original.request_done && g.request_ready==original.request_ready);
    TEST(g.reward_flags==original.reward_flags && g.request_alt==original.request_alt);
    scenarios++;
}
static void t10(void){
    for(m=0;m<12;m++){
        GameState g;rules_init(&g);arrive(&g,m);
        key(&g,KEY_A);key(&g,KEY_SELECT);TEST(g.phase==BOND && !g.friends[m]);paused_page(g);
        g.friends[m]=1;key(&g,KEY_A);TEST(g.bond_page==1);paused_page(g);
        key(&g,KEY_RIGHT);key(&g,KEY_A);TEST(g.bond_page==2);paused_page(g);
        target(&g,m,1);arrive(&g,m);story(&g);TEST(g.bond_page==3);paused_page(g);
        key(&g,KEY_A);TEST(g.bond_page==4);paused_page(g);
        g.phase=FIELD_BOOK;g.book_region=m;g.book_page=2;key(&g,KEY_START);
        TEST(g.phase==BOND_FILE);paused_page(g);
        key(&g,KEY_RIGHT);TEST(g.bond_page==3);paused_page(g);
        key(&g,KEY_A);TEST(g.phase==FIELD_BOOK && g.request_done==(1u<<m));
    }
}
static void t12(void){
    for(m=0;m<12;m++)for(unsigned s=0;s<9;s++)if(preferred(m,s)==2){
        unsigned bit=1u<<m;
        GameState g;init(&g,m,2);g.request_on=bit;
        book_lead(&g,s);TEST(g.reminder==s+1);
        GameState last=g;last.seen=511u^(1u<<s);
        TEST(shoot(&last,s,1) && last.phase==RESULTS && !last.reminder && (last.friends[m]&4));
        key(&last,KEY_START);TEST(last.day==1 && !last.reminder && last.request_on==bit);
        key(&g,KEY_B);TEST(!g.reminder && g.phase==RESULTS);
        for(variant=0;variant<3;variant++){
            GameState replay=g;
            if(!variant)key(&replay,KEY_START);
            else{
                key(&replay,KEY_B);TEST(replay.phase==OVERWORLD && !replay.reminder);
                if(variant==2){
                    arrive(&replay,(m+1)%12);key(&replay,KEY_A);key(&replay,KEY_START);
                    TEST(replay.phase==PLAY && !replay.reminder);
                }
                arrive(&replay,m);key(&replay,KEY_A);key(&replay,KEY_START);
            }
            TEST(replay.phase==PLAY && replay.day==1 && !replay.reminder);
            TEST(replay.request_on==bit && !replay.request_ready && !(replay.friends[m]&4));
            scenarios++;
        }
    }
}
static void t13(void){
    unsigned off=0,cancel=0,on=0;
    for(m=0;m<12;m++)for(unsigned choice=0;choice<2;choice++)for(unsigned branch=0;branch<2;branch++){
        unsigned slot=bond_target(m,choice),bit=1u<<m;
        if(slot!=guide_subject(m,branch))continue;
        for(variant=0;variant<3;variant++){
            unsigned t=preferred(m,slot);
            if(variant==1 && (!t || birds[region_species(m,slot)].cost==3))continue;
            GameState g;rules_init(&g);accept(&g,m,choice);key(&g,KEY_B);
            for(unsigned step=0;step<5;step++){
                if(step==2 && branch)key(&g,KEY_RIGHT);
                key(&g,KEY_A);
            }
            key(&g,KEY_SELECT);TEST(g.phase==PLAY && g.reminder==slot+1);
            if(variant==2){
                key(&g,KEY_SELECT);key(&g,KEY_UP);key(&g,KEY_DOWN);key(&g,KEY_DOWN);
                key(&g,KEY_A);TEST(!g.reminder);
                key(&g,KEY_B);key(&g,KEY_SELECT);cancel++;
            }
            if(variant!=1){for(unsigned j=0;j<t;j++)key(&g,KEY_B);}
            if(!variant)on++;
            if(variant==1)off++;
            unsigned stamp=rules_subject(&g)==slot?1u<<(g.day-1):0;
            TEST(shoot(&g,slot,1) && g.stamps==stamp);
            TEST(g.request_ready==bit && !g.reminder && !!(g.friends[m]&4)==(!variant));
            TEST(!!(g.photo_flags&4)==(variant==1));
            scenarios++;
        }
    }
    /* The directly offered overlap can be dawn-only. Exercise the early
       branch independently through the same fallback booking routine;
       this does not prove a player's route can reach that exact offer. */
    for(m=0;m<12;m++)for(unsigned c=0;c<2;c++){
        unsigned s=bond_target(m,c);
        if(!preferred(m,s) || birds[region_species(m,s)].cost==3)continue;
        GameState g;rules_init(&g);accept(&g,m,c);key(&g,KEY_A);book_lead(&g,s);
        TEST(g.reminder==s+1 && shoot(&g,s,1));
        TEST((g.request_ready&(1u<<m)) && !(g.friends[m]&4) && (g.photo_flags&4) && !g.reminder);
        off++;scenarios++;
    }
    printf("booking on=%u early=%u cancelled=%u\n",on,off,cancel);
    TEST(on && cancel && off);
}
static void t28(void){
    unsigned equal=0,slots=0;
    for(m=0;m<12;m++)for(unsigned s=0;s<9;s++)if(birds[region_species(m,s)].cost>1){
        GameState g;init(&g,m,preferred(m,s));select_slot(&g,s);
        g.phase=FOCUS;g.trail_mode=1;slots++;
        for(variant=0;variant<2;variant++){
            unsigned normal=0;
            for(unsigned stage=1;stage<=2;stage++){
                g.focus_stage=stage;g.request_done=0;
                unsigned w=rules_focus_width(&g),gold=rules_gold_start(&g);
                g.request_done=variant<<m;
                TEST(rules_focus_width(&g)==w+variant && rules_gold_start(&g)==gold);
                TEST(meter_matches(&g));
                if(stage==1)normal=w;else {TEST(w<=normal);equal+=w==normal;}
                g.seen=1;TEST(rules_focus_width(&g)==w);g.seen=0;
            }
            scenarios++;
        }
    }
    printf("two_stage_slots=%u same_width_pairs=%u\n",slots,equal);
    TEST(slots==72);
}
static void t29(void){
    unsigned narrow=0,widened=0,shields=0;
    for(m=2;m<12;m+=3)for(variant=0;variant<8;variant++){
        unsigned s=campaign_boss_slot(m),token=variant&1,burst=(variant>>1)&1,air=variant>>2;
        GameState initial;init(&initial,m,preferred(m,s));
        initial.request_done=token<<m;
        TEST(aim(&initial,s,burst,air));
        if(!burst){initial.focus_pos=rules_gold_start(&initial);key(&initial,KEY_A);}
        TEST(initial.phase==FOCUS && initial.focus_stage==1+burst);
        unsigned width=rules_focus_width(&initial),gold=rules_gold_start(&initial),lo=rules_focus_start(&initial);
        narrow+=width==3;widened+=width==4 && token;
        for(unsigned x=lo-1;x<=lo+width;x++)for(unsigned miss=0;miss<2;miss++){
            GameState g=initial;g.follow_left=1;
            if(miss){g.focus_pos=0;key(&g,KEY_A);TEST(g.focus_misses==1);}
            g.focus_pos=x;key(&g,KEY_A);
            int earns=x>=gold && x<gold+2 && !miss && (m!=11 || air);
            TEST(!!(g.boss_mask&(1u<<m))==earns);
            if(x>=lo && x<lo+width){
                TEST(g.phase==HAPPY && (g.seen&(1u<<s)));
                TEST(g.energy+rules_cost(&initial)==initial.energy+g.energy_earned);
            }else TEST(g.phase==FOCUS && !g.seen && g.energy==initial.energy);
            scenarios++;
        }
        for(unsigned guard=0;guard<=(m==11);guard++)for(unsigned cancel=0;cancel<2;cancel++){
            GameState g=initial;g.follow_left=1;g.flight_guard=guard;
            if(cancel)key(&g,KEY_B);
            else {g.focus_ticks=FOCUS_PERIOD-1;rules_tick(&g,0);}
            TEST(g.phase==PLAY && !g.follow_left && !g.seen && !g.flight_guard);
            TEST(g.energy==initial.energy-1+guard && g.message==(guard?MSG_COVERED:MSG_ESCAPE));
            unsigned after=g.energy;wait_for(&g,8);TEST(g.energy==after);
            shields+=guard;scenarios++;
        }
    }
    TEST(narrow && widened && shields);
}
static void t58(void){
    for(m=0;m<12;m++)for(variant=0;variant<2;variant++){
        GameState g;rules_init(&g);accept(&g,m,variant);target(&g,m,variant);deliver(&g,m,variant);
        unsigned count=g.record_count,score=g.score;
        arrive(&g,(m+1)%12);arrive(&g,m);story(&g);
        TEST(g.bond_page==4 && g.bond_choice==variant);
        key(&g,KEY_A);TEST((g.sound_event&255u)!=FX_GIFT);
        key(&g,KEY_B);key(&g,KEY_SELECT);key(&g,KEY_UP);key(&g,KEY_DOWN);key(&g,KEY_DOWN);key(&g,KEY_START);
        TEST(g.phase==BOND_FILE && g.bond_page==4 && g.book_region==m);
        key(&g,KEY_LEFT);TEST(g.bond_page==3 && g.request_alt==(variant<<m));
        key(&g,KEY_RIGHT);key(&g,KEY_A);
        TEST(g.phase==FIELD_BOOK && g.record_count==count && g.score==score && g.request_done==(1u<<m));
        TEST(!g.request_on && !g.request_ready && (g.sound_event&255u)!=FX_GIFT);
        scenarios++;
    }
}
static void t59(void){
    unsigned hidden=0;
    for(m=0;m<12;m++){
        GameState g;rules_init(&g);arrive(&g,m);story(&g);
        TEST(g.phase==NPC_DIALOG && !g.friends[m] && !g.request_on);
        for(unsigned k=0;k<6;k++)key(&g,KEY_A);
        TEST(g.phase==PLAY && g.friends[m]==1);
        accept(&g,m,0);GameState original=g;key(&original,KEY_A);
        unsigned old=bond_target(m,0);
        TEST(!original.request_ready && !original.record_count);
        if(birds[region_species(m,old)].cost==3){
            original.time=(preferred(m,old)+1)%3;original.day=original.time+1;
            original.flock_ticks=0;key(&original,KEY_A);
            TEST(original.message==MSG_HIDDEN && !original.request_ready && !original.record_count);hidden++;
        }
        key(&g,KEY_RIGHT);TEST(g.bond_choice==1);
        key(&g,KEY_A);TEST(!g.request_ready && !g.record_count);
        g.time=preferred(m,old);g.day=g.time+1;
        TEST(shoot(&g,old,1) && !g.request_ready);
        start_trip(&g);arrive(&g,m);story(&g);target(&g,m,1);
        TEST(g.request_ready==(1u<<m) && g.friends[m]==1);
        /* A fixture grants the station clear, never the gift or heart. */
        g.cleared_mask|=1u<<m;arrive(&g,m);key(&g,KEY_A);
        for(unsigned k=0;k<8;k++)key(&g,KEY_A);
        TEST(g.phase==REWARD_ANIM && g.friends[m]==3 && (g.reward_flags&(1u<<m)));
        key(&g,KEY_A);start_trip(&g);arrive(&g,m);key(&g,KEY_A);
        for(unsigned k=0;k<5;k++)key(&g,KEY_A);
        key(&g,KEY_SELECT);TEST(g.phase==PLAY && g.reminder);
        unsigned booked=g.reminder-1;
        for(unsigned j=0;j<preferred(m,booked);j++)key(&g,KEY_B);
        TEST(shoot(&g,booked,1) && g.friends[m]==7 && g.request_ready==(1u<<m));
        scenarios++;
    }
    TEST(hidden>0);
}
static void t65(void){
    unsigned available=0,conditional=0;
    for(m=0;m<12;m++)for(unsigned t=0;t<3;t++)for(unsigned a=0;a<9;a++)for(unsigned b=a+1;b<9;b++){
        for(variant=0;variant<8;variant++)for(unsigned e=1;e<=5;e++){
            GameState g;init(&g,m,t);g.journal_return=PLAY;
            g.seen=511u^(1u<<a)^(1u<<b);g.energy=e;
            g.location=(a+variant)%3;g.alert=(b+variant)%3;
            g.hide_pass=variant&1;g.hide_found=g.hide_pass<<m;
            g.tide_pass=m<3 && (variant&2);g.time_chain=m/3==2 && (variant&4);
            GameState before=g;
            unsigned predicted=plan_options(&g),needs=plan_gold_only(&g);
            TEST(!memcmp(&g,&before,sizeof g));
            unsigned can[2]={0,0},option=1u<<(a/3==b/3?a/3:3);
            for(unsigned gold=0;gold<2;gold++)for(unsigned rev=0;rev<2;rev++){
                GameState copy=g;
                unsigned first=rev?b:a,second=rev?a:b;
                if(!shoot(&copy,first,gold))continue;
                TEST(copy.energy<=DAY_ENERGY);
                if(shoot(&copy,second,1)){
                    TEST(copy.phase==RESULTS && copy.energy<=DAY_ENERGY && copy.seen==511);
                    can[gold]=option;
                }
            }
            TEST(predicted==can[1] && needs==(can[1]&~can[0]));
            available+=!!predicted;conditional+=!!needs;scenarios++;
        }
    }
    printf("affordable=%u gold_only=%u\n",available,conditional);
    TEST(available && conditional);
}
static void t71(void){
    for(unsigned n=0;n<=100;n++){
        unsigned parts[5],rest=n;
        for(unsigned i=0;i<5;i++){parts[i]=rest>20?20:rest;rest-=parts[i];}
        unsigned p=five_scores(parts[0],parts[1],parts[2],parts[3],parts[4]);
        unsigned expected=!n?0:1+(n>=40)+(n>=60)+(n>=75)+(n>=90);
        TEST(print_total(p)==n && print_stars(p)==expected);
        scenarios++;
    }
    for(unsigned j=0;j<5;j++)for(int i=-1;i<=21;i++){
        int v[5]={0};v[j]=i;
        unsigned word=five_scores(v[0],v[1],v[2],v[3],v[4]);
        TEST(word==((unsigned)(i<0?0:i>20?20:i)<<(j*5)));
        scenarios++;
    }
    for(m=0;m<12;m++)for(unsigned slot=0;slot<9;slot++){
        GameState g;init(&g,m,preferred(m,slot));unsigned id=region_species(m,slot);
        g.photo[id]=1;PhotoPrint legacy=album_view(&g,id,0);
        TEST(legacy.meta==1 && !legacy.points && !print_stars(legacy.points));
        g.photo[id]=0;TEST(shoot(&g,slot,1));
        PhotoPrint p=g.last_print,old=g.first_print;
        unsigned pose=(p.meta>>2)&3,score=g.score;
        TEST(g.first_photo==id+1 && g.best_photo==id+1 && g.last_id==id+1);
        TEST((g.improved&15)==15 && p.points && print_total(p.points)<=100);
        for(unsigned i=0;i<5;i++)TEST(((p.points>>(5*i))&31)<=20);
        p.scene^=1;remember_photo(&g,id,pose,p.meta&3,p);
        TEST(g.score==score && !g.improved && g.record_count==2);
        TEST(g.first_print.scene==old.scene && g.prints[id][pose].scene==old.scene && g.last_print.scene==p.scene);
        scenarios++;
    }
}
static void t100(void){
    for(m=0;m<12;m++)for(variant=0;variant<2;variant++)for(unsigned old=0;old<12;old++)if(old!=m){
        GameState g;init(&g,old,0);g.hide_pass=variant;g.hide_found=1u<<old;
        arrive(&g,m);g.map_x=hide_tiles[m][2];g.map_y=hide_tiles[m][3];
        unsigned x=hide_tiles[m][0],y=hide_tiles[m][1];
        key(&g,x<g.map_x?KEY_LEFT:x>g.map_x?KEY_RIGHT:y<g.map_y?KEY_UP:KEY_DOWN);
        TEST(g.map_x==x && g.map_y==y);key(&g,KEY_A);
        TEST(g.phase==HIDE && g.hide_new && g.hide_pass==variant && g.trip_region==old);
        key(&g,KEY_B);key(&g,KEY_A);TEST(!g.hide_new && g.hide_pass==variant);key(&g,KEY_B);
        arrive(&g,m);key(&g,KEY_A);key(&g,KEY_START);TEST(g.phase==PLAY && g.hide_pass && g.trip_region==m);
        unsigned plain=(m+1)%12;if(plain==old)plain=(plain+1)%12;
        arrive(&g,plain);key(&g,KEY_A);key(&g,KEY_START);
        TEST(g.phase==PLAY && !g.hide_pass && g.trip_region==plain);
        TEST(g.hide_found==((1u<<m)|(1u<<old)));
        scenarios++;
    }
}
int main(int argc,char **argv){
    static const struct {const char *id; void (*run)(void);} tests[]={
        {"T08",t08},{"T09",t09},{"T10",t10},{"T12",t12},{"T13",t13},{"T28",t28},
        {"T29",t29},{"T58",t58},{"T59",t59},{"T65",t65},{"T71",t71},{"T100",t100}
    };
    if(argc!=2)return 2;
    for(unsigned i=0;i<sizeof tests/sizeof tests[0];i++)if(!strcmp(argv[1],tests[i].id)){
        tests[i].run();
        TEST(scenarios!=0);
        printf("%s %s cases=%u assertions=%u errors=%u\n",argv[1],failures?"FAIL":"PASS",scenarios,checks,failures);
        return failures!=0;
    }
    return 2;
}
#endif
