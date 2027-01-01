#include <stdio.h>
#include <stddef.h>
#include "rules.h"
#include "gba.h"
int main(){
 printf("sizeof GameState %zu\n",sizeof(GameState));
 printf("off audio_off %zu sound_queue %zu atlas_high %zu phase %zu save_slots %zu\n",
  offsetof(GameState,audio_off),offsetof(GameState,sound_queue),offsetof(GameState,atlas_high),
  offsetof(GameState,phase),offsetof(GameState,save_slots));
 printf("sizeof Gba %zu\n",sizeof(Gba));
 return 0;}
