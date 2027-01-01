#define GAME_PREVIEW
#include "game.c"
#include <stdio.h>
#include <string.h>
int main(void) {
    static Color top[240*16],block[9][240*160];
    unsigned all=0,affected=0,bad=0,max=0;
    for(unsigned m=0;m<12;m++)for(unsigned h=0;h<3;h++){
        unsigned worst=0;
        for(unsigned offset=0;offset<8;offset++){
            rules_init(&game_state);game_state.map_book=game_state.region=m;game_state.phase=OVERWORLD;
            int found=0;
            unsigned dirs[]={KEY_LEFT,KEY_RIGHT,KEY_UP,KEY_DOWN};
            for(unsigned y=1;y<=5&&!found;y++)for(unsigned x=1;x<=13&&!found;x++){
                if(!world_walkable(m,x,y))continue;
                for(int k=0;k<4&&!found;k++) {
                    rules_init(&game_state);game_state.map_book=game_state.region=m;game_state.phase=OVERWORLD;
                    game_state.map_x=x;game_state.map_y=y;game_state.world_ticks=offset;
                    rules_input(&game_state,dirs[k]);
                    if(game_state.map_book==m && game_state.encounter==h+1 && game_state.flush_ticks==1800)found=1;
                }
            }
            if(!found)return 1;
            redraw();memcpy(top,preview_pixels,sizeof top);
            for(unsigned t=0;t<80;t++)if(rules_tick(&game_state,0))overworld_motion();
            unsigned count=0;for(unsigned j=0;j<240*16;j++)count+=preview_pixels[j]!=top[j];
            all++;
            if(count){affected++;if(worst<count)worst=count;if(max<count)max=count;}
        }
        if(worst){bad++;printf("m=%u h=%u peak=%u\n",m,h,worst);}
    }
    printf("positionswithdamage=%u/36 offsetswithdamage=%u/%u max=%u\n",bad,affected,all,max);
    unsigned collisions[9][9]={0};
    rules_init(&game_state);
    for(unsigned wing=0;wing<2;wing++)for(unsigned sz=0;sz<3;sz++){
        game_state.sea_clock=wing*6;
        for(int a=0;a<9;a++) {
            memset(preview_pixels,0,sizeof block[0]);
            sea_bird_draw(a+30,sz,120,80,0);
            memcpy(block[a],preview_pixels,sizeof block[0]);
            for(int b=0;b<a;b++)if(!memcmp(block[a],block[b],sizeof block[0]))collisions[a][b]++;
        }
    }
    for(int a=0;a<9;a++)for(int b=0;b<a;b++)if(collisions[a][b])printf("identical deck %d %d frames=%d/6\n",a+30,b+30,collisions[a][b]);
    int unavailable=0;
    for(unsigned m=0;m<12;m++)for(int b=0;b<2;b++){
        rules_init(&game_state);game_state.region=game_state.map_book=m;
        game_state.phase=NPC_DIALOG;
        rules_input(&game_state,KEY_A);rules_input(&game_state,KEY_A);
        if(b)rules_input(&game_state,KEY_RIGHT);
        for(int i=0;i<4;i++) rules_input(&game_state,KEY_A);
        if(game_state.phase!=PLAY||game_state.flock_ticks)return 2;
        unsigned id=selected_species();rules_input(&game_state,KEY_A);
        if(game_state.message==MSG_HIDDEN){unavailable++;printf("Guide dawn blocked m=%u reply=%d name=%s\n",m,b,birds[id].name);}
    }
    printf("guide blocked dawn %d/24\n",unavailable);
    int n=0,equal=0;
    for(int m=0;m<12;m++)for(int h=0;h<3;h++)for(int j=1;j<3;j++){
        rules_init(&game_state);game_state.region=m;game_state.habitat=h;game_state.selection=j;
        game_state.focus_stage=1;unsigned w=rules_focus_width(&game_state);
        game_state.focus_stage=2;unsigned b=rules_focus_width(&game_state);
        if(b==w)equal++;
        n++;
    }
    printf("same burst/follow window=%d/%d\n",equal,n);
}