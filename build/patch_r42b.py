from pathlib import Path
for name in ('src/game/guide_art.h','src/game/guide_rules.h'):
    p=Path(name); t=p.read_text(encoding='utf-8')
    t=t.replace('(count+SEA_CREW-1)/SEA_CREW','(count+SEA_CREW-1)>>2')
    t=t.replace('crew_cursor/SEA_CREW','crew_cursor>>2')
    t=t.replace('page=(page+1)%pages;','page++;if(page>=pages)page=0;')
    t=t.replace('page=(page+pages-1)%pages;','page=page?page-1:pages-1;')
    p.write_text(t,encoding='utf-8')
print('shift fix')
