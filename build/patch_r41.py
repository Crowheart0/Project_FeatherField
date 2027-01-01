from pathlib import Path

root = Path(__file__).resolve().parent.parent
sp = root / 'src/game/species_data.h'
t = sp.read_text(encoding='utf-8')
old = '{ 9,21,24, 3,10, 5, 6, 7,11}, /* Sichuan */'
new = '{ 9,22,24, 3,10, 5, 6, 7,11}, /* Sichuan */'
assert old in t
sp.write_text(t.replace(old, new, 1), encoding='utf-8')

cp = root / 'scripts/check_species.py'
c = cp.read_text(encoding='utf-8')
c = c.replace("""    for region, row in enumerate(rows):
        assert len(row) == 9, f'region {region} has {len(row)} slots'
        assert len(set(row)) == 9, f'region {region} repeats a species: {row}'
        for slot, species in enumerate(row):
            assert 0 <= species < count, f'region {region} slot {slot} out of range'
            seen.add(species)
        for habitat in range(3):
            group = row[habitat * 3:habitat * 3 + 3]
            assert sorted(costs[i] for i in group) == [1, 2, 3], \\
                f'region {region} habitat {habitat} costs are not 1/2/3: {group}'
        if region != 0:
            assert 0 not in row, f'guest robin must stay in Shanghai, found in region {region}'
""", """    for region, row in enumerate(rows):
        assert len(row) == 9, f'region {region} has {len(row)} slots'
        assert len(set(row)) == 9, f'region {region} repeats a species: {row}'
        for slot, species in enumerate(row):
            assert 0 <= species < count, f'region {region} slot {slot} out of range'
            seen.add(species)
        if region < 12:
            for habitat in range(3):
                group = row[habitat * 3:habitat * 3 + 3]
                assert sorted(costs[i] for i in group) == [1, 2, 3], \\
                    f'region {region} habitat {habitat} costs are not 1/2/3: {group}'
        else:
            assert min(costs[i] for i in row) == 1, 'pelagic route needs an easy species'
            assert max(costs[i] for i in row) == 3, 'pelagic route needs a hard species'
        if region != 0:
            assert 0 not in row, f'guest robin must stay in Shanghai, found in region {region}'
""")
cp.write_text(c, encoding='utf-8')

art = root / 'src/game/overworld_art.h'
a = art.read_text(encoding='utf-8')
old_tail = """static void overworld_motion(void){
    world_life(game_state.map_book,1);
    map_people(game_state.map_book);
}"""
new_tail = """/* People only need redrawing when their own state changes, or when an
 * incremental life patch touched a person's sprite cell. */
static unsigned map_people_key=0xffffffffu;
static unsigned map_people_state(unsigned id){
    unsigned k=(unsigned)id;
    k|=((unsigned)game_state.map_x&63u)<<5;
    k|=((unsigned)game_state.map_y&63u)<<11;
    k|=((unsigned)game_state.facing&3u)<<17;
    k|=((game_state.cleared_mask>>id)&1u)<<19;
    k|=((game_state.encounter && game_state.flush_ticks && game_state.phase==OVERWORLD)?1u:0u)<<20;
    k|=((unsigned)game_state.hat&3u)<<21;
    k|=((unsigned)game_state.shirt&7u)<<23;
    k|=((unsigned)game_state.pants&3u)<<26;
    k|=((unsigned)game_state.hair&3u)<<28;
    k^=(unsigned)game_state.map_book<<2;
    if(id==SEA_MAP) k^=game_state.crew*2654435761u;
    return k;
}
static int map_patch_hits(int x,int y,int w,int h,int px,int py){
    return x+w>px-8 && x<px+8 && y+h>py-18 && y<py+2;
}
static int map_people_patched(unsigned id){
    unsigned gx=world_guide_x(id),gy=world_guide_y(id);
    int gx0=8+16*(int)gx,gy0=30+14*(int)gy;
    int px0=8+16*(int)game_state.map_x,py0=30+14*(int)game_state.map_y;
    WorldPatch list[8]; unsigned n=0;
    list[n++]=world_old_flock;
    for(unsigned h=0;h<3;h++){
        list[n++]=world_old_bird[h];
        list[n++]=(WorldPatch){world_bank_x(id,h)-15,world_bank_y(id,h)-10,31,16};
    }
    list[n++]=(WorldPatch){px0-6,py0-30,18,17};
    for(unsigned i=0;i<n;i++){
        WorldPatch p=list[i];
        if(map_patch_hits(p.x,p.y,p.w,p.h,gx0,gy0)||map_patch_hits(p.x,p.y,p.w,p.h,px0,py0))
            return 1;
        if(id==SEA_MAP && game_state.crew){
            static const uint8_t spots[SEA_CREW][2]={{3,3},{9,3},{4,2},{10,4}};
            unsigned index=0;
            for(unsigned m=0;m<REGION_COUNT && index<SEA_CREW;m++) if(game_state.crew&(1u<<m)){
                if(map_patch_hits(p.x,p.y,p.w,p.h,8+16*(int)spots[index][0],30+14*(int)spots[index][1]))
                    return 1;
                index++;
            }
        }
    }
    return 0;
}
static void overworld_motion(void){
    unsigned id=game_state.map_book;
    unsigned key=map_people_state(id);
    int before=map_people_patched(id);
    world_life(id,1);
    int after=map_people_patched(id);
    if(key!=map_people_key || before || after){
        map_people(id);
        map_people_key=key;
    }
}"""
assert old_tail in a
a = a.replace(old_tail, new_tail, 1)
old_draw = "    world_life(id,0);map_people(id);\n    rect(0,0,240,15,district_inks[id/3]);"
new_draw = "    world_life(id,0);map_people(id);map_people_key=map_people_state(id);\n    rect(0,0,240,15,district_inks[id/3]);"
assert old_draw in a
a = a.replace(old_draw, new_draw, 1)
art.write_text(a, encoding='utf-8')

bp = root / 'scripts/build.py'
b = bp.read_text(encoding='utf-8')
old_build = "    run(sys.executable,'scripts/build_game.py')\n"
new_build = "    run(sys.executable,'scripts/check_species.py')\n    run(sys.executable,'scripts/build_game.py')\n"
if "check_species.py" not in b:
    assert old_build in b
    b = b.replace(old_build, new_build, 1)
    bp.write_text(b, encoding='utf-8')
print('round 41 patches applied')
