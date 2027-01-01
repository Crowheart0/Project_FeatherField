#include <stdio.h>
#include "rules.h"
int main(void){
 GameState g;rules_init(&g);g.phase=PLAY;
 rules_input(&g,KEY_R);g.save_request=0;rules_tick(&g,0);
 rules_input(&g,KEY_DOWN);rules_input(&g,KEY_DOWN);rules_input(&g,KEY_A);
 g.save_request=0;rules_tick(&g,0);rules_input(&g,KEY_A);
 g.save_result=1;g.save_request=0;rules_tick(&g,0);
 printf("after failed load: screen=%u error=%u\n",g.menu_screen,g.save_result);
 rules_input(&g,KEY_B);
 printf("after B: screen=%u error=%u\n",g.menu_screen,g.save_result);
 return g.save_result!=0;
}