/* Packed prints. The low 14 metadata bits are the original journal format.
   A zero points word means there was no camera data in the old journal. */
unsigned behavior_where(unsigned id,unsigned pose) {
    if(id>=SPECIES_COUNT || pose>3)return 0;
    if(id>=30)return pose==FIELD_FLUTTER?1u+(SEA_MAP<<8):0;
    for(unsigned m=0;m<REGION_COUNT;m++)for(unsigned slot=0;slot<9;slot++){
        if(region_species(m,slot)!=id)continue;
        for(unsigned t=0;t<3;t++){
            if(birds[id].cost==3 && t!=birds[id].preferred)continue;
            if(pose==FIELD_FLUTTER || species_activity(id,slot/3,t)==pose)
                return 1+(m<<8)+(t<<4)+slot;
        }
    }
    return 0;
}
unsigned behavior_possible(unsigned id) {
    unsigned mask=0;
    for(unsigned i=0;i<4;i++)if(behavior_where(id,i))mask|=1u<<i;
    return mask;
}
unsigned print_total(unsigned points) {
    unsigned total=0;
    for(int i=0;i<5;i++,points>>=5)total+=points&31u;
    return total;
}
unsigned print_stars(unsigned points) {
    unsigned total=print_total(points);
    return !points?0:total>=90?5:total>=75?4:total>=60?3:total>=40?2:1;
}
int album_will_unpin(const volatile GameState *g,unsigned id,PhotoPrint p) {
    return g->favorite==id+1 && (!g->photo_detail || g->photo_mode==PRINT_PIN ||
             (g->pinned_print.meta==p.meta && g->pinned_print.points==p.points && g->pinned_print.scene==p.scene));
}
PhotoPrint album_view(const volatile GameState *g,unsigned id,unsigned mode) {
    PhotoPrint blank={0,0,0};
    if(id>=SPECIES_COUNT)return blank;
    if(mode==PRINT_FIRST)return g->first_photo==id+1?g->first_print:blank;
    if(mode==PRINT_LAST)return g->last_id==id+1?g->last_print:blank;
    if(mode==PRINT_PIN){
        if(g->favorite!=id+1)return blank;
        if(g->pinned_print.meta)return g->pinned_print;
        /* Imported favourite, before pinning had a separate negative. */
        mode=PRINT_BEST;
    }
    unsigned pose=(g->photo[id]>>2)&3;
    if(mode>=1 && mode<=4)pose=mode-1;
    PhotoPrint p=g->prints[id][pose];
    if(!p.meta && pose==((g->photo[id]>>2)&3))p.meta=g->photo[id];
    return p;
}
static int photo_abs(int n){return n<0?-n:n;}
static unsigned grade(int n){return (unsigned)bounded(n,0,20);}
static unsigned five_scores(int focus,int composition,int timing,int behavior,int tracking) {
    return grade(focus)|(grade(composition)<<5)|(grade(timing)<<10)|
           (grade(behavior)<<15)|(grade(tracking)<<20);
}
/* Frozen anchor x/y, habitat, filter, beat, mirror, in-flight, weather on. */
static PhotoPrint land_exposure(const volatile GameState *g,unsigned id,unsigned pose){
    int x=g->bird_x-g->camera_x, y=g->bird_y-g->camera_y;
    int bx=g->airborne?g->bird_x:120+x,by=g->airborne?g->bird_y:56+y;
    int d=(int)g->focus_pos-(int)rules_gold_start(g);
    int error=d<0?-d:d>1?d-1:0;
    int misses=(int)g->focus_misses;
    unsigned beat=g->airborne?((g->flight_ticks/16)&1u):field_activity_beat(g);
    int moment=pose==FIELD_FORAGE?(beat==2 || beat==5):pose==FIELD_SING?(beat&3)!=3:
               pose==FIELD_REST?beat>1:!(beat&1);
    int frame=20-(photo_abs(bx-120)+2*photo_abs(by-54))/5;
    if(g->airborne)frame-=(photo_abs(x)+photo_abs(y))/6;
    int timing=(birds[id].preferred==g->time?20:14)-misses*3;
    if(g->focus_stage==1 && g->follow_left<12)timing-=4;
    int track=g->airborne?10+(int)g->tracking*2:12;
    if(g->active_pan)track+=g->trail_mode?8:5;
    if(!g->airborne && photo_abs(x)+photo_abs(y)<=10)track+=3;
    PhotoPrint p={0,five_scores(20-2*error-5*misses,frame,timing,
                      (moment?20:13)-(frame<6?5:0),track-3*misses),
        ((unsigned)bx&255u)|(((unsigned)by&255u)<<8)|(g->habitat<<16)|(g->filter<<18)|
        (beat<<21)|((unsigned)(g->airborne && g->flight_dx<0)<<24)|(g->airborne<<25)|(g->trail_mode<<26)};
    return p;
}
static PhotoPrint sea_exposure(const volatile GameState *g,unsigned i) {
    int x=sea_project_x(g,g->flock[i].x>>4)-SEA_CENTER_X-g->sea_pan;
    int y=sea_project_y(g,g->flock[i].y)-SEA_CENTER_Y;
    int radius=sea_radius(g),d=x*x+y*y;
    int scale=sea_sprite_scale(g,g->flock[i].size);
    int full=d<=(radius-7*scale)*(radius-7*scale);
    int timing=20-photo_abs(x)/2;
    int tracking=g->track_slot==i+1?(int)(g->track_ticks/2+g->track_steps*4):0;
    /* A sea plate lives outside PhotoPrint. Identical ratings, pan and flock
       index need not mean identical pixels. Tag each exposure using unused
       bits 13..31. Zero denotes legacy data. Avoid a collision even after
       wrap with any plate still selectable for this species. */
    unsigned species=g->flock[i].species;
    unsigned tag=g->record_count&0x7ffffu;
    do {
        tag=tag==0x7ffffu?1u:tag+1;
    } while(tag==(g->pinned_print.scene>>13) || tag==(g->first_print.scene>>13) ||
            tag==(g->last_print.scene>>13) || tag==(g->prints[species][FIELD_FLUTTER].scene>>13));
    PhotoPrint p={0,five_scores((full?14:7)+scale*2,20-d/80,timing,
                  (full?16:7)+((g->sea_clock/6)&1?0:4),tracking),
                  (unsigned)(SEA_CENTER_X+g->sea_pan)|(g->scope<<8)|(g->sea_route<<9)|(i<<10)|(tag<<13)};
    return p;
}
static void remember_photo(volatile GameState *g,unsigned id,unsigned pose,unsigned rating,PhotoPrint p) {
    unsigned t=g->region==SEA_MAP?g->sea_day-1:g->time;
    p.meta=rating|(pose<<2)|(t<<4)|(g->region<<6)|(g->season<<10)|(g->weather<<12);
    unsigned total=print_total(p.points);
    unsigned best=print_total(album_view(g,id,0).points);
    unsigned overall=g->best_photo?print_total(album_view(g,g->best_photo-1,0).points):0;
    g->improved=0;
    if(!g->first_photo){g->first_photo=id+1;g->first_print=p;g->improved|=4;}
    if(!g->origin[id]){g->origin[id]=g->region+1;g->first_context[id]=p.meta;}
    if(!(g->behavior[id]&(1u<<pose)))g->improved|=8;
    g->behavior[id]|=1u<<pose;
    g->record_count++;
    g->last_print=p;g->last_id=id+1;
    if(total>print_total(g->prints[id][pose].points)){
        g->prints[id][pose]=p;g->improved|=1;
    }
    if(total>best || !g->photo[id]){g->photo[id]=p.meta;g->improved|=2;}
    if(total>overall || !g->best_photo){g->best_rating=rating;g->best_photo=id+1;}
}
/* Count a pan only when it moves in the direction of the tracked bird.
   A last-tick flick cannot stand in for following an individual. */
static void photo_sea_tick(volatile GameState *g,unsigned target){
    if(!target || g->track_slot!=target){
        g->track_slot=target;g->track_steps=g->track_ticks=0;
    }else{
        if(g->track_ticks<24)g->track_ticks++;
        int dx=g->sea_pan-g->track_pan;
        int speed=(int)g->flock[target-1].speed;
        if(dx && g->track_steps<4 && ((dx>0)==(speed>0)))g->track_steps++;
    }
    g->track_pan=g->sea_pan;
}
static int photo_input(volatile GameState *g,unsigned keys){
    unsigned id=g->album_cursor;
    if(g->photo_detail){
        if((keys&KEY_SELECT) && g->last_id){g->album_cursor=g->last_id-1;g->photo_mode=PRINT_LAST;return 1;}
        if(keys&(KEY_B|KEY_START)){g->photo_detail=0;g->photo_mode=0;return 1;}
        if(keys&(KEY_LEFT|KEY_RIGHT)){
            unsigned mask=behavior_possible(id);
            for(unsigned k=0;k<8;k++){
                unsigned m=(g->photo_mode+(keys&KEY_LEFT?7:1))&7;
                g->photo_mode=m;
                if(!m || (m<=4?(mask&(1u<<(m-1))):album_view(g,id,m).meta))break;
            }
            return 1;
        }
        if(!(keys&KEY_A))return 0;
    }else if(keys&KEY_SELECT){
        g->catalogue^=1;
        if(!g->catalogue && !g->photo[id] && g->first_photo)g->album_cursor=g->first_photo-1;
        return 1;
    }
    else if(keys&KEY_START){g->photo_detail=1;g->photo_mode=0;return 1;}
    if(keys&KEY_A){
        PhotoPrint p=album_view(g,id,g->photo_mode);
        if(!p.meta)return 0;
        int same=album_will_unpin(g,id,p);
        if(same){
            g->favorite=0;g->pinned_print=(PhotoPrint){0,0,0};
            if(g->photo_mode==PRINT_PIN)g->photo_mode=0;
        }else{g->favorite=id+1;g->pinned_print=p;}
        return 1;
    }
    return 0;
}
