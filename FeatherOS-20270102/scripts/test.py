#!/usr/bin/env python3
"""Run the ARM boot assertions and black-box QEMU scenarios, individually or together."""
import argparse
import ast
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
import build_stamp
import json
import re
import shutil
import subprocess
import sys
import time
import traceback
import xml.etree.ElementTree as ET
from qemu_session import ROOT, Session
import device_cases as d
import device_audit as a
import upgrade_cases as u
import fieldbook_cases as f
import repair_cases as repair
import recovery_cases as recovery
import continuity_cases as continuity
from evidence import check_session, manifest


def unique(pairs):
    result={}
    for key,value in pairs:
        if key in result:raise ValueError(f'duplicate ID: {key}')
        result[key]=value
    return result


def read_catalog(name):
    return json.loads((ROOT/'tests'/name).read_text(encoding='utf-8'),object_pairs_hook=unique)


BASE=read_catalog('case_catalog.json')
STORAGE=read_catalog('storage_cases.json')
EXT=read_catalog('game_extensions.json')
CATALOG=unique(list(BASE.items())+list(STORAGE.items())+list(EXT.items()))
# Related assertions may observe a common journey. Each journey owns its QEMU and RAM.
FLOW={
    d.test_play:'GBA-01 INPUT-02 INPUT-01 SNAP-03 DISPLAY-01 GBA-02 AUDIO-02 AUDIO-01',
    d.test_strategy:'STRATEGY-01',
    d.test_focus:'FOCUS-01 FOCUS-02 FOCUS-03 FOCUS-04 HAPPY-01',
    d.test_map:'MAP-01',d.test_onboarding:'GUIDE-01',
    d.test_save_menu:'SAVE-01 SAVE-02',
    d.test_flight:'FLIGHT-01',d.test_field_assignment:'TRACK-01 ASSIGN-01',
    d.test_exploration:'ASSIST-01 REGION-AUDIO-01',
}
OWN={
    continuity.test_score_identity:'AUDIO-08', continuity.test_bookmarks:'SNAP-07 SNAP-08',
    recovery.test_launch:'RES-02', recovery.test_legacy_edges:'IMPORT-07',
    recovery.test_interrupted_save:'PERSIST-02',
    repair.test_menu:'IMPORT-06 TRACK-03 INPUT-06',repair.test_quit:'GUIDE-05 SAFE-05',
    f.test_prints:'BOOK-03 SAFE-03 TRAIL-02',f.test_team:'CREW-02',
    f.test_clocks:'PERCH-03 CLOCK-01 VOYAGE-05',
    d.test_input_edges:'INPUT-03 INPUT-04', d.test_pause_edges:'PAUSE-01',
    d.test_audio_edges:'AUDIO-05',d.test_track_edges:'TRACK-02',
    d.test_save_edges:'SAVE-03', d.test_guide_edges:'GUIDE-02',
    d.test_reset_edges:'RESET-01', d.test_resource_storm:'RES-01',
    d.test_audio_toggle:'AUDIO-03',d.test_save_repeat:'SAVE-04',d.test_soak:'SOAK-01',
    a.test_switches:'MIX-01 MIX-02',a.test_utilities:'SNAP-05 HUD-01 INPUT-05',
    a.test_persistence:'PERSIST-01',a.test_pages:'PAGES-01',a.test_routes:'PAGES-02',
    a.test_sea:'VOYAGE-01 VOYAGE-02',a.test_loop:'LOOP-01',a.test_pick:'PICK-01',
    a.test_reward:'CASE-01',a.test_fx_wave:'MIX-03',a.test_last_pages:'PAGES-03',
    u.test_import:'IMPORT-01 IMPORT-02 IMPORT-03 IMPORT-05',u.test_restart:'REPLAY-01',
    u.test_marks:'VOYAGE-03 VOYAGE-04 VOYAGE-06',u.test_radio:'IMPORT-04 RADIO-01',
    a.test_collection:'COLLECT-01',a.test_mountain:'LOOP-02',
}
SCENARIOS={fn:ids.split() for fn,ids in {**FLOW,**OWN}.items()}
HARDWARE=['BOOT-01']+[cid for ids in SCENARIOS.values() for cid in ids]
CORE=[cid for cid in CATALOG if cid not in HARDWARE]
ALL=CORE+HARDWARE
if len(set(ALL))!=len(ALL) or set(ALL)!=set(CATALOG):
    raise ValueError('catalog and scenario IDs do not agree')
for cid,(purpose,expected) in CATALOG.items():
    if not re.fullmatch('[A-Z0-9-]+',cid) or not purpose or not expected:
        raise ValueError('invalid test entry: '+cid)


def boot(out,record):
    with Session(out) as s:
        # READY precedes the first audio pump. Wait for real scheduling and PCM
        # before closing QEMU, otherwise the WAV contains just its header.
        s.until(lambda: 'READY ROM=524288\n' in s.log() and
                s.stats().get('audio',0)>0 and s.audio_time()>=.2)
        log=s.log()
        events=re.findall(r'^TEST (\S+) (PASS|FAIL)$',log,re.M)
        for cid in CORE:
            rows=[status for name,status in events if name==cid]
            record(cid,rows==['PASS'],'',f'TEST {cid} '+(', '.join(rows) or 'MISSING'))
        unexpected=set(name for name,_ in events)-set(CORE)
        ok=('BOOT FeatherOS ARM926' in log and 'SELFTEST failures=0\n' in log and
            len(events)==len(CORE) and len(set(name for name,_ in events))==len(CORE)
            and not unexpected and all(value=='PASS' for name,value in events))
        record('BOOT-01',ok,'',f'{len(events)} / {len(CORE)} assertions, failures='+
               str([n for n,v in events if v!='PASS'])+', unregistered='+str(sorted(unexpected)))


class Finished(Exception):
    """A single-ID request can leave its scenario once the assertion has run."""


def compact(actual):
    # Preserve all raw measurements in JSON. Keep the human table readable.
    if len(actual)<470:return actual
    try:
        state=ast.literal_eval(actual.split('; dark_bar_pixels=')[0])
        keys='phase region day time score energy seen observations alert location focus_ticks focus_misses focus_stage follow_left stamps habitat selection audio ins fault'.split()
        summary=', '.join(f'{k}={state[k]}' for k in keys if k in state)
        if summary:return summary+('; dark_bar_pixels='+actual.split('; dark_bar_pixels=')[1] if '; dark_bar_pixels=' in actual else '')
    except (SyntaxError,ValueError,TypeError):pass
    return actual[:220]+' … '+actual[-180:]


def run_group(fn,ids,out,one):
    evidence=out/('boot' if fn is boot else fn.__name__.removeprefix('test_'))
    evidence.mkdir(exist_ok=True)
    selected=[one] if one else ids
    rows={}
    def row(cid,ok,actual):
        purpose,expected=CATALOG[cid]
        return dict(id=cid,purpose=purpose,status='PASS' if ok else 'FAIL',
                    command='python3 scripts/test.py --case '+cid,expected=expected,
                    actual=str(actual),environment='QEMU ARM926 / '+('kernel self-test' if fn is boot else 'PL050 + QMP'),
                    evidence=evidence.name+'/')
    def record(cid,ok,expected,actual):
        if cid not in ids:raise ValueError('unregistered result '+cid)
        if cid not in selected:return
        if cid in rows:raise ValueError('duplicate result '+cid)
        rows[cid]=row(cid,ok,actual)
        if one:raise Finished
    try:
        if fn in FLOW:
            with Session(evidence) as s:
                a.ready(s)
                timing=fn(s,evidence,record)
            if fn==d.test_play:d.measure_audio(evidence,record,timing)
        else:fn(evidence,record)
    except Finished:pass
    except Exception as exc:
        trace=traceback.format_exc()
        (evidence/'failure.txt').write_text(trace,encoding='utf-8')
        missing=[cid for cid in selected if cid not in rows]
        for cid in missing or selected:
            rows[cid]=row(cid,False,f'{type(exc).__name__}: {exc} (see failure.txt)')
    logs=list(evidence.rglob('serial.log'))
    bad=[p.name for p in logs if re.search(r'^FAULT |^STAT .*fault=[1-9]',p.read_text(errors='replace'),re.M)]
    for log in logs:
        try:check_session(log)
        except ValueError as exc:bad.append(str(exc))
    for cid in selected:
        if cid not in rows:rows[cid]=row(cid,False,'No assertion result returned')
        if rows[cid]['status']=='PASS' and (not logs or bad):
            rows[cid]=row(cid,False,'No serial evidence or VM fault: '+str(bad))
    return rows


def prune_runs(out,current,keep):
    """Keep the latest evidence directories plus the run that just finished."""
    runs=sorted((p for p in out.iterdir() if not p.is_symlink() and p.is_dir()
                 and re.fullmatch(r'run-\d{8}-\d{6}-\d{6}',p.name)
                 and (p/'.feather-run-complete').is_file()),
                key=lambda p:p.name,reverse=True)
    for old in runs[keep:]:
        if old!=current:shutil.rmtree(old,ignore_errors=True)


def summarize(out,rows,meta):
    failed=[r['id'] for r in rows if r['status']!='PASS']
    meta.update(total=len(rows),passed=len(rows)-len(failed),failed=failed)
    for name,data in [('results',rows),('run',meta)]:
        (out/(name+'.json')).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    summary=f"{len(rows)-len(failed)}/{len(rows)} PASS, {len(failed)} FAIL"
    lines=['# Feather Field 实测记录','',summary,'',meta['started']+' · '+meta['qemu'],
           '',f"内核 SHA-256 `{meta['sha256']['kernel.elf']}`",'',
           f"游戏 SHA-256 `{meta['sha256']['feather.gba']}`",'',
           '开机断言在自制内核执行。操作场景用 QMP 发送键盘事件，并读取串口、屏幕、设备录音或客体状态。每项原始数据见证据目录，完整观测值见 results.json。','',
           '| 编号 | 结果 | 目的与步骤 | 预期 | 实际 | 单独运行 | 证据 |','|---|---|---|---|---|---|---|']
    xml=ET.Element('testsuite',name='FeatherOS',tests=str(len(rows)),failures=str(len(failed)))
    for r in rows:
        values=[r['id'],r['status'],r['purpose'],r['expected'],compact(r['actual']),
                '`'+r['command']+'`','[日志]('+r['evidence']+')']
        lines.append('| '+' | '.join(v.replace('|','\\|').replace('\n',' ') for v in values)+' |')
        node=ET.SubElement(xml,'testcase',name=r['id'],classname=r['environment'])
        if r['status']!='PASS':ET.SubElement(node,'failure',message=r['expected']).text=r['actual']
        ET.SubElement(node,'system-out').text=r['actual']
    ET.ElementTree(xml).write(out/'junit.xml',encoding='utf-8',xml_declaration=True)
    (out/'results.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
    print(summary,' '.join(failed),flush=True)
    return int(bool(failed) or not rows)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--case',metavar='ID')
    parser.add_argument('--list',action='store_true')
    parser.add_argument('--output')
    parser.add_argument('--jobs',type=int,default=2,choices=range(1,5))
    parser.add_argument('--keep-runs',type=int,default=0,metavar='N',
                        help='retain N completed test runs (0 keeps all evidence)')
    args=parser.parse_args()
    if args.keep_runs<0:parser.error('--keep-runs must be non-negative')
    if args.list:
        print('\n'.join(ALL))
        return 0
    if args.case and args.case not in ALL:parser.error('Unknown case: '+args.case)
    if not __debug__:parser.error('tests require Python assertions, remove -O/PYTHONOPTIMIZE')
    output=args.output or ('tests/single/'+args.case if args.case else 'tests/results')
    out=(ROOT/output).resolve()
    out.mkdir(parents=True,exist_ok=True)
    if not build_stamp.current(ROOT):
        subprocess.run([sys.executable,'scripts/build.py'],cwd=ROOT,check=True)
    start=time.monotonic()
    meta=dict(started=datetime.now(timezone.utc).isoformat(),
              qemu=subprocess.check_output(['qemu-system-arm','--version'],text=True).splitlines()[0],
              sha256=build_stamp.artifacts(ROOT),sources=build_stamp.inputs(ROOT),
              test_inputs=build_stamp.test_inputs(ROOT),jobs=args.jobs)
    groups={boot:CORE+['BOOT-01'], **{fn:SCENARIOS[fn] for fn in (a.test_collection,d.test_soak,continuity.test_score_identity,a.test_mountain)}, **SCENARIOS}
    wanted=[args.case] if args.case else ALL
    run_id=datetime.now(timezone.utc).strftime('run-%Y%m%d-%H%M%S-%f')
    evidence=out/run_id
    evidence.mkdir()
    meta['evidence']=run_id
    results={}
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        tasks={pool.submit(run_group,fn,ids,evidence,args.case):fn for fn,ids in groups.items()
               if not args.case or args.case in ids}
        for future in as_completed(tasks):
            group=tasks[future]
            try:
                rows=future.result()
            except Exception as crash:
                # A broken evidence file must not cancel independent groups.
                rows={}
                for cid in groups[group]:
                    if cid not in wanted:continue
                    purpose,expected=CATALOG[cid]
                    rows[cid]=dict(id=cid,purpose=purpose,expected=expected,status='FAIL',
                        actual=f'{type(crash).__name__}: {crash}',command='python3 scripts/test.py --case '+cid,
                        environment='QEMU ARM926',evidence=group.__name__.removeprefix('test_')+'/')
            for cid,r in rows.items():
                r['evidence']=run_id+'/'+r['evidence']
                results[cid]=r
                if r['status']=='FAIL':print(cid,'FAIL',compact(r['actual']),flush=True)
            print(group.__name__,f"{sum(r['status']=='PASS' for r in rows.values())}/{len(rows)}",
                  f'({len(results)}/{len(wanted)})',flush=True)
            (evidence/'progress.json').write_text(json.dumps(results,ensure_ascii=False,indent=2))
    if (evidence/'boot/serial.log').exists():shutil.copy2(evidence/'boot/serial.log',out/'serial.log')
    meta['seconds']=round(time.monotonic()-start,2)
    if (build_stamp.artifacts(ROOT)!=meta['sha256'] or build_stamp.inputs(ROOT)!=meta['sources'] or
            build_stamp.test_inputs(ROOT)!=meta['test_inputs']):
        for r in results.values():r.update(status='FAIL',actual='Sources, tests or build artifacts changed during run')
    try:
        meta['evidence_files']=manifest(evidence)
    except ValueError as exc:
        for r in results.values():r.update(status='FAIL',actual=str(exc))
    (evidence/'progress.json').write_text(json.dumps(results,ensure_ascii=False,indent=2))
    code=summarize(out,[results[cid] for cid in wanted],meta)
    (evidence/'.feather-run-complete').write_text(run_id+'\n')
    if args.keep_runs>0:prune_runs(out,evidence,args.keep_runs)
    return code


if __name__=='__main__':
    if '--stories' in sys.argv or any(re.fullmatch(r'(?:--case=)?STORY-[0-9]{2}',s) for s in sys.argv[1:]):
        from qa.stories import main as story_main
        sys.exit(story_main())
    if '--photos' in sys.argv or any(re.fullmatch(r'(?:--case=)?CAM-[0-9]{2}',a) for a in sys.argv[1:]):
        from qa.camera import main as photo_main
        sys.exit(photo_main())
    if '--candidates' in sys.argv or any(re.fullmatch(r'(?:--case=)?Q[0-9]{2}',a) for a in sys.argv[1:]):
        from qa.runner import main as review_main
        sys.exit(review_main())
    sys.exit(main())
