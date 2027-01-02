/* One optional spur from a quiet tile in each land station. The second pair
   below is the only attachment to the old trail, never a perch or an exit.
   Keep the clues in the same order as province_map. Coordinates are shared
   with the renderer so the sign cannot point at a different square. */
const uint8_t hide_tiles[REGION_COUNT][4] = {
    {6,1,6,2},
    {7,5,7,4},
    {11,2,10,2},
    {12,4,12,3},
    {4,4,5,4},
    {3,3,4,3},
    {10,3,10,2},
    {8,5,8,4},
    {8,3,7,3},
    {5,5,6,5},
    {5,2,5,3},
    {3,4,4,4},
};

int hide_here(unsigned m,unsigned x,unsigned y) {
    return m<REGION_COUNT && hide_tiles[m][0]==x && hide_tiles[m][1]==y;
}

int hide_near(unsigned m,unsigned x,unsigned y) {
    return m<REGION_COUNT && hide_tiles[m][2]==x && hide_tiles[m][3]==y;
}

unsigned hide_direction(unsigned m) {
    if(m>=REGION_COUNT)return 0;
    const uint8_t *point=hide_tiles[m];
    if(point[0]!=point[2])return point[0]<point[2]?KEY_LEFT:KEY_RIGHT;
    return point[1]<point[3]?KEY_UP:KEY_DOWN;
}

const char *hide_hint(unsigned m) {
    static const char *const clue[REGION_COUNT]={
        "UP ONE STEP EAST OF THE POND BEND",
        "DOWN BEFORE THE TEA PATH TURNS UP",
        "RIGHT ONE BELOW THE HIGH EAST TIP",
        "DOWN TWO STEPS BEFORE EAST EXIT",
        "LEFT ONE ABOVE THE LOW LAKE BEND",
        "LEFT AT THE BEND WEST OF NAN",
        "DOWN BEFORE THE CLIMB TO THE PASS",
        "DOWN AT THE TURN BEFORE THE POOL",
        "RIGHT ONE EAST THEN SOUTH OF JIN",
        "LEFT BELOW THE SNOWY BEND BY AN",
        "UP AT THE TURN WEST OF WEN",
        "LEFT JUST ABOVE THE LOW WEST BEND",
    };
    return m<REGION_COUNT?clue[m]:"";
}
