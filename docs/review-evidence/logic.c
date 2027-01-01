/* Exploratory rule probes. Compile from project root, see ../postbook-audit.md. */
#include <stdio.h>
#include <assert.h>
#include "rules.h"
#include "field_activity.h"
#include "sea_geometry.h"
unsigned guide_subject(unsigned province,unsigned reply);

static void team_appointments(void) {
    unsigned n=0,changed=0,empty=0,early=0,seen=0;
    for(unsigned m=0;m<12;m++)for(unsigned j=0;j<2;j++)for(unsigned t=0;t<3;t++)
    for(unsigned mask=0;mask<512;mask++){
        GameState g;rules_init(&g);
        g.phase=NPC_DIALOG;g.day=t+1;g.time=t;g.seen=mask;g.map_book=g.trip_region=g.region=m;
        g.guide_step=5;g.branch=j;
        unsigned a=guide_subject(m,j);
        unsigned b=guide_lead(&g,a);
        n++;seen+=!!(mask&(1u<<a));
        if(b==9){empty++;continue;}
        changed+=b!=a;
        unsigned id=region_species(m,b);
        if(birds[id].cost!=3 && birds[id].preferred>t)early++;
    }
    printf("RANGE appointments synthetic=%u original_seen=%u new_subject=%u no_lead=%u early_possible=%u\n",n,seen,changed,empty,early);
}
static void pose_range(void){
    unsigned mask[39]={0},sum=0,counts[5]={0};
    for(unsigned m=0;m<12;m++)for(unsigned s=0;s<9;s++)for(unsigned t=0;t<3;t++){
        GameState g;rules_init(&g);
        g.region=m;g.time=t;g.habitat=s/3;g.selection=s%3;
        unsigned id=region_species(m,s);
        if(birds[id].cost==3 && birds[id].preferred!=t)continue;
        mask[id]|=(1u<<field_activity(&g))|(1u<<FIELD_FLUTTER);
    }
    for(unsigned id=30;id<39;id++)mask[id]=1u<<FIELD_FLUTTER;
    for(unsigned id=0;id<39;id++){
        unsigned num=rules_count(mask[id]);
        counts[num]++;sum+=num;
        printf("POSE %02u %s mask=%x allowed=%u\n",id,birds[id].name,mask[id],num);
    }
    printf("RANGE pose upperbound=%u/156 birds_with_1=%u with_2=%u with_3=%u with_4=%u\n",sum,counts[1],counts[2],counts[3],counts[4]);
}
static int snap(GameState *g,unsigned slot,int gold) {
    g->phase=PLAY;g->habitat=slot/3;g->selection=slot%3;g->flock_ticks=0;
    rules_input(g,KEY_A);
    if(g->phase!=PAN)return 0;
    g->camera_x=g->bird_x;g->camera_y=g->bird_y;
    rules_input(g,KEY_A);
    if(g->phase==FRAMING) {g->camera_x=g->bird_x;g->camera_y=g->bird_y;rules_input(g,KEY_A);}
    assert(g->phase==FOCUS);
    for(int i=0;i<2 && g->phase==FOCUS;i++){
        g->focus_pos=gold?rules_gold_start(g):rules_focus_start(g);
        rules_input(g,KEY_A);
    }
    assert(g->phase==HAPPY);
    while(g->phase==HAPPY)rules_tick(g,0);
    return 1;
}
static unsigned possible(const GameState *g,int gold) {
    unsigned mask=0;
    for(int i=0;i<9;i++){
        GameState a=*g;
        if(!snap(&a,i,gold))continue;
        for(int j=0;j<9;j++){
            GameState b=a;
            if(i!=j && snap(&b,j,gold))mask|=1u<<(i/3==j/3?i/3:3);
        }
    }
    return mask;
}
static unsigned total,fp,fn;
static void plans(GameState g,unsigned depth,unsigned route) {
    if(g.phase!=PLAY)return;
    if(g.region<3)g.tide_pass=1; /* player visits the post before opening plans */
    g.journal_return=PLAY;
    unsigned offer=plan_options(&g),actual=possible(&g,1);
    total++;
    if(offer&~actual) {
        if(fp<4)printf("PLAN extra m=%u t=%u path=%u location=%u seen=%u energy=%u pass=%u offer=%x gold=%x\n",g.region,g.time,route,g.location,g.seen,g.energy,g.tide_pass,offer,actual);
        fp++;
    }
    if(actual&~offer){
        if(fn<4)printf("PLAN missing m=%u t=%u path=%u energy=%u offer=%x gold=%x\n",g.region,g.time,route,g.energy,offer,actual);
        fn++;
    }
    if(depth>=4)return;
    for(unsigned s=0;s<9;s++){
        GameState a=g;
        if(snap(&a,s,1))plans(a,depth+1,route*10+s+1);
    }
}
static void shore(void) {
    GameState g;rules_init(&g);
    g.region=g.map_book=SEA_MAP;g.phase=NPC_DIALOG;g.reply=1;
    rules_input(&g,KEY_START);g.sea_spawn=800;
    for(unsigned i=0;i<2;i++){
        g.flock[i].species=35;g.flock[i].state=SEA_MARK;g.flock[i].size=0;
        g.flock[i].x=16*110;g.flock[i].y=80;g.flock[i].speed=20;
    }
    for(int t=0;t<24;t++){
        if(t==7)rules_input(&g,KEY_RIGHT);
        rules_tick(&g,0);
    }
    printf("DECK tie pan=%d ready=%d targetIndex=%u visible0=%d visible1=%d ",g.sea_pan,deck_ready(&g),g.deck_target-1,sea_bird_visible(&g,0),sea_bird_visible(&g,1));
    rules_input(&g,KEY_A);
    printf("logged=%u stamps=%u\n",g.sea_count,g.deck_stamps);
    rules_init(&g);g.region=g.map_book=SEA_MAP;g.phase=NPC_DIALOG;g.reply=1;rules_input(&g,KEY_START);
    g.sea_spawn=800;g.flock[0].species=35;g.flock[0].state=SEA_MARK;g.flock[0].x=16*110;g.flock[0].y=80;g.flock[0].speed=20;
    for(int t=0;t<24;t++)rules_tick(&g,0);
    int still=deck_ready(&g);
    rules_input(&g,KEY_RIGHT);int moved=deck_ready(&g);rules_input(&g,KEY_A);
    printf("DECK late_pan after24=%d afterOneTap=%d stamps=%u\n",still,moved,g.deck_stamps);
}
static void passive(void){
    unsigned ever=0,n=0,six=0;
    for(unsigned seed=0;seed<65536;seed++) {
        GameState g;rules_init(&g);g.phase=PLAY;g.trail_mode=1;g.habitat=1;g.random_state=seed;
        rules_input(&g,KEY_A);
        assert(!field_search_visible(&g));
        int met=0;
        for(unsigned t=1;t<=300;t++){
            rules_tick(&g,0);
            if(field_search_visible(&g)){met=1;break;}
        }
        ever+=met;
        while(g.encounter_ticks<300)rules_tick(&g,0);
        six+=field_search_visible(&g);n++;
    }
    printf("PASSIVE no camera in first 300 ticks ever=%u at300=%u seeds=%u\n",ever,six,n);
}
int main(void) {
    team_appointments();pose_range();shore();passive();
    for(unsigned m=0;m<12;m++)for(unsigned day=1;day<=3;day++){
        GameState g;rules_init(&g);g.map_book=g.region=m;g.phase=NPC_DIALOG;rules_input(&g,KEY_START);
        while(g.day<day)rules_input(&g,KEY_B);
        plans(g,0,0);
    }
    printf("RANGE plans paths=%u impossible=%u omitted_with_gold=%u\n",total,fp,fn);
}
