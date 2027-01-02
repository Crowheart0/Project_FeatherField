/* Only for the seven verified 512 KiB photography cartridges. Source offsets
   are derived from their archived ELF symbols, destination from this build.
   No guest addresses, execution state, frame cache or input queues are restored. */
#include "photo_layout.h"
enum { PHOTO_SOURCE_OFFSET=0x17f48u, PHOTO_BANK_BYTES=12u*48u*48u*2u };
/* Field Stories b32dfbc6...dd2ec5f3 appended nine words. Its ELF, not
   sizeof(GameState), determines the archived photo bank address. */
/* Course final db4570b8...9f7989a9 uses the same 3584-byte state and
   0x17f64 plate offset. It also retains the 7147ba35 exposure IDs. */
enum { STORIES_ROM=0x135fe0e8u, STABILITY_ROM=0xf3e3fcacu,
       COURSE_ROM=0x03e46b40u, STORIES_PLATES=0x17f64u };
static int exposure_cartridge(uint32_t hash) {
    return hash==STABILITY_ROM || hash==COURSE_ROM;
}
static int story_cartridge(uint32_t hash) {
    return hash==STORIES_ROM || exposure_cartridge(hash);
}
typedef char journal_photo_vm_layout[sizeof(Gba)==0x78470 &&
    offsetof(Gba,ewram)==112 && offsetof(GameState,request_on)==3548 && sizeof(GameState)==3584 && sizeof(PhotoPrint)==12 &&
    offsetof(GameState,last_print)==371*4 && offsetof(GameState,prints)==419*4 ? 1 : -1];
typedef char journal_photo_bounds[PHOTO_DEST_OFFSET>=sizeof(GameState) &&
    PHOTO_SOURCE_OFFSET+PHOTO_BANK_BYTES<=0x40000u &&
    STORIES_PLATES+PHOTO_BANK_BYTES<=0x40000u &&
    PHOTO_DEST_OFFSET+PHOTO_BANK_BYTES<=0x40000u ? 1 : -1];

static int photo_cartridge(uint32_t hash) {
    return story_cartridge(hash) || hash==0x14b6674cu || hash==0xbfc79ff6u || hash==0x96f2fb7bu || hash==0x5451f913u;
}
static int story_journal_ok(const GameState *s) {
    unsigned flags=s->request_on|s->request_alt|s->request_ready|s->request_done|s->hide_found;
    return !(flags&~LAND_MASK) && !(s->request_ready&~s->request_on) &&
           !(s->request_on&s->request_done) && !(s->request_alt&~(s->request_on|s->request_done));
}
static int photo_meta_ok(unsigned m) {
    return !m || (!(m>>14) && (m&3u) && ((m>>4)&3u)<3 && ((m>>6)&15u)<=SEA_MAP);
}
static int photo_print_ok(PhotoPrint p,unsigned species,int tagged) {
    if(!p.meta)return !p.points && !p.scene;
    if(!species || species>39 || !photo_meta_ok(p.meta))return 0;
    /* Pre-camera journals have metadata but no score or scene. */
    if(!p.points)return !p.scene;
    if(p.points>>25)return 0;
    for(unsigned k=0;k<5;k++)if(((p.points>>(k*5))&31u)>20)return 0;
    unsigned map=(p.meta>>6)&15u;
    if(species>30)
        /* 7147ba35 introduced exposure IDs above the three-bit bird index.
           A zero ID is valid after a previous migration from an older ROM. */
        return map==SEA_MAP && ((p.meta>>2)&3u)==3 &&
               (tagged || !(p.scene>>13)) && ((p.scene>>10)&7u)<SEA_FLOCK;
    /* print_land indexes a three-element background array. */
    return map<SEA_MAP && !(p.scene>>27) && ((p.scene>>16)&3u)<3 && ((p.scene>>18)&7u)<=4;
}
static int photo_journal_ok(const GameState *s,int tagged) {
    if(s->last_id>39 || !photo_print_ok(s->last_print,s->last_id,tagged) ||
       !photo_print_ok(s->first_print,s->first_photo,tagged) ||
       !photo_print_ok(s->pinned_print,s->favorite,tagged))return 0;
    if(s->last_id && (!s->last_print.meta || !s->last_print.points))return 0;
    for(unsigned id=0;id<39;id++) {
        if(!photo_meta_ok(s->first_context[id]))return 0;
        for(unsigned j=0;j<4;j++) {
            PhotoPrint p=s->prints[id][j];
            if(!photo_print_ok(p,id+1,tagged))return 0;
            if(p.meta && (!p.points || ((p.meta>>2)&3u)!=j || !(s->behavior[id]&(1u<<j))))return 0;
        }
    }
    return 1;
}
static void import_photo_fields(GameState *dst,const GameState *src) {
    dst->last_id=src->last_id;
    dst->first_print=src->first_print;
    dst->last_print=src->last_print;
    dst->pinned_print=src->pinned_print;
    for(unsigned i=0;i<39;i++) {
        dst->first_context[i]=src->first_context[i];
        for(unsigned j=0;j<4;j++)dst->prints[i][j]=src->prints[i][j];
    }
}
