/* Global journal IDs stay stable when the local field list changes. */
const Bird birds[SPECIES_COUNT] = {
    {"EUROPEAN ROBIN", "ERITHACUS RUBECULA", "OUR SPECIAL RED-BREASTED GUEST", 1,2,0},
    {"LIGHT-VENTED BULBUL", "PYCNONOTUS SINENSIS", "WHITE NAPE AMONG GREEN LEAVES", 2,4,1},
    {"SPOTTED DOVE", "SPILOPELIA CHINENSIS", "WHITE PEARLS ON A BLACK COLLAR", 3,7,2},
    {"SPOT-BILLED DUCK", "ANAS ZONORHYNCHA", "A YELLOW BILL TIP ON THE POND", 1,2,1},
    {"LITTLE EGRET", "EGRETTA GARZETTA", "WHITE WINGS AND YELLOW FEET", 2,4,0},
    {"NIGHT HERON", "NYCTICORAX NYCTICORAX", "RED EYES IN THE EVENING LIGHT", 3,7,2},
    {"TREE SPARROW", "PASSER MONTANUS", "A CHEEK SPOT BELOW A BROWN CAP", 1,2,1},
    {"CHINESE BLACKBIRD", "TURDUS MANDARINUS", "A GOLDEN BILL ABOVE THE LAWN", 2,4,2},
    {"WHITE WAGTAIL", "MOTACILLA ALBA", "A LONG TAIL BOBS BY THE PATH", 3,7,0},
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
    {"YELLOW-BELLIED TIT", "PERIPARUS VENUSTULUS", "WHITE CHEEKS ABOVE A LEMON BELLY", 2,4,1},
    {"SILVER PHEASANT", "LOPHURA NYCTHEMERA", "FINE BLACK LINES ON A SILVER BACK", 3,7,2},
    {"GOLDEN PHEASANT","CHRYSOLOPHUS PICTUS","GOLD CREST AND A SCARLET BREAST",3,7,2},
    {"LADY AMHERST PHEASANT","CHRYSOLOPHUS AMHERSTIAE","A WHITE CAPE EDGED IN BLACK",3,7,2},
    {"REEVES PHEASANT","SYRMATICUS REEVESII","A LONG BARRED TAIL TRAILS BEHIND",3,7,0},
    {"RED-CROWNED CRANE","GRUS JAPONENSIS","A RED CROWN ABOVE A BLACK NECK",3,7,2},
    {"HAZEL GROUSE","TETRASTES BONASIA","A WHITE RIM AROUND A BLACK BIB",3,7,2},
    {"BLACK-FACED SPOONBILL","PLATALEA MINOR","DARK FACE AND A FLAT SPOON BILL",3,7,2}
};

unsigned region_species(unsigned region, unsigned slot) {
    /* Three entries per habitat, always in ascending base-cost order. */
    static const uint8_t visits[REGION_COUNT][9] = {
        { 0,  1,  2,   3,  4,  5,   6, 7,  8}, /* Shanghai */
        { 9,  1,  2,   3, 10,  5,   6, 7, 11}, /* Zhejiang */
        {12,  1,  2,   3, 13, 14,   6, 7,  8}, /* Jiangsu */
        {15,  1,  2,   3, 16,  5,   6, 7, 17}, /* Fujian */
        { 9,  1,  2,   3, 19, 20,  18, 7,  8}, /* Jiangxi */
        {21, 22, 23,   3, 10,  5,  18, 7, 11}, /* Hunan */
        { 9,21,24, 3, 4, 5, 6,7,11}, /* Sichuan */
        {15,21,25, 3,16, 5, 6,7,17}, /* Yunnan */
        { 9,22,24, 3, 4, 5,18,7,26}, /* Guizhou */
        {12, 1, 2, 3,13,27, 6,7, 8}, /* Heilongjiang */
        {12, 1,28, 3,10,27, 6,7, 8}, /* Jilin */
        {12, 1,28, 3,13,29, 6,7, 8}  /* Liaoning */
    };
    return visits[region][slot];
}

/* Play difficulty only; these ranks are not conservation categories. */
unsigned species_rarity(unsigned id) {
    static const uint8_t ranks[SPECIES_COUNT]={
        1,1,2,1,2,2,1,1,2, 2,3,3,2,3,4, 2,3,3,1,3,4, 2,3,4, 3,4,4,4,3,4
    };
    return ranks[id];
}
uint32_t species_galliform_mask(void) {
    return (1u<<23)|(1u<<24)|(1u<<25)|(1u<<26)|(1u<<28);
}
