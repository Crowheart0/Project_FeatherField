#define extra_tests old_tests
#include "guest.c"
#undef extra_tests
static void value(const char *name,unsigned x){
 uart_puts("OBS ");uart_puts(name);uart_puts("=");uart_num(x);uart_puts("\n");
}
static void walk(void){
 GameState a,b; unsigned steps[]={KEY_LEFT,KEY_RIGHT,KEY_UP,KEY_DOWN};
 for(unsigned m=0;m<12;m++){
  init(&a,m,0);map_arrival(&a,m);a.phase=OVERWORLD;
  for(unsigned n=0;n<4;n++){
   GameState x=a;b=a;b.start_habitat=1;key(&x,steps[n]);key(&b,steps[n]);
   if(x.phase==OVERWORLD&&x.map_book==m&&(x.map_x!=a.map_x||x.map_y!=a.map_y)&&(x.sound_event&255)==FX_STEP){
    CHECK(x.map_x==b.map_x&&x.map_y==b.map_y);
    if((b.sound_event&255)==FX_WATER)observed++;
   }
  }
 }
 CHECK(!observed);value("changed_footsteps",observed);
}
static void assist(void){
 GameState g;init(&g,0,0);
 for(unsigned s=0;s<9;s++){
  init(&g,0,birds[region_species(0,s)].preferred);g.assist=1;g.tide_pass=1;
  g.hide_found=1;g.hide_pass=1;g.location=((s/3)+1)%3;unsigned energy=g.energy;
  if(shot(&g,s,1,0)){CHECK(energy==g.energy);CHECK(g.hide_pass==1);if(!g.tide_pass)observed++;}
 }
 CHECK(!observed);value("spent_tide_on_free_shot",observed);
}
static void sail(void){
 GameState g;rules_init(&g);g.phase=NPC_DIALOG;g.map_book=g.region=SEA_MAP;
 g.outer_runs=2;g.guide_step=5;g.reply=1;key(&g,KEY_SELECT);
 unsigned target=g.seabird_goal;value("requested",target);CHECK(target>=30 && target<39 && !rules_atlas_has(&g,target));
 key(&g,KEY_START);CHECK(g.phase==SEAWATCH);ticks(&g,25);CHECK(g.flock[0].species==target&&g.goal_passed);
 g.flock[0].x=SEA_CENTER_X*16;g.flock[0].y=SEA_CENTER_Y;key(&g,KEY_A);CHECK(rules_atlas_has(&g,target));
 key(&g,KEY_B);key(&g,KEY_B);key(&g,KEY_B);CHECK(g.phase==RESULTS);
 key(&g,KEY_START);CHECK(g.phase==SEAWATCH);value("next_goal",g.seabird_goal);ticks(&g,25);
 value("next_first_bird",g.flock[0].species);value("goal_used_again",g.goal_passed);
 CHECK(!g.goal_passed && !g.seabird_goal);observed=1;
}
static void lens(void){
 GameState g;int entered=0,exited=0;
 for(unsigned y=44;y<=95;y++){
  rules_init(&g);g.region=SEA_MAP;start_trip(&g);g.sea_spawn=400;
  g.flock[0].state=SEA_MARK;g.flock[0].y=y;g.flock[0].species=37;g.flock[0].size=2;g.flock[0].speed=48;
  for(int x=-30;x<270;x+=3){
   g.sea_clock=80;g.flock[0].x=x*16;g.flock[0].state=SEA_MARK;
   unsigned before=sea_target(&g,0,0);
   int redrawn=rules_tick(&g,0);redrawn|=rules_tick(&g,0);
   CHECK(redrawn || before==sea_target(&g,0,0));
   if(before!=sea_target(&g,0,0)){
    GameState h=g;key(&h,KEY_A);
    if(before){CHECK(!h.record_count);exited++;}else {CHECK(h.record_count);entered++;}
   }
   observed++;
  }
 }
 CHECK(entered==52&&exited==52);value("entries_refreshed",entered);value("exits_refreshed",exited);
}
static void plates(void){
 GameState g;rules_init(&g);g.phase=SEAWATCH;g.region=SEA_MAP;g.sea_day=1;g.sea_clock=475;
 for(unsigned i=0;i<SEA_FLOCK;i++)g.flock[i].state=SEA_GONE;
 PhotoPrint p={0,0,0};
 for(unsigned i=0;i<2;i++){
    g.phase=SEAWATCH;g.flock[0].state=SEA_MARK;g.flock[0].x=16*(i?150:90);g.flock[0].y=80;
    g.flock[0].species=37;g.flock[0].size=2;
    key(&g,KEY_A);CHECK(g.record_count==i+1);
    g.phase=FIELD_BOOK;g.book_page=0;g.photo_detail=1;g.photo_mode=PRINT_LAST;g.album_cursor=37;
    if(i){
      CHECK(p.meta==g.last_print.meta&&p.points==g.last_print.points);
      CHECK((p.scene&8191)==(g.last_print.scene&8191)&&p.scene!=g.last_print.scene);
    }
    key(&g,KEY_A);
    CHECK(g.favorite==38 && g.pinned_print.scene==g.last_print.scene);
    p=g.pinned_print;observed++;
 }
 CHECK(persist(&g));CHECK(g.favorite==38&&g.pinned_print.scene==p.scene);
 key(&g,KEY_A);CHECK(g.favorite==0);
 g.record_count=0x7ffff;g.flock[0].state=SEA_MARK;
 PhotoPrint wrap=sea_exposure(&g,0);
 CHECK((wrap.scene>>13)>0&&wrap.scene!=p.scene&&wrap.scene!=g.first_print.scene);
}
void extra_tests(void){run_extra("PLATES",plates);run_extra("WALK",walk);run_extra("ASSIST",assist);run_extra("SAIL",sail);run_extra("LENS",lens);}
