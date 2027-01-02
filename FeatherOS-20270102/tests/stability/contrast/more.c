/* Included after game.c by the native-only verification harness.
   The cases vary rendering branches. Some are synthetic states, not playthroughs. */
static void render_group(const char *key, unsigned index, unsigned phase) {
    game_state.phase=phase;
    page(key,index);
    redraw();
}
int main(void){
    volatile GameState *g=&game_state;
    for(unsigned n=0;n<2;n++){
        rules_init(g);
        if(n){
            g->atlas_seen=~0u; g->atlas_high=127;
            g->badges=(1u<<18)-1;
            g->reward_flags=LAND_MASK;
            g->about_gift=g->sea_gift=1;
        }
        for(unsigned j=0;j<7;j++){
            g->atlas_page=j; render_group("atlas",n*7+j,JOURNAL);
        }
        for(unsigned j=0;j<5;j++){
            g->badge_page=j; render_group("badge",n*5+j,ACHIEVEMENTS);
        }
        for(unsigned j=0;j<wardrobe_rows();j++){
            g->wardrobe_row=j; render_group("wardrobe",n*10+j,WARDROBE);
        }
        for(unsigned mask=0;mask<4;mask++)for(unsigned j=0;j<8;j++){
            g->pause_return=n?PLAY:TITLE;
            g->menu_screen=0;g->menu_row=j;g->audio_off=mask;
            render_group("paused",n*32+mask*8+j,PAUSE);
        }
    }
    rules_init(g);
    g->pause_return=PLAY;
    for(unsigned n=0;n<3;n++){
        unsigned v[3][4]={{SLOT_EMPTY,SLOT_PREVIOUS,SLOT_DAMAGED,SLOT_FOREIGN},
                          {SLOT_V2,0x80000000u,0x80000000u|(11u<<8)|(3u<<16)|(2047u<<20)|9u,
                           0x80000000u|(12u<<8)|(3u<<16)|(11u<<20)|4u},
                          {0x80000000u|(12u<<8),0x80000000u|(12u<<8)|(15u<<16),SLOT_DAMAGED,SLOT_EMPTY}};
        for(unsigned i=0;i<4;i++)g->save_slots[i]=v[n][i];
        for(unsigned k=0;k<3;k++)for(unsigned j=0;j<4;j++){
            g->menu_screen=k==2?MENU_REPLACE:k+1;
            g->menu_row=j;g->save_result=n==2;
            g->quit_after_save=n==1;
            render_group(k==2?"replace":k?"load":"save",n*4+j,PAUSE);
        }
    }
    for(unsigned k=MENU_IMPORT;k<=MENU_QUIT;k++){
        if(k==MENU_REPLACE)continue;
        g->menu_screen=k;render_group("importquit",k,PAUSE);
    }
    g->menu_screen=0;g->save_result=1;render_group("fail",0,PAUSE);
    render_group("restart",0,RESTART_CONFIRM);
    rules_init(g);
    for(unsigned m=0;m<12;m++){
        g->map_book=g->region=m;g->map_x=world_spawn_x(m);g->map_y=world_spawn_y(m);
        g->unlocked=m;
        g->cleared_mask=(1u<<m)-1;
        for(unsigned k=0;k<13;k++){
            g->route_cursor=k;
            render_group("routes",m*13+k,ROUTES);
        }
    }
    render_group("wharf",0,WHARF_CONFIRM);
    rules_init(g);
    for(unsigned n=0;n<=12;n++){
        g->crew=(1u<<n)-1;
        for(unsigned j=0;j<(n?(n+3)/4:1);j++){
            g->crew_cursor=j*4;render_group("port",n*3+j,SEA_PORT);
        }
    }
    g->crew=0;g->assist=1;render_group("port",39,SEA_PORT);
    for(unsigned m=0;m<14;m++){
        rules_init(g);g->region=m<12?m:0;
        g->reward_return=m<12?0:m-11;g->focus_ticks=REWARD_TICKS;
        render_group("reward",m,REWARD_ANIM);
    }
    for(unsigned m=0;m<12;m++){
        rules_init(g);
        g->region=g->map_book=g->trip_region=m;
        g->bird_x=g->camera_x=120;g->bird_y=g->camera_y=56;
        g->visits[m]=3;g->day=2;g->time=1;
        render_group("visited",m,FINALE);
        g->book_page=3;g->book_region=m;
        for(unsigned k=0;k<3;k++){
            g->challenge_slot=k;
            render_group("daily",3*m+k,FIELD_BOOK);
        }
        for(unsigned j=0;j<2;j++){
            unsigned n=2*m+j,s=bond_target(m,j);
            g->habitat=s/3;g->selection=s%3;
            g->trail_mode=j;
            g->encounter_ticks=50*j;
            g->focus_stage=j;g->focus_misses=0;
            g->message=MSG_READY;
            render_group("search",n,PAN);
            render_group("sharp",n,FOCUS);
            g->message=MSG_STAMP;
            g->improved=2u<<(2*j);
            g->energy_earned=j?1+m%2:0;
            g->request_alt=g->request_ready=j?1u<<m:0;
            g->photo_flags=n&7;g->earned_badges=1u<<(n%18);
            g->last_print.points=0x14a5294;
            render_group("happy",n,HAPPY);
        }
    }
    rules_init(g);g->region=SEA_MAP;g->sea_day=1;
    for(unsigned i=0;i<SEA_FLOCK;i++)g->flock[i].state=SEA_GONE;
    for(unsigned j=0;j<2;j++){
        g->sea_route=j;
        for(unsigned t=0;t<3;t++){
            g->sea_event=t?2+t:0;g->sea_event_clock=t?80:0;
            render_group("sea",3*j+t,SEAWATCH);
        }
    }
    printf("pages=%d text_issues=%d\n",pages,bad);
    return bad!=0;
}
