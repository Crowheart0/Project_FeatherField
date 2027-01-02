/* Included only by the ARM kernel after checked_record().  Legacy save
 * headers do not name a trustworthy ROM address. Read data, never code.
 * v2: 8-byte header, 112-byte VM prefix, then the GameState at byte 120.
 * The old slot is smaller than the VM. The bounded prefix used here fits
 * entirely before the overlap and is never written by the importer. */
enum { LEGACY_BASE=0x00e00000u, LEGACY_STRIDE=0x70000u };
/* All known v3 journals end their shared 171-word prefix at atlas_high.
   ROM 634957c9 (SHA-256 9e850e2d24cf19c8ae266bd0aabc4c4b3299235a27240ab40894fa0be9745b1c)
   appended three transient trip words. Never copy them or newer fields. */
typedef char v3_prefix_fixed[offsetof(GameState,restart_return)==171*4 ? 1 : -1];
/* 53d805fd introduced the album and crew selection. This prefix ends
   before the new controls. Never resume the old VM or import UI state. */
typedef char album_prefix_fixed[offsetof(GameState,quit_after_save)==355*4 ? 1 : -1];
#include "photo_journal.h"
static int import_sane(const GameState *s) {
    if(s->magic!=0x46454154u || s->phase!=PAUSE || s->region>SEA_MAP ||
       s->map_book>SEA_MAP || s->unlocked>=REGION_COUNT ||
       s->day<1 || s->day>3 || s->time!=s->day-1 || s->energy>DAY_ENERGY ||
       s->habitat>2 || s->selection>2 || s->seen>511 ||
       s->cleared_mask>8191 || s->badges>=(1u<<BADGE_COUNT) ||
       (s->boss_mask&~0x924u) || s->atlas_high>127 ||
       s->reward_flags>LAND_MASK || (s->reward_flags & ~s->cleared_mask) ||
       (s->crew&~s->reward_flags) || s->gender>1 || s->hair>2 || s->hat>2 ||
       s->shirt>4 || s->pants>3 || s->pin>4 || s->filter>4 ||
       s->about_gift>1 || s->sea_gift>1 || s->tutorial_seen>1)return 0;
    for(unsigned m=0;m<=SEA_MAP;m++)if(s->region_seen[m]>511)return 0;
    return 1;
}
static void read_prefix(GameState *s,const uint8_t *bytes,unsigned n) {
    for(unsigned i=0;i<n;i++)((uint8_t *)s)[i]=bytes[i];
}
/* Return an import kind only for recognised layouts and sane progress.
 * For an old v3 ROM the VM checksum must still be valid. */
static unsigned journal_record(unsigned slot, GameState *old,const SaveRecord *r) {
    if(slot>=SAVE_SLOTS)return SLOT_DAMAGED;
    rules_init(old);
    if(r->magic || r->version || r->bytes || r->rom_hash || r->checksum) {
        if(r->magic!=SAVE_MAGIC)return SLOT_DAMAGED;
        if(r->version!=SAVE_VERSION)return SLOT_FOREIGN;
        if(r->bytes!=sizeof(Gba) || r->image.rom ||
           fingerprint(&r->image,sizeof(Gba))!=r->checksum)return SLOT_DAMAGED;
        /* Earlier album layouts share these persistent words. */
        int camera=photo_cartridge(r->rom_hash);
        int album=camera || r->rom_hash==0x53d805fdu || r->rom_hash==0xb5d800e8u || r->rom_hash==0x78cc0609u;
        if((!album && r->rom_hash!=0x66d67f18u && r->rom_hash!=0x966502b7u && r->rom_hash!=0x634957c9u) ||
           r->image.rom_size!=0x80000u)return SLOT_FOREIGN;
        int stories=story_cartridge(r->rom_hash);
        read_prefix(old,r->image.ewram,stories?3584u:camera?offsetof(GameState,request_on):album?offsetof(GameState,quit_after_save):offsetof(GameState,restart_return));
        if(stories && !story_journal_ok(old))return SLOT_DAMAGED;
        if(album) {
            if(old->favorite>39 || old->first_photo>39 || old->best_photo>39 ||
               old->best_rating>3 || old->reminder>9 || old->reminder_map>=REGION_COUNT ||
               old->trail_mode>1 || old->trail_marks>LAND_MASK)return SLOT_DAMAGED;
            for(unsigned i=0;i<39;i++) {
                unsigned p=old->photo[i];
                if(old->origin[i]>13 || old->behavior[i]>15 || p>>14 ||
                   ((p>>4)&3)>2 || ((p>>6)&15)>SEA_MAP || (p && !(p&3)))return SLOT_DAMAGED;
            }
        }
        if(camera && !photo_journal_ok(old,exposure_cartridge(r->rom_hash)))return SLOT_DAMAGED;
        return import_sane(old)?SLOT_PREVIOUS:SLOT_DAMAGED;
    }
    const uint32_t *base=(const uint32_t *)(uintptr_t)(LEGACY_BASE+slot*LEGACY_STRIDE);
    if(!base[0] && !base[1])return SLOT_EMPTY;
    if(base[0]!=SAVE_MAGIC)return SLOT_DAMAGED;
    if(base[1]!=2)return SLOT_FOREIGN;
    if(base[24]!=0x80000u)return SLOT_DAMAGED;
    const uint32_t *v=base+30;
    if(v[93]==3 && v[94]==(256u|slot)) {
        /* Early v2 predates banner and sound controls. Its old species IDs
           6, 8, 22, 25 and 33 were subsequently assigned to different birds. */
        read_prefix(old,(const uint8_t *)v,67*4);
        old->atlas_seen&=~((1u<<6)|(1u<<8)|(1u<<22)|(1u<<25));
        old->region_seen[SEA_MAP]&=~(1u<<5);
        old->gender=v[74];old->hair=v[75];old->hat=v[76];old->shirt=v[77];old->pants=v[78];
        old->guide_seen=v[83];old->tutorial_seen=v[84];old->reward_flags=v[87];
        old->filter=v[88];old->pin=v[89];old->crew=v[100];
    } else if(v[98]==3 && v[99]==(256u|slot)) {
        read_prefix(old,(const uint8_t *)v,offsetof(GameState,render_busy));
    } else return SLOT_DAMAGED;
    return import_sane(old)?SLOT_V2:SLOT_DAMAGED;
}
static unsigned journal_source(unsigned slot,GameState *old) {
    if(slot>=SAVE_SLOTS)return SLOT_DAMAGED;
    return journal_record(slot,old,&persistent[slot].record);
}
int save_import_journal(unsigned slot,Gba *vm) {
    GameState old,next;
    unsigned kind=journal_source(slot,&old);
    if(kind!=SLOT_V2 && kind!=SLOT_PREVIOUS)return 0;
    rules_init(&next);
    next.phase=PAUSE;next.menu_screen=4;next.pause_return=OVERWORLD;
    next.cleared_mask=old.cleared_mask;next.boss_mask=old.boss_mask;
    while(next.unlocked+1<REGION_COUNT && (next.cleared_mask&(1u<<next.unlocked)))next.unlocked++;
    unsigned map=old.map_book;
    if(map>next.unlocked)map=next.unlocked;
    next.map_book=next.region=map;
    next.map_x=world_spawn_x(map);next.map_y=world_spawn_y(map);
    next.atlas_seen=old.atlas_seen;next.atlas_high=old.atlas_high;
    for(unsigned m=0;m<=SEA_MAP;m++)for(unsigned j=0;j<9;j++) {
        if(!(old.region_seen[m]&(1u<<j)))continue;
        unsigned id=region_species(m,j);
        if(m==SEA_MAP && kind==SLOT_V2) {
            if(id<32)next.atlas_seen|=1u<<id;
            else next.atlas_high|=1u<<(id-32);
        }
        if(rules_atlas_has(&next,id))next.region_seen[m]|=1u<<j;
    }
    next.badges=old.badges;next.flight_count=old.flight_count;next.clean_count=old.clean_count;
    next.gender=old.gender;next.hair=old.hair;next.hat=old.hat;next.pants=old.pants;
    next.reward_flags=old.reward_flags;next.crew=old.crew;
    next.bonus_track=old.reward_flags&((1u<<6)|(1u<<11));
    next.shirt=old.shirt==4 && !(old.reward_flags&16u)?0:old.shirt;
    static const unsigned pins[]={0,0,3,7,9},filters[]={0,2,5,8,10};
    if(old.pin && (old.reward_flags&(1u<<pins[old.pin])))next.pin=old.pin;
    if(old.filter && (old.reward_flags&(1u<<filters[old.filter])))next.filter=old.filter;
    next.sea_gift=old.sea_gift;next.about_gift=old.about_gift;
    next.guide_seen=old.guide_seen&LAND_MASK;next.tutorial_seen=old.tutorial_seen;
    for(unsigned m=0;m<REGION_COUNT;m++) {
        /* Known conversations and gifts are durable evidence. A booked
           meeting can only come from a recorded on-site achievement. */
        next.friends[m]=(old.friends[m]&7u)|((next.guide_seen>>m)&1u)|(((next.reward_flags>>m)&1u)<<1);
        next.visits[m]=old.visits[m];
    }
    if(rules_count(old.squad&next.crew)==SEA_CREW)next.squad=old.squad&next.crew;
    for(unsigned i=0;i<39;i++) {
        next.behavior[i]=old.behavior[i];next.origin[i]=old.origin[i];next.photo[i]=old.photo[i];
    }
    for(unsigned j=0;j<4;j++)next.seasonal[j]=old.seasonal[j]&LAND_MASK;
    next.record_count=old.record_count;next.favorite=old.favorite;
    if(old.favorite)next.pinned_print.meta=old.photo[old.favorite-1];
    next.first_photo=old.first_photo;next.best_photo=old.best_photo;next.best_rating=old.best_rating;
    next.trail_marks=old.trail_marks;next.trail_mode=old.trail_mode;next.outer_runs=old.outer_runs;
    next.reminder=old.reminder;next.reminder_map=old.reminder_map;
    next.finale_played=!!(next.cleared_mask&(1u<<11));
    /* Only after every validation succeeded. Restore exactly the 12 plate
       buffers. Importing a pre-camera journal must also discard stale pixels. */
    const SaveRecord *r=&persistent[slot].record;
    int camera=kind==SLOT_PREVIOUS && photo_cartridge(r->rom_hash);
    if(camera)import_photo_fields(&next,&old);
    unsigned plates=PHOTO_SOURCE_OFFSET;
    if(camera && story_cartridge(r->rom_hash)) {
        plates=STORIES_PLATES;
        next.request_on=old.request_on;next.request_alt=old.request_alt;
        next.request_ready=old.request_ready;next.request_done=old.request_done;
        next.hide_found=old.hide_found;
        /* This is a new visit, not a resumed VM. The first survey grants
           the local pass, and old single-trip appointments have expired. */
        next.reminder=next.reminder_map=0;
    }
    for(unsigned i=0;i<PHOTO_BANK_BYTES;i++)
        vm->ewram[PHOTO_DEST_OFFSET+i]=camera?r->image.ewram[plates+i]:0;
    /* Preserve the live cartridge's render and keyboard handshake. */
    next.render_seq=saved_field(vm,offsetof(GameState,render_seq));
    next.render_busy=saved_field(vm,offsetof(GameState,render_busy));
    next.input_count=saved_field(vm,offsetof(GameState,input_count));
    next.host_clock=saved_field(vm,offsetof(GameState,host_clock));
    next.audio_off=saved_field(vm,offsetof(GameState,audio_off));
    for(unsigned i=0;i<sizeof next;i++)vm->ewram[i]=((const uint8_t *)&next)[i];
    return 1;
}
