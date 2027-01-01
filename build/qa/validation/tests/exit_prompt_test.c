#include <stdio.h>
#include "../src/game/rules.h"
#define CHECK(x) do {if(!(x)){fprintf(stderr,"FAIL %u: %s\n",__LINE__,#x);return 1;}}while(0)
int main(void){
 GameState g;rules_init(&g);
 g.phase=OVERWORLD;g.map_book=g.region=11;g.cleared_mask=1u<<11;g.finale_played=1;
 g.map_x=world_exit_x(11)-1;g.map_y=world_exit_y(11);
 rules_input(&g,KEY_RIGHT);CHECK(g.phase==21 && g.region==11);
 rules_input(&g,KEY_B);CHECK(g.phase==OVERWORLD && g.region==11);
 rules_input(&g,KEY_A);CHECK(g.phase==21);
 rules_input(&g,KEY_A);CHECK(g.phase==SEA_PORT && g.region==0 && g.map_book==0);
 CHECK(g.map_x==world_dock_x(0) && g.map_y==world_dock_y(0));
 rules_input(&g,KEY_B);CHECK(g.phase==OVERWORLD && g.region==0);
 g.region=g.map_book=11;g.phase=FINALE;g.finale_ticks=1;
 rules_tick(&g,0);CHECK(g.phase==OVERWORLD && g.region==11 && g.finale_ticks==0);
 puts("PASS: Liaoning boat prompts before travel; celebration stays on shore");return 0;
}