/* Local field slots, never global species ids. Both leads must be reachable
   in that province; the second is a one-energy alternative in every row. */
static const uint8_t bond_slots[REGION_COUNT][2]={
    {4,3}, /* JIU   egret / duck */
    {0,6}, /* QIU   tit / magpie */
    {4,0}, /* BO    spoonbill / magpie */
    {4,0}, /* LAN   kingfisher / bulbul */
    {4,3}, /* YU    jacana / duck */
    {0,6}, /* NAN   leiothrix / kite */
    {2,0}, /* HE    golden pheasant / tit */
    {2,0}, /* SU    silver pheasant / leiothrix */
    {4,6}, /* JIN   egret / leiothrix */
    {5,0}, /* AN    crane / magpie */
    {2,3}, /* WEN   grouse / duck */
    {5,6}  /* LAI   spoonbill / kite */
};
