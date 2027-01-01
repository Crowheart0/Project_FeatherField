#!/usr/bin/env python3
"""Verify complete QEMU test records, artifacts and the linked run's evidence."""
from pathlib import Path
from xml.etree import ElementTree as ET
import hashlib
import json
import re
from test import ALL, CORE, CATALOG, ROOT


def check(condition, message):
    if not condition:
        raise ValueError(message)


def validate(root=ROOT):
    out=root/'tests/results'
    meta=json.loads((out/'run.json').read_text(encoding='utf-8'))
    rows=json.loads((out/'results.json').read_text(encoding='utf-8'))
    table=(out/'results.md').read_text(encoding='utf-8')
    suite=ET.parse(out/'junit.xml').getroot()
    run=meta['evidence']
    check(re.fullmatch(r'run-\d{8}-\d{6}-\d{6}',run),'invalid evidence folder')
    folder=out/run
    check((folder/'.feather-run-complete').read_text()==run+'\n','incomplete run')
    check(meta['total']==meta['passed']==len(ALL) and not meta['failed'],'incomplete totals')
    check([r['id'] for r in rows]==ALL, 'wrong, missing or duplicate IDs in JSON')
    check(re.findall(r'^\| ([A-Z0-9-]+) \| PASS \|',table,re.M)==ALL,'unexpected Markdown rows')
    check(suite.get('tests')==str(len(ALL)) and suite.get('failures')=='0' and
          not suite.findall('.//failure') and [n.get('name') for n in suite.findall('testcase')]==ALL,
          'JUnit disagrees with the catalog')
    for name in ('kernel.elf','feather.gba','music.pcm','effects.pcm'):
        check(hashlib.sha256((root/'build'/name).read_bytes()).hexdigest()==meta['sha256'][name],
              'build changed since regression: '+name)
    progress=json.loads((folder/'progress.json').read_text(encoding='utf-8'))
    groups=set()
    for row in rows:
        cid=row['id']
        check(row==progress[cid] and row['status']=='PASS' and row['actual'].strip() and
              row['command']=='python3 scripts/test.py --case '+cid and
              [row['purpose'],row['expected']]==CATALOG[cid], 'bad case fields: '+cid)
        group=(out/row['evidence']).resolve()
        check(group.parent==folder.resolve(),'wrong run: '+cid)
        groups.add(group)
    for group in groups:
        logs=list(group.rglob('serial.log'))
        check(logs and not (group/'failure.txt').exists(),'missing/failed session '+str(group))
        for log in logs:
            data=log.read_text(errors='replace')
            ids=re.findall(r'^TEST (\S+) PASS$', data,re.M)
            check(sorted(ids)==sorted(CORE) and 'SELFTEST failures=0' in data and
                  'READY ROM=' in data and not re.search(r'^FAULT |^TEST .* FAIL$|^STAT .*fault=[1-9]',data,re.M),
                  'bad device log: '+str(log))
            for name in ['audio.wav','events.json']:
                check((log.parent/name).is_file(),'missing '+name+' in '+str(group))
    print(f'{len(ALL)} IDs verified, {len(groups)} evidence groups, '
          f'{len(list(folder.rglob("serial.log")))} serial logs, 4 build hashes match')
    return run


if __name__=='__main__':
    validate()
