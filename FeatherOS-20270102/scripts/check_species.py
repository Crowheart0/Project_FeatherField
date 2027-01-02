#!/usr/bin/env python3
"""Validate the hand-maintained species/visits table in species_data.h.

Every habitat (three consecutive slots) must offer one easy, one medium and one
hard bird, no species may repeat inside a province, every catalog entry must be
reachable somewhere, and the guest robin stays exclusive to Shanghai.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'src' / 'game' / 'species_data.h'
CATALOG = ROOT / 'docs' / 'province-bird-catalog.json'


def main():
    text = SOURCE.read_text(encoding='utf-8')
    birds = re.findall(r'\{"([^"]+)",\s*"([^"]+)",\s*"[^"]*",\s*(\d+),\s*(\d+),\s*(\d+)\}', text)
    costs = [int(m[2]) for m in birds]
    names = [m[:2] for m in birds]
    rules = (ROOT / 'src' / 'game' / 'rules.h').read_text(encoding='utf-8')
    count = int(re.search(r'SPECIES_COUNT\s*=\s*(\d+)', rules).group(1))
    assert len(costs) == count, f'birds table has {len(costs)} rows, SPECIES_COUNT={count}'
    block = re.search(r'static const uint8_t visits\[REGION_COUNT\+1\]\[9\] = \{(.*?)\};', text, re.S).group(1)
    rows = [[int(v) for v in re.findall(r'\d+', line)]
            for line in block.splitlines() if '{' in line]
    assert len(rows) == 13, f'visits table has {len(rows)} regions'
    catalog = json.loads(CATALOG.read_text(encoding='utf-8'))['maps']
    assert len(catalog) == len(rows), 'catalog and runtime map counts differ'
    seen = set()
    for region, row in enumerate(rows):
        assert len(row) == 9, f'region {region} has {len(row)} slots'
        assert len(set(row)) == 9, f'region {region} repeats a species: {row}'
        expected = [bird['id'] for habitat in catalog[region]['habitats'] for bird in habitat]
        assert row == expected, \
            f'region {region} ({catalog[region]["name"]}) runtime {row} != catalog {expected}'
        entries = [entry for habitat in catalog[region]['habitats'] for entry in habitat]
        for slot, species in enumerate(row):
            assert 0 <= species < count, f'region {region} slot {slot} out of range'
            entry=entries[slot]
            assert names[species]==(entry['name'],entry['scientific']), f'name mismatch in region {region}, slot {slot}'
            seen.add(species)
        if region < 12:
            for habitat in range(3):
                group = row[habitat * 3:habitat * 3 + 3]
                assert sorted(costs[i] for i in group) == [1, 2, 3], \
                    f'region {region} habitat {habitat} costs are not 1/2/3: {group}'
        else:
            assert min(costs[i] for i in row) == 1, 'pelagic route needs an easy species'
            assert max(costs[i] for i in row) == 3, 'pelagic route needs a hard species'
        if region != 0:
            assert 0 not in row, f'guest robin must stay in Shanghai, found in region {region}'
    assert seen == set(range(count)), f'unreachable species: {sorted(set(range(count)) - seen)}'
    print(f'species check PASS: {count} species, {len(rows)} regions, '
          'matches province-bird-catalog.json, costs 1/2/3 per land habitat, no in-province repeats')
    return 0


if __name__ == '__main__':
    sys.exit(main())
