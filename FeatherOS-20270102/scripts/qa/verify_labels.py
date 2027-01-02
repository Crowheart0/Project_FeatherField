#!/usr/bin/env python3
"""核对 ce09760 与勘误版的保护标签、难度、名册、ECO-03、指南。运行时只读文件。"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

BASE_SHA = 'effc16f844d7e61a3b7c6e2b4f85d9e1dd62314a44bed8637ed5a32aec3e89ab'
HISTORICAL = [int(x) for x in '000000000000001000004000002203000000210']
DIFFICULTY = [int(x) for x in '112122112233234233134234344434432442312']
LABELS = ('LC','NT','VU','EN','CR')
AMEND = {
    14: ('Paradoxornis heudei', 'NT', 'LC'),
    29: ('Platalea minor', 'EN', 'VU'),
    33: ('Hydrobates monorhis', 'LC', 'NT'),
    36: ('Pterodroma hypoleuca', 'VU', 'LC'),
}
def need(value, message):
    if not value:
        raise ValueError(message)

def array(src, key):
    hits=re.findall(r'\buint8_t\s+'+key+r'\s*\[[^\]]+\]\s*=\s*{([^}]+)};',src)
    need(len(hits)==1,key+' 数组缺失或重复')
    numbers=[int(x.strip()) for x in hits[0].split(',') if x.strip()]
    need(len(numbers)==39 and all(0<=x<=4 for x in numbers),key+' 长度或数值错误')
    return numbers

def normalized(src):
    # Only comments and the single displayed category array may differ.
    src = re.sub(r'/\*.*?\*/', '', src, flags=re.S)
    return re.sub(r'(\buint8_t\s+status\s*\[SPECIES_COUNT\]\s*=\s*{)[^}]+(};)',r'\1\2',src)

def compare(raw, new, test, guide):
    need(hashlib.sha256(raw).hexdigest()==BASE_SHA, '对照文件不等于 ce09760 原始字节（请保留 CRLF）')
    old=raw.decode().replace('\r\n','\n')
    need(normalized(old)==normalized(new),'标签之外的鸟表、鸟位、难度或函数有变化')
    need(array(old,'status')==HISTORICAL==array(test,'historical'),'历史表不一致')
    need(array(old,'ranks')==array(new,'ranks')==DIFFICULTY==array(test,'difficulty'),'拍摄难度发生变化')
    current=array(new,'status')
    expected=HISTORICAL.copy()
    names=re.findall(r'^\s*{\s*"[^"]+",\s*"([^"]+)",',old,flags=re.M)
    need(len(names)==39,'无法读取 39 个学名')
    for i,(species,before,after) in AMEND.items():
        need(names[i]==species.upper() and LABELS[expected[i]]==before, '原始编号错位 '+str(i))
        expected[i]=LABELS.index(after)
        line=next((r for r in guide.splitlines() if r.startswith('| '+str(i)+' ')), '')
        need(('*'+species+'* | '+after+' ') in line, '指南的学名或标签有误 '+str(i))
    need(current==expected,'游戏标签偏离独立勘误表')
    need(array(test,'status')==expected,'ECO-03 预期数据与独立勘误不符')
    for token in ('REQUIRE(equal_text(species_rarity_text(id),labels[status[id]]));',
                  'REQUIRE(rank>=1 && rank<=4);','REQUIRE(rank==difficulty[id]);',
                  'species_status(id)==status[id]','REQUIRE(status[id]==historical[id]);',
                  'RUN("ECO-03",ecology());'):
        need(token in test,'缺少原有或新增的 ECO-03 检查 '+token)
    need('/mnt/d/files/OS/' not in guide and '黑脸琵鹭 EN' not in guide,'指南残留旧路径或标签')
    for text in ['--ram "$disk"','B CANCEL -1 ENERGY','A UNPIN','B 或 Esc 取消','《红滩潮声》',
                 'IMPORT OLD JOURNAL','EMPTY','bfc79ff6','96f2fb7b','5451f913']:
        need(text in guide,'指南缺失 '+text)
    places=re.search(r'\bvisits\[REGION_COUNT\+1\]\[9\]\s*=\s*{(.*?)};',old,re.S)
    need(places,'找不到省域名册')
    rows=re.findall(r'{([\d, ]+)}',places.group(1))
    need(len(rows)==13 and all(len(row.split(','))==9 for row in rows),'原名册大小异常')
    return {str(i):list(values) for i,values in AMEND.items()}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('baseline',type=Path,help='迁移版工程根目录')
    p.add_argument('candidate',type=Path,help='独立修复工作目录')
    p.add_argument('--challenge',action='store_true',help='只在内存中验证错误数据会被拒绝')
    a=p.parse_args()
    raw=(a.baseline/'src/game/species_data.h').read_bytes()
    new,test,guide=[(a.candidate/q).read_text(encoding='utf-8') for q in
                    ('src/game/species_data.h','tests/game_extensions_test.c','docs/play-guide.md')]
    changes=compare(raw,new,test,guide)
    rejected=[]
    if a.challenge:
        attempts=[
           ('标签退回旧值',raw.decode().replace('\r\n','\n'),test,guide),
           ('鸟位替换',new.replace('{ 0, 1, 2, 3','{ 0, 2, 1, 3',1),test,guide),
           ('难度漂移',new.replace('1,1,2,1,2,2,1,1,2','2,1,2,1,2,2,1,1,2',1),test,guide),
           ('历史表删除',new,test.replace('historical[39]','removed[39]',1),guide),
           ('断言删除',new,test.replace('REQUIRE(rank>=1 && rank<=4);','',1),guide),
           ('指南错码',new,test,guide.replace('*Platalea minor* | VU','*Platalea minor* | EN',1)),
        ]
        for name,*case in attempts:
            try:compare(raw,*case)
            except ValueError:rejected.append(name)
            else:raise ValueError('未拒绝 '+name)
    print(json.dumps(dict(status='PASS',scope='source-only',species=39,slots=117,
                     ranks_unchanged=39,unchanged_status=35,changes=changes,
                     negative_checks=rejected),indent=2,ensure_ascii=False))

if __name__=='__main__':
    try:main()
    except (OSError,ValueError) as exc:
        print('FAIL',exc,file=sys.stderr)
        sys.exit(1)
