/* Guide parting gifts: one heartfelt dialogue per cleared map. Included by
 * both the ROM renderer (via guide_art.h) and the rule tests (via guide_rules.h). */
#ifndef FEATHER_REWARD_H
#define FEATHER_REWARD_H

enum { PRIZE_PIN_TIDE=1, PRIZE_PIN_TEA=2, PRIZE_PIN_FEATHER=3, PRIZE_PIN_SNOW=4 };
enum { FILTER_NONE=0, FILTER_SEPIA=1, FILTER_MOON=2, FILTER_SUNSET=3, FILTER_INK=4 };
enum { REWARD_STEPS=8, REWARD_TICKS=24, GIFTS_FROM_ATLAS=8, GIFTS_FROM_ROUTES=9 };

static __attribute__((unused)) const struct {
    const char *lines[7];
    const char *gift, *note;
} reward_talk[REGION_COUNT] = {
    {/* 0 Nanhui - JIU, tide counter. Gift: the tide pin. */
     {"YOU DID IT. THE WHOLE COAST IS IN YOUR BOOK.",
      "I HAVE COUNTED THE TIDE SINCE BEFORE I COULD READ ITS LINE.",
      "MOST DAYS IT ONLY LEAVES MUD. SOME DAYS IT LEAVES A BIRD.",
      "YOU STAYED LONGER THAN THE TIDE DOES. THAT IS RARE.",
      "PEOPLE ASK WHY I COUNT. I COUNT BECAUSE SOMEONE MUST REMEMBER.",
      "TAKE MY PIN. IT IS THE SMALLEST PIECE OF MY POST.",
      "IF YOU EVER SEE A FERRY WITHOUT A WAKE, COME BACK. WE WILL LOOK TOGETHER."},
     "TIDE PIN", "A SMALL BRASS PIN. YOUR SPRITE WEARS IT ON THE CHEST."},
    {/* 1 Zhejiang - QIU, tea grower. Gift: the elders' cheat pattern. */
     {"THE HILLS ARE QUIET NOW. YOU FINISHED EVERY TEA ROW.",
      "MY GRANDMOTHER LEFT ME A LITTLE RHYME FOR FELLOW TRAVELERS.",
      "SHE SAID THE GATE KEEPERS ONLY OPEN FOR THE OLD PATTERN.",
      "UP, UP, DOWN, DOWN. THEN LEFT, RIGHT, LEFT, RIGHT.",
      "AND AT THE VERY END: Z, Z, X, X.",
      "TRY IT AT THE TITLE PAGE OR IN THE BADGE BOOK.",
      "IT SOUNDS LIKE NONSENSE. I TRIED IT ONCE AND EVERY ROAD OPENED."},
     "THE OLD PATTERN", "A CHEAT CODE. ENTER IT AT THE TITLE OR THE BADGE BOOK."},
    {/* 2 Jiangsu - BO, marsh keeper. Gift: the sepia lens. */
     {"THE REEDS BOW. THEY ALWAYS BOW WHEN A SURVEY IS COMPLETE.",
      "I HAVE KEPT THIS MARSH FOR THIRTY SPRINGS.",
      "MY EYES ARE NOT WHAT THEY WERE. SO I KEPT AN OLD LENS INSTEAD.",
      "IT MAKES THE WORLD LOOK THE WAY MEMORY DOES. WARM AND A LITTLE FADED.",
      "A YOUNG BIRDER SHOULD NOT NEED IT. BUT SOMETIMES NOSTALGIA IS GOOD LIGHT.",
      "KEEP IT. THE MARSH WILL LOOK AFTER ITSELF.",
      "AND IF YOU COME BACK IN AUTUMN, THE SPOONBILLS WILL BE IN."},
     "SEPIA LENS", "A WARM VINTAGE FILTER FOR YOUR FIELD VIEW."},
    {/* 3 Fujian - LAN, coast ranger. Gift: the tea sprig. */
     {"THE TULOU WALLS ARE STILL STANDING. THANKS TO YOU AND YOUR NOTES.",
      "MY JOB IS THE COVE. BUT MY HEART IS UP IN THE TEA HILLS.",
      "I PICKED THIS SPRIG ON THE DAY I FIRST SAW A SUNBIRD.",
      "IT IS ONLY TEA. BUT IT SMELLS LIKE THE MORNING I CHOSE THIS LIFE.",
      "WEAR IT WHEN YOU MISS THE COAST.",
      "THE BIRDS WILL KNOW YOU BY IT. OR SO I LIKE TO THINK.",
      "COME BACK WHEN THE CAMELLIAS BLOOM. I WILL MAKE A POT."},
     "TEA SPRIG", "A DRIED TEA SPRIG PIN FROM THE COAST HILLS."},
    {/* 4 Jiangxi - YU, lake warden. Gift: the reed-dyed shirt. */
     {"POYANG IS FULL NOW. AND YOUR BOOK IS FULL TOO.",
      "I DYED THIS CLOTH WITH LAKE REEDS LAST SUMMER.",
      "IT TOOK FORTY BOILS AND ONE THUNDERSTORM. WORTH IT.",
      "YOU CANNOT BUY THIS COLOR. THE LAKE KEEPS THE RECIPE.",
      "WEAR IT AND THE JACANAS WILL TAKE YOU FOR A REED.",
      "DO NOT TELL THEM OTHERWISE. THEY ARE VERY PROUD.",
      "THE CRANES WILL BE BACK IN WINTER. SAVE ME A PHOTO."},
     "REED SHIRT", "A NEW SHIRT COLOR IN THE OUTFITTER: REED."},
    {/* 5 Hunan - NAN, gorge guide. Gift: the moonlight lens. */
     {"YOU WALKED EVERY GORGE TRAIL. EVEN THE ONE I NEVER RECOMMEND.",
      "AT NIGHT THE RIVER HERE TURNS TO SILVER WIRE.",
      "I GRIND A LENS GLASS THAT KEEPS THAT COLD LIGHT.",
      "NOT FOR SALE. FOR PEOPLE WHO FINISH THINGS.",
      "LOOK THROUGH IT AND THE WORLD GOES QUIET AND BLUE.",
      "MY FATHER MADE THE FIRST ONE. I MAKE THE ONES AFTER.",
      "WHEN THE PHEASANT CALLS TWICE AT DUSK, YOU WILL BE READY."},
     "MOONLIGHT LENS", "A COOL NIGHT FILTER FOR YOUR FIELD VIEW."},
    {/* 6 Sichuan - HE, bamboo scout. Gift: the bamboo radio (new song). */
     {"THE BAMBOO HAS COUNTED YOUR STEPS. IT SAYS: WELL DONE.",
      "I DO NOT OWN MUCH. BUT I HAVE A LITTLE MACHINE THAT MAKES MUSIC.",
      "A TRAVELER LEFT IT IN THE GULLY. I FIXED IT WITH BAMBOO GLUE.",
      "IT PLAYS ONE SONG. A SONG FOR PEOPLE WHO ARE FAR FROM HOME.",
      "HERE. IT IS YOURS NOW. THE BAMBOO WILL MISS THE TUNE.",
      "FROM NOW ON, WHEN YOU WALK THIS GULLY, YOU WILL HEAR IT.",
      "AND IF THE MACHINE IS ONLY SOMEONE'S DREAM, I LIKE THE DREAM."},
     "BAMBOO RADIO", "THIS PROVINCE NOW PLAYS A NEW SONG: HOMEWARD."},
    {/* 7 Yunnan - SU, lake counter. Gift: the feather. Knows about the game. */
     {"YOU FINISHED THE LAKE. I CHECKED. TWICE. IT IS FINISHED.",
      "I FOUND THIS FEATHER THE DAY THE SNOW LEFT THE RIDGE.",
      "SOMETIMES I THINK THE WHOLE LAKE IS JUST A PICTURE IN A BOOK.",
      "AND THAT I AM ONLY A SENTENCE ABOUT COUNTING.",
      "IF IT IS TRUE, THEN THE BOOK HAS GOOD LIGHT, AND I AM NOT SAD.",
      "BECAUSE EVEN A SENTENCE CAN HOLD A REAL BIRD.",
      "KEEP THE FEATHER. IT IS REAL. I COUNTED IT."},
     "LAKE FEATHER", "A LADY AMHERST FEATHER. YOUR SPRITE WEARS IT."},
    {/* 8 Guizhou - JIN, falls warden. Gift: the sunset lens. */
     {"THE FALLS HOLD YOUR LAST SHUTTER. IT WAS CLEAN.",
      "EVERY EVENING THE LIMESTONE TURNS GOLD FOR TWENTY MINUTES.",
      "I KEPT A LENS FOR THOSE TWENTY MINUTES.",
      "NOW I SEE YOU ALREADY KNOW HOW TO WAIT.",
      "IT BELONGS WITH YOU.",
      "THROUGH IT, EVERY HOUR LOOKS LIKE THE HOUR THE BIRDS COME DOWN.",
      "DO NOT STAY GONE TOO LONG. THE MIST GETS LONELY."},
     "SUNSET LENS", "A GOLDEN DUSK FILTER FOR YOUR FIELD VIEW."},
    {/* 9 Heilongjiang - AN, birch ranger. Gift: the snowflake pin. */
     {"THE MARSH IS QUIET. YOUR FOOTPRINTS ARE ALREADY FILLING WITH SNOW.",
      "I CARVED THIS FLAKE ON A NIGHT TOO COLD TO SLEEP.",
      "EVERY SNOWFLAKE IS DIFFERENT. THIS ONE IS YOURS.",
      "I HAVE SEEN THE CRANES LEAVE FOR WARMER PLACES.",
      "BIRDS CROSS BORDERS WITHOUT PAPERS. SO SHOULD JOY.",
      "WEAR IT AND THE ICE WILL KNOW YOU ARE A FRIEND.",
      "COME BACK BEFORE THE LAKE FREEZES. WE WILL COUNT WINGS."},
     "SNOWFLAKE PIN", "A CARVED SNOWFLAKE. YOUR SPRITE WEARS IT."},
    {/* 10 Jilin - WEN, crater guide. Gift: the ink lens. */
     {"THE CRATER LAKE REFLECTS YOU NOW. ANOTHER BIRDER DONE WELL.",
      "IN DEEP WINTER THIS PLACE HAS NO COLOR AT ALL.",
      "ONLY SHAPES. THE GROUSE, THE FIR, THE PALE CLOUD.",
      "I KEPT A LENS THAT SEES THE WORLD THAT WAY. QUIET AND CLEAR.",
      "SOME CALL IT UNFINISHED. I CALL IT HONEST.",
      "USE IT WHEN THE FOREST IS TOO LOUD.",
      "AND TELL THE GROUSE I SAID THE LAKE IS STILL ROUND."},
     "INK LENS", "A MONOCHROME FILTER FOR YOUR FIELD VIEW."},
    {/* 11 Liaoning - LAI, flyway warden. Gift: the red beach radio. */
     {"THE WHOLE FLYWAY IS IN YOUR BOOK. EVERY WING ACCOUNTED FOR.",
      "I HAVE STOOD HERE FOR FORTY MIGRATIONS.",
      "SOMETIMES I WONDER IF THE FLOCK IS ONLY A SCENE BEHIND GLASS.",
      "BUT EVEN A SCENE CAN BE LOVED. AND I LOVE IT.",
      "IF WE ARE IN A GAME, THEN SOMEONE BUILT A PLACE WHERE DUSK ALWAYS COMES ON TIME.",
      "WHAT A KIND MACHINE. WHAT A KIND HAND.",
      "HERE IS MY LAST THING: A LITTLE PLAYER WITH ONE SONG. FOR THE ROAD HOME."},
     "RED BEACH RADIO", "THE SHORE NOW PLAYS A NEW SONG: RED TIDE."},
};

static __attribute__((unused)) int reward_due(const volatile GameState *g) {
    return g->region<REGION_COUNT && (g->cleared_mask & (1u<<g->region)) && !(g->reward_flags & (1u<<g->region));
}

/* A guide whose gift was claimed can sign the sea crew, exactly once. */
static __attribute__((unused)) int crew_offer_due(const volatile GameState *g) {
    return g->region<REGION_COUNT && (g->reward_flags&(1u<<g->region)) && !(g->crew&(1u<<g->region));
}

static __attribute__((unused)) void reward_grant(volatile GameState *g) {
    if (!reward_due(g)) return;
    switch (g->region) {
    case 0: g->pin=PRIZE_PIN_TIDE; break;
    case 2: g->filter=FILTER_SEPIA; break;
    case 3: g->pin=PRIZE_PIN_TEA; break;
    case 5: g->filter=FILTER_MOON; break;
    case 6: g->bonus_track|=1u<<6; break;
    case 7: g->pin=PRIZE_PIN_FEATHER; break;
    case 8: g->filter=FILTER_SUNSET; break;
    case 9: g->pin=PRIZE_PIN_SNOW; break;
    case 10: g->filter=FILTER_INK; break;
    case 11: g->bonus_track|=1u<<11; break;
    default: break; /* Map 1 tells the cheat code, map 4 unlocks the shirt. */
    }
    g->reward_flags |= 1u<<g->region;
}

/* The cursor indexes provinces, even when the collection has gaps. Slot 12 is
   the one keepsake that is not a province reward: the cover gift. */
static __attribute__((unused)) unsigned gift_owned(const volatile GameState *g, unsigned slot) {
    if (slot==REGION_COUNT+1) return g->sea_gift?1u:0u;
    if (slot==REGION_COUNT) return g->about_gift?1u:0u;
    return (g->reward_flags>>slot)&1u;
}
static __attribute__((unused)) unsigned gift_slot_count(const volatile GameState *g) {
    unsigned n=0;
    for (unsigned i=0;i<REGION_COUNT;i++) n+=(g->reward_flags>>i)&1u;
    return n+(g->about_gift?1u:0u)+(g->sea_gift?1u:0u);
}
static __attribute__((unused)) unsigned gift_next(const volatile GameState *g,
                                                 unsigned cursor, int backwards) {
    if (cursor>=REGION_COUNT+2) cursor=REGION_COUNT;
    for (unsigned i=0;i<REGION_COUNT+2;i++) {
        if (backwards) cursor=cursor ? cursor-1 : REGION_COUNT+1;
        else cursor=cursor+1<REGION_COUNT+2 ? cursor+1 : 0;
        if (gift_owned(g,cursor)) return cursor;
    }
    return 0;
}

static __attribute__((unused)) int reward_tick(volatile GameState *g) {
    if (g->focus_ticks>REWARD_TICKS) g->focus_ticks=REWARD_TICKS;
    /* The card settles by itself but only a key closes it, so the player can
       read the gift at their own pace. */
    if (!g->focus_ticks) return 0;
    g->focus_ticks--;
    return (g->focus_ticks & 3u)==0;
}

static __attribute__((unused)) unsigned reward_pin_count(const volatile GameState *g) {
    unsigned n=1;
    if (g->reward_flags&(1u<<0)) n++;
    if (g->reward_flags&(1u<<3)) n++;
    if (g->reward_flags&(1u<<7)) n++;
    if (g->reward_flags&(1u<<9)) n++;
    return n;
}

static __attribute__((unused)) unsigned reward_filter_count(const volatile GameState *g) {
    unsigned n=1;
    if (g->reward_flags&(1u<<2)) n++;
    if (g->reward_flags&(1u<<5)) n++;
    if (g->reward_flags&(1u<<8)) n++;
    if (g->reward_flags&(1u<<10)) n++;
    return n;
}

static __attribute__((unused)) unsigned reward_list(unsigned *out, const volatile GameState *g, unsigned kind) {
    static const uint8_t pin_maps[]={0,3,7,9}, filter_maps[]={2,5,8,10};
    const uint8_t *maps=kind==1?pin_maps:filter_maps;
    unsigned n=0;
    out[n++]=0;
    for (unsigned i=0;i<4;i++)
        if (g->reward_flags&(1u<<maps[i])) out[n++]=1+i;
    return n;
}

static __attribute__((unused)) unsigned reward_cycle_value(const volatile GameState *g, unsigned value, unsigned kind, int backwards) {
    unsigned allowed[5],n=reward_list(allowed,g,kind),index=0;
    for (unsigned i=0;i<n;i++) if (allowed[i]==value) {index=i;break;}
    if (backwards) index=index?index-1:n-1;
    else index=index+1==n?0:index+1;
    return allowed[index];
}

static __attribute__((unused)) const char *reward_pin_name(unsigned pin) {
    static const char *const names[]={"NONE","TIDE PIN","TEA SPRIG","FEATHER","SNOWFLAKE"};
    return pin<=4?names[pin]:names[0];
}

static __attribute__((unused)) const char *reward_filter_name(unsigned filter) {
    static const char *const names[]={"NONE","SEPIA","MOONLIGHT","SUNSET","INK"};
    return filter<=4?names[filter]:names[0];
}

static __attribute__((unused)) const char *reward_line(unsigned map, unsigned step) { return reward_talk[map].lines[step]; }
/* The cover gift is not attached to a province, so it names itself. */
static __attribute__((unused)) const char *reward_gift_name(unsigned map) {
    if (map==REGION_COUNT+1) return "BOATMAN'S BRASS BELL";
    if (map>=REGION_COUNT) return "FIRE-TAILED MYZORNIS";
    return reward_talk[map].gift;
}
static __attribute__((unused)) const char *reward_gift_note(unsigned map) {
    if (map==REGION_COUNT+1)
        return "A DECK BELL POLISHED BY SALT. RINGS ONCE FOR EVERY CROSSING IT HAS KEPT.";
    if (map>=REGION_COUNT)
        return "THE COVER KEPT ONE BIRD OUT OF EVERY NOTEBOOK. IT IS YOURS NOW: GREEN BACK, OLIVE CHEEK, A TAIL BURNING ORANGE.";
    return reward_talk[map].note;
}

static __attribute__((unused)) int reward_shirt_unlocked(const volatile GameState *g) {
    return (g->reward_flags&(1u<<4))!=0;
}

#endif
