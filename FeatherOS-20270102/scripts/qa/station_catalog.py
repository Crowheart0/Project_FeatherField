"""Check or export the data used by the offline field guide."""
from pathlib import Path
import hashlib,json,re,subprocess,sys,tempfile
root=Path(__file__).resolve().parents[2]
def fnv(data):
    val=2166136261
    for n in data:val=((val^n)*16777619)&0xffffffff
    return val
def catalog():
    with tempfile.TemporaryDirectory() as d:
        cmd=['gcc','-O2','-Isrc/game','scripts/qa/station_catalog.c','src/game/rules.c','-o',d+'/catalog']
        subprocess.run(cmd,cwd=root,check=True)
        data=json.loads(subprocess.check_output([d+'/catalog']))
    data['rom']=fnv((root/'build/feather.gba').read_bytes())
    poses=set()
    for m,n in enumerate(data['maps']):
        for row in n['rows']:
            for mask in row[4:]:
                for p in range(4):
                    if mask&(1<<p):poses.add((row[0],p))
        assert len(set(r[0] for r in n['rows']))==9
        assert all(0<=k<9 for k in n['targets'])
    assert len(poses)==65 and len(data['maps'])==12 and data['word']['words']==896
    return data
if __name__=='__main__':
    if not __debug__:sys.exit('Enable assertions')
    data=catalog()
    if sys.argv[1:]==['--export']:print(json.dumps(data,ensure_ascii=False,separators=(',',':')))
    else:
        guide=(root/'docs/station-notes.html').read_text()
        assert data==json.loads(re.search(r'const catalog=(.*); // data',guide)[1])
        print('PASS 12 stations, 108 land slots, 65 valid actions, 24 targets, layout and ROM',hex(data['rom']))
