/* Compiled only for Q-series ARM validation, alongside the original kernel.
 * Include the real rules so the price/pose and persistence assertions can
 * compare recorded state with independent expectations at exact boundaries. */
#include "platform.h"
#include "services.h"
#include "rules.c"
extern Gba game;
static unsigned nchecks,failed_at,observed;
#define CHECK(x) do{nchecks++;if(!(x)){if(!failed_at)failed_at=__LINE__;}}while(0)
static void ticks(GameState *g,unsigned n){while(n--)rules_tick(g,0);}
static void key(GameState *g,unsigned k){rules_input(g,k);}
static void setslot(GameState*g,unsigned i){g->habitat=i/3;g->selection=i%3;}
static void init(GameState*g,unsigned m,unsigned t){
    rules_init(g);g->region=g->map_book=m;start_trip(g);g->flock_ticks=0;
    g->day=t+1;g->time=t;
}
static int persist(GameState*g){
    GameState *stored=(GameState*)game.ewram;
    *stored=*g;save_slot_write(0,&game);
    stored->magic=0;
    if(!save_slot_read(0,&game)||stored->magic!=g->magic)return 0;
    *g=*stored;return 1;
}
static int shot(GameState*g,unsigned i,int gold,int burst){
    g->phase=PLAY;g->flock_ticks=0;setslot(g,i);key(g,KEY_A);
    if(g->phase!=PAN)return 0;
    g->camera_x=g->bird_x;g->camera_y=g->bird_y;
    key(g,burst?KEY_START:KEY_A);
    if(g->phase==FRAMING){g->camera_x=g->bird_x;g->camera_y=g->bird_y;key(g,KEY_A);}
    for(int k=0;k<2 && g->phase==FOCUS;k++){
        g->focus_pos=gold?rules_gold_start(g):rules_focus_start(g)+rules_focus_width(g)-1;
        key(g,KEY_A);
    }
    if(g->phase!=HAPPY)return 0;
    ticks(g,HAPPY_TICKS);return 1;
}
static void q08(void){
    GameState g;init(&g,0,0);g.journal_return=PLAY;g.energy=2;g.location=2;g.seen=259;g.tide_pass=1;g.alert=1;
    CHECK(!plan_options(&g));CHECK(shot(&g,3,0,0));CHECK(!g.tide_pass&&g.energy==1);
    CHECK(!shot(&g,6,0,0)&&g.message==MSG_TIRED);
    g.tide_pass=1;CHECK(shot(&g,6,0,0)&&!g.energy);
}
static void q09(void){
    for(unsigned m=0;m<12;m++)for(unsigned t=0;t<3;t++)for(unsigned pattern=0;pattern<9;pattern++){
        GameState g;init(&g,m,t);g.journal_return=PLAY;g.location=pattern%3;g.alert=pattern/3;
        g.energy=1+(pattern*5+t)%9;g.tide_pass=pattern&1;g.time_chain=pattern&1;
        unsigned options[2]={0,0};GameState original=g;
        for(unsigned gold=0;gold<2;gold++)for(unsigned a=0;a<9;a++){
            GameState first=g;if(!shot(&first,a,gold,0))continue;
            if(birds[region_species(m,a)].cost>1 && g.energy>=campaign_cost(&(GameState){.region=m,.location=g.location,.habitat=a/3,.alert=g.alert,.tide_pass=g.tide_pass},birds[region_species(m,a)].cost)+1){
                GameState burst=g;CHECK(shot(&burst,a,gold,1));
                CHECK(burst.energy+1==first.energy || first.energy==DAY_ENERGY);
            }
            for(unsigned b=0;b<9;b++)if(b!=a){
                GameState copy=first;if(shot(&copy,b,gold,0))options[gold]|=1u<<(a/3==b/3?a/3:3);
                observed++;
            }
        }
        CHECK(plan_options(&g)==options[1]);CHECK(plan_gold_only(&g)==(options[1]&~options[0]));
        unsigned changed=0;
        for(unsigned k=0;k<sizeof g;k++)changed|=((unsigned char*)&original)[k]^((unsigned char*)&g)[k];
        CHECK(!changed);
    }
}
static void dialog(GameState*g){
    rules_init(g);g->phase=NPC_DIALOG;g->region=g->map_book=SEA_MAP;g->guide_step=2;key(g,KEY_RIGHT);
}
static void q10(void){
    for(unsigned directed=0;directed<2;directed++)for(unsigned page=3;page<=6;page++){
        GameState g;dialog(&g);g.outer_runs=2;
        for(unsigned i=2;i<5;i++)key(&g,KEY_A);
        if(directed)key(&g,KEY_SELECT);
        if(page==6)key(&g,KEY_A);
        while(g.guide_step>page)key(&g,KEY_LEFT);
        key(&g,KEY_LEFT);key(&g,KEY_A);
        CHECK(g.reply && g.seabird_goal==30*directed);
        GameState change=g;while(change.guide_step>2)key(&change,KEY_LEFT);
        key(&change,KEY_RIGHT);CHECK(!change.reply&&!change.seabird_goal);
        key(&g,KEY_START);CHECK(g.phase==SEAWATCH && g.sea_route && g.seabird_goal==30*directed);
    }
}
static void flock(GameState*g,unsigned lan){
    dialog(g);key(g,KEY_START);g->squad=lan?8:0;g->sea_spawn=800;
    g->flock[0].species=35;g->flock[0].state=SEA_MARK;g->flock[0].x=16*110;
    g->flock[0].y=80;g->flock[0].speed=20;g->flock[0].size=0;
}
static void q11(void){
    for(unsigned lan=0;lan<2;lan++)for(unsigned mode=0;mode<4;mode++){
        GameState g;flock(&g,lan);g.flock[1]=g.flock[0];
        if(mode==1)g.flock[0].species=36;
        if(mode==2)g.flock[0].x-=3*16;
        if(mode==3)g.flock[1].state=SEA_GONE;
        for(unsigned t=0;t<80 && !deck_ready(&g);t++){
            if(t==7 || t==30 || t==53)key(&g,KEY_RIGHT);
            rules_tick(&g,0);
        }
        CHECK(deck_ready(&g));
        unsigned target=g.deck_target;
        CHECK(target && target<=2 && sea_bird_visible(&g,target-1));
        GameState left=g;
        if(target)left.flock[target-1].state=SEA_GONE;
        CHECK(!deck_ready(&left));rules_tick(&left,0);CHECK(left.deck_hold<=1);
        key(&g,KEY_A);CHECK(g.sea_count==1&&g.deck_stamps==1&&g.flock[target?target-1:0].state==SEA_TALLIED);
    }
}
static void q13(void){
    unsigned possible[39]={0},seen[39]={0},perch=0,fly=0;
    for(unsigned m=0;m<12;m++)for(unsigned t=0;t<3;t++)for(unsigned slot=0;slot<9;slot++){
        unsigned id=region_species(m,slot);
        if(birds[id].cost==3&&birds[id].preferred!=t)continue;
        for(unsigned air=0;air<2;air++){
            GameState g;init(&g,m,t);setslot(&g,slot);
            unsigned pose=air?FIELD_FLUTTER:field_activity(&g);
            g.airborne=air;g.phase=FOCUS;g.focus_stage=1;g.focus_pos=rules_gold_start(&g);
            key(&g,KEY_A);CHECK(g.record_count==1&&g.behavior[id]==(1u<<pose));
            possible[id]|=1u<<pose;seen[id]|=g.behavior[id];if(air)fly++;else perch++;
        }
    }
    for(unsigned i=30;i<39;i++){GameState g;flock(&g,0);g.flock[0].species=i;key(&g,KEY_A);possible[i]=8;seen[i]=g.behavior[i];}
    for(unsigned i=0;i<39;i++){CHECK(seen[i]&&seen[i]==possible[i]);observed+=rules_count(seen[i]);}
    CHECK(fly==perch&&observed==74);
}
static void q14(void){
    GameState g;init(&g,0,0);unsigned id=0,other=0;
    for(unsigned m=1;m<12&&!other;m++)for(unsigned a=0;a<9;a++)for(unsigned b=0;b<9;b++)
        if(region_species(0,a)==region_species(m,b)){id=region_species(0,a);other=m;}
    CHECK(other);
    remember_photo(&g,id,0,2,(PhotoPrint){0,2u*6,0});unsigned shot0=g.photo[id];
    g.phase=FIELD_BOOK;g.album_cursor=id;key(&g,KEY_A);
    g.region=other;g.time=2;
    remember_photo(&g,id,1,1,(PhotoPrint){0,1u*6,0});remember_photo(&g,id,2,2,(PhotoPrint){0,2u*6,0});CHECK(g.photo[id]==shot0&&g.origin[id]==1);
    remember_photo(&g,id,3,3,(PhotoPrint){0,3u*6,0});CHECK(((g.photo[id]>>6)&15)==other&&g.behavior[id]==15);
    g.region=SEA_MAP;g.sea_day=3;
    for(unsigned i=31;i<39;i++)if(i<=32||i==38){remember_photo(&g,i,3,2,(PhotoPrint){0,2u*6,0});sea_record(&g,i);}
    CHECK(persist(&g));CHECK(g.favorite==id+1&&g.record_count==7&&g.origin[id]==1&&g.behavior[id]==15);
    for(unsigned i=31;i<39;i++)if(i<=32||i==38)CHECK(rules_atlas_has(&g,i)&&g.origin[i]==13&&((g.photo[i]>>4)&3)==2);
}
static void q16(void){
    unsigned forced=0,ordinary=0;
    for(unsigned m=0;m<12;m++)for(unsigned t=0;t<3;t++)for(unsigned s=0;s<9;s++){
        unsigned id=region_species(m,s);if(birds[id].cost==3&&birds[id].preferred!=t)continue;
        for(unsigned seed=0;seed<256;seed++){
            GameState g;init(&g,m,t);setslot(&g,s);g.trail_mode=1;g.random_state=seed;
            key(&g,KEY_A);CHECK(g.phase==PAN);
            for(unsigned j=0;j<48;j++){
                if((seed&1)&&j%6==0&&!field_search_visible(&g))key(&g,field_search_direction(&g));
                rules_tick(&g,0);
            }
            for(unsigned j=0;j<24&&!field_search_visible(&g);j++)key(&g,field_search_direction(&g));
            CHECK(field_search_visible(&g));key(&g,KEY_A);observed++;
            if(m==11){CHECK(g.phase==FRAMING);forced++;}else ordinary|=g.phase==FRAMING?1:2;
        }
    }
    CHECK(observed==64512&&forced==5376&&ordinary==3);
}
static void q17(void){
    for(unsigned m=0;m<12;m++)for(unsigned valid=0;valid<2;valid++){
        GameState g;init(&g,m,0);g.trail_mode=g.trail_solved=1;
        g.encounter_ticks=48;g.airborne=1;
        switch(m){
        case 0:g.habitat=1;g.time=valid;break;
        case 1:g.focus_misses=!valid;break;
        case 2:g.encounter_ticks=47+valid;break;
        case 3:g.habitat=1;g.time=!valid;break;
        case 4:g.habitat=1;g.seen=8*valid;break;
        case 5:g.focus_misses=!valid;break;
        case 6:g.location=!valid;break;
        case 7:g.location=valid;break;
        case 8:g.time=!valid;break;
        case 9:g.airborne=!valid;break;
        case 10:g.habitat=1;break;
        default:g.encounter_ticks=47+valid;break;
        }
        g.focus_pos=rules_gold_start(&g)+(m==10&&!valid?2:1);
        field_record(&g,g.habitat*3+1);
        CHECK(!!g.trail_marks==valid&&g.score==2+5*valid&&!g.boss_mask&&!g.stamps);
        g.trail_solved=1;field_record(&g,g.habitat*3+1);CHECK(g.score==4+5*valid);
        start_trip(&g);CHECK(!g.trip_marks&&!!g.trail_marks==valid);
    }
}
static void q18(void){
    GameState g;init(&g,0,0);g.journal_return=PLAY;
    CHECK(shot(&g,6,0,0));g.phase=FIELD_BOOK;g.book_page=3;g.wish=0;key(&g,KEY_A);
    CHECK(g.challenge_slot==1&&!g.trip_hits);field_record(&g,3);CHECK(!g.challenge_done);
    key(&g,KEY_A);CHECK(!g.challenge_slot&&!g.trip_hits);g.wish=3;key(&g,KEY_A);
    CHECK(g.challenge_slot==4);field_record(&g,0);CHECK(!g.challenge_done);
    CHECK(persist(&g)&&g.trip_hits==1);unsigned points=g.score;g.habitat=1;field_record(&g,3);
    CHECK(g.challenge_done&&g.score==points+4);field_record(&g,4);key(&g,KEY_A);
    CHECK(g.challenge_done&&g.score==points+4);
    g.phase=PLAY;key(&g,KEY_B);CHECK(!g.challenge_slot&&!g.trip_hits&&!g.challenge_done);
    g.challenge_slot=1;key(&g,KEY_START);key(&g,KEY_A);CHECK(!g.challenge_slot);
    g.challenge_slot=2;g.region=1;start_trip(&g);CHECK(!g.challenge_slot);
}
static void q19(void){
    GameState g;init(&g,1,0);
    for(unsigned i=0;i<4;i++){
        CHECK(g.season==i);g.airborne=1;field_record(&g,0);CHECK(g.seasonal[i]==2&&!g.trail_marks);
        if(i&1){g.day=3;g.phase=PLAY;key(&g,KEY_B);CHECK(g.phase==RESULTS);start_trip(&g);}
        else{key(&g,KEY_START);key(&g,KEY_A);}
    }
    CHECK(g.visits[1]==5&&!g.season);
    rules_init(&g);g.trail_mode=1;
    for(unsigned m=0;m<12;m++){g.region=m;start_trip(&g);CHECK(g.season==0);g.trail_marks|=1u<<m;}
    CHECK(g.trail_marks==LAND_MASK&&!g.seasonal[3]);
}
static void q20(void){
    unsigned counts[]={0,3,4,5,9,10,12};
    for(unsigned j=0;j<7;j++){
        GameState g;rules_init(&g);g.crew=(1u<<counts[j])-1;g.phase=SEA_PORT;key(&g,KEY_SELECT);
        if(j<2){CHECK(g.phase==SEA_PORT);key(&g,KEY_A);CHECK(g.phase==SEA_PORT);continue;}
        CHECK(g.phase==TEAM_PICK);key(&g,KEY_A);key(&g,KEY_START);CHECK(g.phase==TEAM_PICK);
        if(j<6){g.crew_cursor=11;key(&g,KEY_A);CHECK(!(g.squad_draft&2048));}
        key(&g,KEY_B);CHECK(!g.squad);
    }
    for(unsigned mask=0;mask<4096;mask++)if(rules_count(mask)==4){
        for(unsigned rev=0;rev<2;rev++){
            GameState g;rules_init(&g);g.crew=4095;g.phase=SEA_PORT;key(&g,KEY_SELECT);
            for(unsigned i=0;i<12;i++){unsigned idx=rev?11-i:i;
                if((15^mask)&(1u<<idx) && idx<4){g.crew_cursor=idx;key(&g,KEY_A);}}
            for(unsigned i=0;i<12;i++){unsigned idx=rev?11-i:i;
                if((15^mask)&(1u<<idx) && idx>=4){g.crew_cursor=idx;key(&g,KEY_A);}}
            key(&g,KEY_START);CHECK(g.squad==mask&&g.phase==SEA_PORT);observed++;
            if(mask==30)CHECK(persist(&g)&&field_team(&g)==30);
        }
    }
}
static void q21(void){
    for(unsigned j=0;j<12;j++)for(unsigned hit=0;hit<2;hit++){
        GameState g;flock(&g,0);g.squad=1u<<j;g.assist=1;
        g.sea_day=hit?1:2;if(j==6&&hit)g.sea_day=3;
        g.flock[0].size=hit?(j==5?2:0):1;
        g.flock[0].x=16*(hit?120:145);
        if(j==9)for(unsigned i=30;i<39;i++)if((birds[i].cost==3)==hit)g.flock[0].species=i;
        if(!hit){g.atlas_seen=0xffffffff;g.atlas_high=127;}
        if(j==10||j==11)g.sea_route=(j==11)==hit;
        if(j==8&&hit){g.deck_target=1;g.deck_hold=24;g.deck_follow=6;g.deck_origin=-6;}
        deck_mark(&g,0);
        unsigned want=j==0||j==3?0:!hit?0:j==8?7:1;
        CHECK(g.deck_bonus==want);observed+=g.deck_bonus;
    }
    GameState g;flock(&g,0);g.assist=1;deck_mark(&g,0);CHECK(!g.deck_bonus);
}
static void q22(void){
    GameState g;dialog(&g);
    for(unsigned run=0;run<3;run++){
        g.phase=NPC_DIALOG;g.guide_step=5;g.reply=1;key(&g,KEY_SELECT);
        CHECK(g.seabird_goal==(run==2?30u:0u));key(&g,KEY_START);
        if(run==2){ticks(&g,25);CHECK(g.goal_passed&&!rules_atlas_has(&g,30)&&g.flock[0].species==30);break;}
        g.sea_spawn=800;g.flock[0].state=SEA_MARK;g.flock[0].species=35;g.flock[0].x=16*120;g.flock[0].y=80;
        key(&g,KEY_A);for(unsigned i=0;i<3;i++)key(&g,KEY_B);
        CHECK(g.outer_runs==run+1);CHECK(persist(&g)&&g.outer_runs==run+1);
    }
    g.phase=NPC_DIALOG;g.reply=1;g.guide_step=5;g.seabird_goal=0;g.atlas_seen=0xffffffff;g.atlas_high=63;
    key(&g,KEY_SELECT);CHECK(g.seabird_goal==38);g.atlas_high=127;key(&g,KEY_SELECT);CHECK(!g.seabird_goal);
    g.guide_step=2;g.seabird_goal=38;key(&g,KEY_LEFT);CHECK(!g.seabird_goal);
    key(&g,KEY_START);key(&g,KEY_START);key(&g,KEY_A);CHECK(!g.goal_passed&&!g.seabird_goal);
}
static void q23(void){
    for(unsigned lan=0;lan<2;lan++)for(unsigned mode=0;mode<5;mode++)for(unsigned early=0;early<2;early++){
        GameState g;flock(&g,lan);
        for(unsigned t=0;t<(lan?18:24)-early;t++){
            if(mode==1&&t==7)key(&g,KEY_RIGHT);
            if(mode==2&&t==7)key(&g,KEY_LEFT);
            if(mode==3&&t>=7)key(&g,t&1?KEY_RIGHT:KEY_LEFT);
            rules_tick(&g,0);
        }
        if(mode==4)key(&g,KEY_RIGHT);
        unsigned expect=!early&&(mode==1||mode==2);
        CHECK(!!deck_ready(&g)==expect);key(&g,KEY_A);key(&g,KEY_A);
        CHECK(g.sea_count==1&&g.deck_stamps==expect);observed++;
    }
}
static void q24(void){
    unsigned arrows[]={KEY_RIGHT,KEY_LEFT,KEY_DOWN,KEY_UP};
    for(unsigned m=0;m<12;m++){
        unsigned mask=0;
        for(int y=1;y<=5;y++)for(int x=1;x<=13;x++)for(unsigned d=0;d<4;d++){
            int px=x-(d==0)+(d==1),py=y-(d==2)+(d==3);
            if(!world_walkable(m,x,y)||px<=0||px>=14||!world_walkable(m,px,py))continue;
            for(unsigned k=0;k<6;k++){
                GameState g;init(&g,m,k%3);g.phase=OVERWORLD;g.map_x=px;g.map_y=py;
                g.energy=k==1?0:9;g.seen=k==2?511:0;g.tide_pass=k==3;g.alert=k==4?2:0;
                if(k==5)g.trip_region=13;
                key(&g,arrows[d]);observed++;
                if(!g.encounter)continue;
                unsigned h=g.encounter-1,s=world_perch_slot(&g,h);
                int hint=world_observe_here(&g);
                key(&g,KEY_A);
                if(hint>0){CHECK(g.phase==PLAY&&3*g.habitat+g.selection==s);mask|=1u<<h;
                    CHECK(rules_cost(&g)<=g.energy);g.flock_ticks=0;key(&g,KEY_A);CHECK(g.phase==PAN);}
                if(hint<0)CHECK(g.phase==OVERWORLD);
            }
        }
        CHECK(mask==7);
    }
}
static void q25(void){
    for(unsigned m=2;m<12;m+=3)for(unsigned t=0;t<3;t++){
        GameState g;init(&g,m,t);unsigned slot=campaign_boss_slot(m);
        unsigned correct=birds[region_species(m,slot)].preferred;
        setslot(&g,slot);g.region_seen[m]=511^(1u<<slot);key(&g,KEY_A);
        if(t!=correct){CHECK(g.phase==PLAY&&g.message==MSG_HIDDEN&&!g.boss_mask);continue;}
        CHECK(g.phase==PAN);key(&g,KEY_B);CHECK(!g.boss_mask&&!g.trail_marks);
        for(unsigned branch=0;branch<4;branch++){
            GameState a=g;a.phase=FOCUS;a.focus_stage=1;a.airborne=branch!=2;
            a.focus_pos=rules_gold_start(&a)+(branch==1?2:0);a.focus_misses=branch==3;
            key(&a,KEY_A);
            unsigned accepted=branch==0||(branch==2&&m!=11);
            CHECK(!!a.boss_mask==accepted&&!!a.cleared_mask==accepted&&!a.trail_marks);observed++;
        }
    }
}
static void q27(void){
    for(unsigned mode=0;mode<5;mode++)for(unsigned records=0;records<3;records++){
        GameState g;init(&g,11,0);g.phase=FINALE;g.finale_ticks=FINALE_TICKS;
        g.cleared_mask=records==2?4095:2048;g.assist=records!=2;
        if(records==1){remember_photo(&g,1,1,3,(PhotoPrint){0,3u*6,0});g.favorite=2;}
        if(!mode)ticks(&g,FINALE_TICKS);
        else if(mode<3)key(&g,mode==1?KEY_A:KEY_B);
        else {key(&g,KEY_START);CHECK(g.phase==WHARF_CONFIRM);key(&g,mode==3?KEY_B:KEY_A);}
        CHECK(g.phase==(mode==4?SEA_PORT:OVERWORLD)&&!g.finale_ticks&&!g.reward_flags&&g.record_count==(records==1));
        CHECK(g.cleared_mask==(records==2?4095u:2048u));observed++;
    }
}
static void q31(void){
    unsigned seq[]={KEY_UP,KEY_UP,KEY_DOWN,KEY_DOWN,KEY_LEFT,KEY_RIGHT,KEY_LEFT,KEY_RIGHT,KEY_A,KEY_A,KEY_B,KEY_B};
    for(unsigned alt=0;alt<2;alt++)for(unsigned delay=29;delay<=31;delay++){
        GameState g;init(&g,0,0);seq[5]=alt?KEY_LEFT:KEY_RIGHT;seq[6]=alt?KEY_RIGHT:KEY_LEFT;
        for(unsigned j=0;j<12;j++){if(j==8)ticks(&g,delay);key(&g,seq[j]);}
        CHECK(g.assist==(delay<=30));
        if(g.assist){
            g.phase=OVERWORLD;key(&g,KEY_B);key(&g,KEY_RIGHT);key(&g,KEY_A);
            CHECK(g.map_book==1&&!g.unlocked);
            for(unsigned j=0;j<12;j++)key(&g,seq[j]);
            CHECK(!g.assist&&!g.unlocked&&!g.map_book&&!g.cleared_mask);
        }
        rules_init(&g);g.phase=OVERWORLD;for(unsigned j=0;j<8;j++)key(&g,seq[j]);
        key(&g,KEY_START);key(&g,KEY_B);for(unsigned j=8;j<12;j++)key(&g,seq[j]);CHECK(!g.assist);
        rules_init(&g);for(unsigned j=0;j<10;j++)key(&g,seq[j]);key(&g,KEY_UP);key(&g,KEY_B);CHECK(!g.assist);
    }
}
static void run_extra(const char *name,void (*fn)(void)){
    nchecks=failed_at=observed=0;fn();
    uart_puts("EXTRA ");uart_puts(name);uart_puts(failed_at?" FAIL":" PASS");
    uart_puts(" checks=");uart_num(nchecks);uart_puts(" observed=");uart_num(observed);
    uart_puts(" failed_line=");uart_num(failed_at);uart_puts("\n");
}
#include "camera_checks.h"
void extra_tests(void){
    run_extra("CAM-01",cam1);run_extra("CAM-02",cam2);run_extra("CAM-03",cam3);
    run_extra("CAM-04",cam4);run_extra("CAM-05",cam5);
    run_extra("Q08",q08);
    run_extra("Q09",q09);
    run_extra("Q10",q10);
    run_extra("Q11",q11);
    run_extra("Q13",q13);
    run_extra("Q14",q14);
    run_extra("Q16",q16);
    run_extra("Q17",q17);
    run_extra("Q18",q18);
    run_extra("Q19",q19);
    run_extra("Q20",q20);
    run_extra("Q21",q21);
    run_extra("Q22",q22);
    run_extra("Q23",q23);
    run_extra("Q24",q24);
    run_extra("Q25",q25);
    run_extra("Q27",q27);
    run_extra("Q31",q31);
}
