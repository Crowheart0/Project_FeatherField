"""Read two authentic Field Stories records through the public import menu. Never attach the original."""
import argparse,tempfile,shutil,json,hashlib,sys,struct
from pathlib import Path
root=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root/'scripts'))
from qa.story_check import pic,save,Session,done,title_load,check,fresh_stats
from upgrade_cases import import_slot,V3,STRIDE
from photo_save_roundtrip import VERSIONS

def slots(p):
    with p.open('rb') as f:
        f.seek(V3)
        return [hashlib.sha256(f.read(STRIDE)).hexdigest() for _ in range(4)]
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--version',choices=['stories','stability','course'],default='stories')
    ap.add_argument('seed',type=Path);ap.add_argument('out',type=Path);args=ap.parse_args()
    if not __debug__:ap.error('需要开启 Python 断言')
    before=slots(args.seed)
    with args.seed.open('rb') as f:
        for n in (0,1):
            f.seek(V3+n*STRIDE+12)
            assert struct.unpack('<I',f.read(4))[0]==int(VERSIONS[args.version][0],16)
    args.out.mkdir(parents=True,exist_ok=False)
    with tempfile.TemporaryDirectory() as temp:
        disk=Path(temp)/'copy.ram';shutil.copyfile(args.seed,disk)
        for i in (0,1):
            expected=dict(request_on=1-i,request_alt=1,request_ready=1-i,request_done=i,hide_pass=0,hide_found=1)
            with Session(args.out/('import-%d'%i),disk) as s:
                title_load(s);check(s,save_slots_0=2,save_slots_1=2)
                import_slot(s,i)
                pic(s,'status',phase=7,**expected)
                assert slots(disk)[:2]==before[:2]
                save(s,2+i)
            with Session(args.out/('restart-%d'%i),disk) as s:
                title_load(s)
                for _ in range(2+i):s.press('down')
                s.press('a');done(s);s.tap_to_phase('a',7)
                pic(s,'retained',phase=7,**expected)
                assert fresh_stats(s)['fault']==0
        after=slots(disk)
        assert before[:2]==after[:2] and all(after[n]!=before[n] for n in (2,3))
        assert before==slots(args.seed)
        (args.out/'results.json').write_text(json.dumps(dict(status='PASS',before=before,after=after),indent=2))
        print('PASS both old records read-only, pending and delivered branches, two new slots, four boots.')
if __name__=='__main__':main()
