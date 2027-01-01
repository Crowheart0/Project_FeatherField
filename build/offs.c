#include <stdio.h>
#include <stddef.h>
#include "rules.h"
int main(){
#define P(x) printf("%s=%zu\n", #x, offsetof(GameState,x)/4);
printf("sizeof GameState=%zu words=%zu\n",sizeof(GameState),sizeof(GameState)/4);
P(phase) P(region) P(unlocked) P(map_x) P(map_y) P(atlas_seen) P(cleared_mask) P(map_book) P(route_cursor) P(badges) P(boss_mask) P(assist) P(tide_pass) P(world_ticks) P(flush_ticks) P(wild_slot) P(encounter) P(wardrobe_row) P(gender) P(hair) P(hat) P(shirt) P(pants) P(audio_off) P(reward_flags) P(pause_return) P(menu_row) P(menu_screen) P(save_request) P(save_result) P(crew) P(sea_day) P(sea_clock) P(sea_route) P(about_gift) P(bonus_track) P(productive_legs) P(crew_cursor) P(squad_draft) P(squad) P(seen) P(score) P(time) P(day) P(energy) P(habitat) P(selection) P(location) P(alert) P(trip_region) P(region_seen) ;
#define S(x) printf("sz %s=%zu\n",#x,sizeof(((GameState*)0)->x));
return 0;}
