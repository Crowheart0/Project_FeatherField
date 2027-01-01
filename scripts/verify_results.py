#!/usr/bin/env python3
"""Verify complete QEMU test records, artifacts and the linked run's evidence."""
import argparse
import shutil
import tempfile
from pathlib import Path
from xml.etree import ElementTree as ET
import hashlib
import json
import re
from build_stamp import inputs, test_inputs
from evidence import check_session, manifest
from test import ALL, CORE, CATALOG, ROOT, SCENARIOS, compact


def check(condition, message):
    if not condition:
        raise ValueError(message)


def validate(root=ROOT, case=None):
    out=root/'tests/single'/case if case else root/'tests/results'
    wanted=[case] if case else ALL
    registered={cid:fn.__name__.removeprefix('test_') for fn,ids in SCENARIOS.items() for cid in ids}
    meta=json.loads((out/'run.json').read_text(encoding='utf-8'))
    rows=json.loads((out/'results.json').read_text(encoding='utf-8'))
    table=(out/'results.md').read_text(encoding='utf-8')
    suite=ET.parse(out/'junit.xml').getroot()
    run=meta['evidence']
    check(re.fullmatch(r'run-\d{8}-\d{6}-\d{6}',run),'invalid evidence folder')
    folder=out/run
    check((folder/'.feather-run-complete').read_text()==run+'\n','incomplete run')
    check(meta['total']==meta['passed']==len(wanted) and not meta['failed'],'incomplete totals')
    check([r['id'] for r in rows]==wanted, 'wrong, missing or duplicate IDs in JSON')
    check(re.findall(r'^\| ([A-Z0-9-]+) \| PASS \|',table,re.M)==wanted,'unexpected Markdown rows')
    check(suite.get('tests')==str(len(wanted)) and suite.get('failures')=='0' and
          not suite.findall('.//failure') and [n.get('name') for n in suite.findall('testcase')]==wanted,
          'JUnit disagrees with the catalog')
    for name in ('kernel.elf','feather.gba','music.pcm','effects.pcm'):
        check(hashlib.sha256((root/'build'/name).read_bytes()).hexdigest()==meta['sha256'][name],
              'build changed since regression: '+name)
    check(meta['sources']==inputs(root),'source files have changed since the recorded build')
    check(meta['test_inputs']==test_inputs(root),'tests have changed since the recorded run')
    progress=json.loads((folder/'progress.json').read_text(encoding='utf-8'))
    check(set(progress)==set(wanted),'extra or missing progress entries')
    if (folder/'boot').is_dir():check((out/'serial.log').read_bytes()==(folder/'boot/serial.log').read_bytes(),'stale boot log')
    for row,node in zip(rows,suite.findall('testcase')):
        check(node.findtext('system-out')==row['actual'] and node.get('classname')==row['environment'],
              'JUnit observations disagree: '+row['id'])
    groups=set()
    for row in rows:
        cid=row['id']
        check(row==progress[cid] and row['status']=='PASS' and row['actual'].strip() and
              row['command']=='python3 scripts/test.py --case '+cid and
              [row['purpose'],row['expected']]==CATALOG[cid], 'bad case fields: '+cid)
        group=(out/row['evidence']).resolve()
        check(group.parent==folder.resolve() and group.name==registered.get(cid,'boot'),'wrong run or group: '+cid)
        values=[cid,'PASS',row['purpose'],row['expected'],compact(row['actual']),
                '`'+row['command']+'`','[日志]('+row['evidence']+')']
        line='| '+' | '.join(v.replace('|','\\|').replace('\n',' ') for v in values)+' |'
        check(line in table.splitlines(),'Markdown observations disagree: '+cid)
        groups.add(group)
    files=manifest(folder)
    expected=meta.get('evidence_files',{})
    if not case:check(any(name.endswith('.png') for name in files) and any(name.endswith('.ppm') for name in files),
          'missing screenshot evidence')
    for name in sorted(set(files)|set(expected)):
        check(files.get(name)==expected.get(name),'changed or missing evidence: '+name)
    for group in groups:
        logs=list(group.rglob('serial.log'))
        check(logs and not (group/'failure.txt').exists(),'missing/failed session '+str(group))
        for log in logs:
            data=log.read_text(errors='replace')
            ids=re.findall(r'^TEST (\S+) PASS$', data,re.M)
            check(sorted(ids)==sorted(CORE) and 'SELFTEST failures=0' in data and
                  'READY ROM=' in data and not re.search(r'^FAULT |^TEST .* FAIL$|^STAT .*fault=[1-9]',data,re.M),
                  'bad device log: '+str(log))
            check_session(log)
    print(f'{len(wanted)} IDs verified, {len(groups)} evidence groups, '
          f'{len(list(folder.rglob("serial.log")))} serial logs, 4 build hashes match')
    return run


def challenge(root,run):
    """Mutate only private copies. A clean copy must validate before each experiment."""
    src=root/'tests/results'
    meta=json.loads((src/'run.json').read_text())
    with tempfile.TemporaryDirectory(prefix='feather-check-') as temp:
        copy=Path(temp)
        dst=copy/'tests/results'
        dst.mkdir(parents=True)
        for name in [*meta['sources'],*meta['test_inputs'],*('build/'+f for f in meta['sha256'])]:
            (copy/name).parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(root/name,copy/name)
        for name in ('results.json','results.md','run.json','junit.xml','serial.log'):
            shutil.copyfile(src/name,dst/name)
        shutil.copytree(src/run,dst/run)
        validate(copy)
        sample=dst/run/'play'
        def damage(tag,path,transform):
            original=path.read_bytes()
            modified=transform(original)
            check(modified!=original,'invalid mutation '+tag)
            if modified is None:path.unlink()
            else:path.write_bytes(modified)
            try:
                validate(copy)
            except ValueError as exc:
                print(f'{tag} rejected: {exc}')
            else:
                raise AssertionError('accepted corrupted evidence: '+tag)
            finally:
                path.write_bytes(original)
        damage('empty WAV',sample/'audio.wav',lambda _:b'')
        damage('empty event log',sample/'events.json',lambda _:b'')
        damage('missing frame',sample/'screen.png',lambda _:None)
        damage('same-size pixel edit',sample/'screen.ppm',lambda b:b[:-1]+bytes([b[-1]^1]))
        damage('missing assertion',sample/'serial.log',lambda b:b.replace(b'TEST CPU-01 PASS',b'',1))
        damage('incorrect report',dst/'results.md',lambda b:b.replace(b'TEST CPU-01 PASS',b'TEST CPU-01 FAIL',1))
        damage('modified cartridge',copy/'build/feather.gba',lambda b:b[:-1]+bytes([b[-1]^1]))
        validate(copy)
        print('All seven isolated evidence mutations rejected. Originals untouched.')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    options=parser.add_mutually_exclusive_group()
    options.add_argument('--case',metavar='ID',help='validate the default single-case output')
    options.add_argument('--challenge',action='store_true',help='also test rejection of corrupted evidence on temporary copies')
    args=parser.parse_args()
    if args.case is not None and args.case not in ALL:parser.error('Unknown case: '+args.case)
    checked=validate(case=args.case)
    if args.challenge:challenge(ROOT,checked)
