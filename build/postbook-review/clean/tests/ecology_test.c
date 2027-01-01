#include "../src/game/rules.h"
#include <assert.h>
#include <stdio.h>
int main(void) {
    const unsigned north[]={12,22,28,3,10,27,6,13,25};
    for(unsigned slot=0;slot<9;slot++)assert(region_species(9,slot)==north[slot]);
    const unsigned southern[]={9,15,17,18,21,23,24,26};
    for(unsigned map=9;map<12;map++)for(unsigned slot=0;slot<9;slot++)
        for(unsigned i=0;i<sizeof southern/sizeof *southern;i++)
            assert(region_species(map,slot)!=southern[i]);
    unsigned available[39]={0};
    for(unsigned map=0;map<=SEA_MAP;map++)for(unsigned slot=0;slot<9;slot++){
        unsigned id=region_species(map,slot);assert(id<SPECIES_COUNT);available[id]++;
        for(unsigned j=0;j<slot;j++)assert(region_species(map,j)!=id);
        GameState g;rules_init(&g);
        g.map_book=g.region=g.trip_region=map;g.encounter=slot/3+1;g.wild_slot=slot;
        g.time=birds[id].preferred;g.day=g.time+1;
        if(!species_is_guest(id))assert(world_perch_slot(&g,slot/3)==slot);
        if(map<SEA_MAP && !species_is_guest(id)) {
            g.phase=OVERWORLD;g.map_x=1;g.map_y=5;
            rules_input(&g,KEY_A);
            assert(g.phase==PLAY && g.habitat*3+g.selection==slot);
            assert(region_species(g.region,g.habitat*3+g.selection)==id);
        }
        g.region_seen[map]=1u<<slot;
        if(id<32)g.atlas_seen|=1u<<id;
        else g.atlas_high|=1u<<(id-32);
        assert(rules_atlas_has(&g,id));
    }
    for(unsigned id=0;id<SPECIES_COUNT;id++)assert(available[id]);
    for(unsigned time=0;time<3;time++)for(unsigned seed=0;seed<12;seed++){
        GameState g;rules_init(&g);g.time=time;g.world_ticks=seed*512;
        g.trip_region=0;g.seen=511;
        for(unsigned h=0;h<3;h++)assert(!species_is_guest(region_species(0,world_perch_slot(&g,h))));
        g.encounter=1;g.wild_slot=0;g.phase=OVERWORLD;g.map_x=1;g.map_y=4;
        rules_input(&g,KEY_A);assert(g.phase==OVERWORLD);
        g.seen=0;rules_input(&g,KEY_A);
        assert(g.phase==PLAY && !species_is_guest(region_species(0,g.habitat*3+g.selection)));
    }
    assert(!(species_galliform_mask()&(1u<<25)));
    assert(rules_count(species_galliform_mask())==4);
    puts("PASS province distributions, unique lists, map/encounter identity, atlas IDs and galliform membership");
}
