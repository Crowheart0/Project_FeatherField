/* Global journal IDs stay stable when the local field list changes. */
const Bird birds[SPECIES_COUNT] = {
    {"EUROPEAN ROBIN", "ERITHACUS RUBECULA", "OUR SPECIAL RED-BREASTED GUEST", 1,2,0},
    {"LIGHT-VENTED BULBUL", "PYCNONOTUS SINENSIS", "WHITE NAPE AMONG GREEN LEAVES", 2,4,1},
    {"SPOTTED DOVE", "SPILOPELIA CHINENSIS", "WHITE PEARLS ON A BLACK COLLAR", 3,7,2},
    {"SPOT-BILLED DUCK", "ANAS ZONORHYNCHA", "A YELLOW BILL TIP ON THE POND", 1,2,1},
    {"LITTLE EGRET", "EGRETTA GARZETTA", "WHITE WINGS AND YELLOW FEET", 2,4,0},
    {"NIGHT HERON", "NYCTICORAX NYCTICORAX", "RED EYES IN THE EVENING LIGHT", 3,7,2},
    {"BLACK KITE", "MILVUS MIGRANS", "A FORKED TAIL TILTS IN THE UPDRAFT", 1,2,1},
    {"CHINESE BLACKBIRD", "TURDUS MANDARINUS", "A GOLDEN BILL ABOVE THE LAWN", 2,4,2},
    {"PEREGRINE FALCON", "FALCO PEREGRINUS", "A SLATE BACK AND A BARBED STOOP", 3,7,0},
    {"BLACK-THROATED TIT", "AEGITHALOS CONCINNUS", "A RUSTY CAP ABOVE A BLACK BIB", 1,2,0},
    {"MANDARIN DUCK", "AIX GALERICULATA", "ORANGE SAILS RISE ON HIS BACK", 2,4,0},
    {"RED-BILLED BLUE MAGPIE", "UROCISSA ERYTHRORYNCHA", "A WHITE TIP ON A BLUE STREAMER", 3,7,0},
    {"AZURE-WINGED MAGPIE", "CYANOPICA CYANUS", "A BLACK CAP AND SKY BLUE WINGS", 1,2,0},
    {"EURASIAN SPOONBILL", "PLATALEA LEUCORODIA", "A FLAT SPOON SWEEPS THE SHALLOWS", 2,4,0},
    {"REED PARROTBILL", "PARADOXORNIS HEUDEI", "A DEEP YELLOW BILL AMONG REEDS", 3,7,2},
    {"RED-WHISKERED BULBUL", "PYCNONOTUS JOCOSUS", "A RED CHEEK BELOW A SPIKED CREST", 1,2,0},
    {"WHITE-THROATED KINGFISHER", "HALCYON SMYRNENSIS", "WHITE BIB AND A DAGGER OF RED", 2,4,0},
    {"FORK-TAILED SUNBIRD", "AETHOPYGA CHRISTINAE", "A CURVED BILL PROBES A BLOSSOM", 3,7,0},
    {"CRESTED MYNA", "ACRIDOTHERES CRISTATELLUS", "A TUFT CURLS OVER AN IVORY BILL", 1,2,1},
    {"PHEASANT-TAILED JACANA", "HYDROPHASIANUS CHIRURGUS", "LONG TOES SPAN THE LILY PADS", 2,4,0},
    {"SIBERIAN CRANE", "LEUCOGERANUS LEUCOGERANUS", "RED FACE ABOVE A WHITE BREAST", 3,7,2},
    {"RED-BILLED LEIOTHRIX", "LEIOTHRIX LUTEA", "SCARLET AND GOLD EDGE THE WING", 1,2,0},
    {"EURASIAN SPARROWHAWK", "ACCIPITER NISUS", "SHORT ROUND WINGS THREAD THE WOOD", 2,4,1},
    {"SILVER PHEASANT", "LOPHURA NYCTHEMERA", "FINE BLACK LINES ON A SILVER BACK", 3,7,2},
    {"GOLDEN PHEASANT","CHRYSOLOPHUS PICTUS","GOLD CREST AND A SCARLET BREAST",3,7,2},
    {"WHITE-TAILED EAGLE", "HALIAEETUS ALBICILLA", "A WHITE WEDGE TRAILS A DARK BODY", 3,7,2},
    {"REEVES PHEASANT","SYRMATICUS REEVESII","A LONG BARRED TAIL TRAILS BEHIND",3,7,0},
    {"RED-CROWNED CRANE","GRUS JAPONENSIS","A RED CROWN ABOVE A BLACK NECK",3,7,2},
    {"HAZEL GROUSE","TETRASTES BONASIA","A WHITE RIM AROUND A BLACK BIB",3,7,2},
    {"BLACK-FACED SPOONBILL","PLATALEA MINOR","DARK FACE AND A FLAT SPOON BILL",3,7,2},
    {"MASKED BOOBY","SULA DACTYLATRA","A BLACK MASK OVER A BLUE-GREY BILL",3,7,1},
    {"BROWN BOOBY","SULA LEUCOGASTER","CHOCOLATE WINGS OVER A WHITE BELLY",3,7,0},
    {"RED-FOOTED BOOBY","SULA SULA","SCARLET FEET UNDER WHITE PLUMAGE",2,4,2},
    {"SWINHOES STORM PETREL","HYDROBATES MONORHIS","SOOTY WINGS AND A SHALLOW FORKED TAIL",3,7,2},
    {"RED-TAILED TROPICBIRD","PHAETHON RUBRICAUDA","TWO SCARLET STREAMERS TRAIL THE TAIL",3,7,2},
    {"WHITE-TAILED TROPICBIRD","PHAETHON LEPTURUS","A BLACK EYE LINE OVER A GOLDEN BILL",2,4,0},
    {"BONIN PETREL","PTERODROMA HYPOLEUCA","A WHITE FOREHEAD ABOVE A DARK M",3,7,2},
    {"STREAKED SHEARWATER","CALONECTRIS LEUCOMELAS","PALE STREAKS ON A BROWN SEA BACK",1,2,1},
    {"BULWERS PETREL","BULWERIA BULWERII","A PALE BAND CROSSES SOOTY WINGS",2,4,2}
};

unsigned region_species(unsigned region, unsigned slot) {
    /* One catalog shared by map perches, flushed encounters and photography.
       Provincial annual records, grouped as woodland, wetland, open/edge.
       See docs/bird-distribution-audit.md for evidence and seasonal limits.
       Shanghai retains the explicitly requested special guest robin. */
    static const uint8_t visits[REGION_COUNT+1][9] = {
        { 0, 1, 2, 3, 4, 5, 6, 7, 8}, /* Shanghai */
        { 9,22,11, 3,10, 5,12, 7, 2}, /* Zhejiang */
        {12, 1, 2, 3,13,14, 6, 4,27}, /* Jiangsu */
        {15, 1,23, 3,16, 5,18, 7,17}, /* Fujian */
        {21,22,11, 3,19,20,18, 7,23}, /* Jiangxi */
        {21,22,23, 3,10, 5, 6, 7,26}, /* Hunan */
        { 9,22,24, 3,10, 5,21, 7,11}, /* Sichuan */
        {21,22,23, 3,16, 5, 9, 7,11}, /* Yunnan */
        { 9,22,24, 3, 4, 5,21, 7,26}, /* Guizhou */
        {12,22,28, 3,10,27, 6,13,25}, /* Heilongjiang */
        {12,22,28, 3,10,27, 6,13,25}, /* Jilin */
        {12,22, 2, 3,13,29, 6, 4,25}, /* Liaoning */
        {37,31,30,35,32,33,38,34,36}, /* Western Pacific pelagic route */
    };
    return visits[region][slot];
}

int species_is_guest(unsigned id) { return id==0; }

/* Play difficulty only; these ranks are not conservation categories. */
unsigned species_rarity(unsigned id) {
    static const uint8_t ranks[SPECIES_COUNT]={
        1,1,2,1,2,2,1,1,2, 2,3,3,2,3,4, 2,3,3,1,3,4, 2,3,4, 3,4,4,4,3,4,
        4,3,2,4,4,2,3,1,2
    };
    return ranks[id];
}
/* The IUCN Red List category shown in the journal and the field panel.
   0 LC, 1 NT, 2 VU, 3 EN, 4 CR. Difficulty stays on species_rarity.
   BirdLife global status review, 2027-01-02: 14 LC, 29 VU, 33 NT, 36 LC.
   See docs/play-guide.md for sources. */
unsigned species_status(unsigned id) {
    static const uint8_t status[SPECIES_COUNT]={
        0,0,0,0,0,0,0,0,0, 0,0,0,0,0,0, 0,0,0,0,0,4, 0,0,0, 0,0,2,2,0,2,
        0,0,0,1,0,0,0,1,0
    };
    return status[id];
}
const char *species_rarity_text(unsigned id) {
    static const char *const text[]={"LC","NT","VU","EN","CR"};
    return text[species_status(id)];
}
uint32_t species_galliform_mask(void) {
    return (1u<<23)|(1u<<24)|(1u<<26)|(1u<<28);
}
