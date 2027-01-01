/* Probes run only in the supplemental ARM kernel. */
static void cam1(void){
    unsigned masks[39]={0},single=0;
    for(unsigned m=0;m<12;m++)for(unsigned s=0;s<9;s++)for(unsigned t=0;t<3;t++){
        GameState g;init(&g,m,t);setslot(&g,s);unsigned id=region_species(m,s);
        if(birds[id].cost==3&&birds[id].preferred!=t)continue;
        for(unsigned air=0;air<=1;air++){
            unsigned pose=air?3:field_activity(&g);
            g.phase=FOCUS;g.airborne=air;g.focus_pos=rules_gold_start(&g);
            field_record(&g,s);
            masks[id]|=1u<<pose;
            CHECK(g.prints[id][pose].points&&g.last_id==id+1);
            CHECK(g.first_context[id] && g.first_print.points);
            for(int j=0;j<5;j++)CHECK(((g.last_print.points>>(5*j))&31)<=20);
        }
    }
    for(unsigned i=0;i<39;i++){
        if(i>=30)masks[i]=8;
        CHECK(behavior_possible(i)==masks[i]);
        observed+=rules_count(masks[i]);single+=rules_count(masks[i])==1;
        for(unsigned p=0;p<4;p++){
            unsigned lead=behavior_where(i,p);
            CHECK(!!lead==!!(masks[i]&(1u<<p)));
            if(lead && i<30){
                unsigned v=lead-1,s=v&15,t=(v>>4)&3;
                CHECK(region_species(v>>8,s)==i);
                CHECK(p==3||species_activity(i,s/3,t)==p);
                CHECK(birds[i].cost!=3||t==birds[i].preferred);
            }
        }
    }
    CHECK(observed==74 && single==12 && behavior_possible(0)==15 && !behavior_possible(39));
}
static void cam2(void){
    static const unsigned limits[]={0,1,39,40,59,60,74,75,89,90,100};
    static const unsigned stars[]={0,1,1,2,2,3,3,4,4,5,5};
    for(unsigned k=0;k<11;k++){
        int a=limits[k];unsigned p=five_scores(a,a-20,a-40,a-60,a-80);
        CHECK(print_total(p)==limits[k] && print_stars(p)==stars[k]);
    }
    GameState g;init(&g,0,0);g.phase=FOCUS;g.active_pan=1;g.focus_pos=rules_gold_start(&g);
    PhotoPrint perfect=land_exposure(&g,0,FIELD_SING);
    CHECK(print_total(perfect.points)==100);
    for(int i=0;i<5;i++){
        GameState v=g;
        if(i==0)v.focus_pos-=3;
        if(i==1)v.bird_x=40;
        if(i==2){v.time=1;v.idle_ticks=0;}
        if(i==3)v.idle_ticks=48;
        if(i==4)v.active_pan=0;
        PhotoPrint p=land_exposure(&v,0,FIELD_SING);
        CHECK(((p.points>>(5*i))&31)<20);
        CHECK(print_total(p.points)<100);
        observed++;
    }
    for(unsigned miss=0;miss<3;miss++)for(unsigned j=0;j<61;j++){
        g.focus_pos=j;g.focus_misses=miss;
        PhotoPrint p=land_exposure(&g,0,FIELD_SING);CHECK(print_total(p.points)<=100);
        CHECK((p.points&31)<=20-5*miss);
    }
}
static void cam3(void){
    GameState g;init(&g,0,0);
    for(unsigned i=0;i<4;i++)remember_photo(&g,0,i,2,(PhotoPrint){0,five_scores(10+i,16,10,9,8),123+i});
    CHECK(g.behavior[0]==15 && g.record_count==4 && g.first_print.scene==123);
    g.phase=FIELD_BOOK;key(&g,KEY_START);key(&g,KEY_RIGHT);key(&g,KEY_A);
    CHECK(g.favorite==1 && g.pinned_print.scene==123);
    for(unsigned i=0;i<4;i++){
        PhotoPrint p=album_view(&g,0,i+1);CHECK(p.scene==123+i);
        remember_photo(&g,0,i,2,(PhotoPrint){0,p.points,789});CHECK(g.prints[0][i].scene==123+i);
        remember_photo(&g,0,i,1,(PhotoPrint){0,1,999});CHECK(g.prints[0][i].scene==123+i);
    }
    remember_photo(&g,0,0,3,(PhotoPrint){0,five_scores(20,20,20,20,20),888});
    CHECK(g.favorite==1 && g.pinned_print.scene==123 && g.first_print.scene==123);
    CHECK(persist(&g) && album_view(&g,0,PRINT_BEST).scene==888 && g.pinned_print.scene==123);
    CHECK(g.behavior[0]==15 && g.record_count==13 && !(g.improved&8));
    key(&g,KEY_B);CHECK(!g.photo_detail && g.phase==FIELD_BOOK);key(&g,KEY_A);CHECK(!g.favorite);
    observed=g.record_count;
}
static void cam4(void){
    GameState g;flock(&g,0);g.flock[0].x=16*120;
    unsigned base=print_total(sea_exposure(&g,0).points);
    for(int i=0;i<26;i++)deck_track(&g);
    unsigned wait=print_total(sea_exposure(&g,0).points);
    g.sea_pan=-6;deck_track(&g);CHECK(!g.track_steps);
    g.sea_pan=0;deck_track(&g);unsigned flick=print_total(sea_exposure(&g,0).points);
    g.sea_pan=6;g.flock[0].x+=96;deck_track(&g);
    unsigned follow=print_total(sea_exposure(&g,0).points);
    CHECK(base<wait && wait<flick && flick<follow && follow<=100);
    g.flock[1]=g.flock[0];deck_track(&g);CHECK(!g.track_steps && !g.track_ticks);
    g.flock[1].state=SEA_GONE;g.flock[0].x=16*300;deck_track(&g);CHECK(!g.track_slot);
    key(&g,KEY_A);CHECK(!g.record_count && !g.last_id);
    observed=follow;
}
static void cam5(void){
    GameState g;init(&g,0,0);
    g.phase=FOCUS;g.focus_pos=0;key(&g,KEY_A);key(&g,KEY_B);
    CHECK(g.phase==PLAY && !g.record_count && !g.last_id);
    g.phase=FRAMING;g.bird_x=170;g.camera_x=64;key(&g,KEY_A);key(&g,KEY_B);
    CHECK(!g.first_photo && !g.last_print.points);
    for(int i=0;i<39;i++){
        g.phase=FIELD_BOOK;g.photo_detail=1;g.photo_mode=0;g.album_cursor=i;
        key(&g,KEY_A);CHECK(!g.favorite);
        unsigned mask=0;
        for(int j=0;j<6;j++){
            key(&g,KEY_RIGHT);
            if(!g.photo_mode)break;
            CHECK(g.photo_mode<=4);mask|=1u<<(g.photo_mode-1);
        }
        CHECK(mask==behavior_possible(i) && !g.photo_mode);observed++;
        key(&g,KEY_B);CHECK(!g.photo_detail);
    }
}
