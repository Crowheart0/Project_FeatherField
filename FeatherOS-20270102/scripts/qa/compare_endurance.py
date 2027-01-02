"""Compare two complete T76 runs. Require two different Linux platforms and comparable software."""
from pathlib import Path
import argparse,json,platform,re,sys
def read(d):
    result=json.loads((d/'result.json').read_text())
    if (result.get('result')!='PASS' or result.get('target')!=7200 or result['wall_s']<7200
        or result['faults'] or not result['restart'] or result['loops']<1 or result['checkpoint']['boss_mask']!=0x924
        or len(json.loads((d/'journey.json').read_text()))!=12):
        raise ValueError(f'{d}: 需要完整的两小时、12 站、4 首领、三段出海和冷启动读盘通过记录')
    if not result['platform'].startswith('Linux-'):raise ValueError('只比较 Linux 结果')
    marks=[]
    for i in range(600,7201,600):
        m=json.loads((d/f'mark-{i:04d}.json').read_text())
        if not i<=m['elapsed_s']<i+20 or not m['observed_publication_gap_ms'].get('n'):
            raise ValueError(f'{d}: {i} 秒采样异常')
        marks.append(m)
    return result,marks
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('wsl',type=Path);p.add_argument('linux',type=Path)
    args=p.parse_args()
    x,m=read(args.wsl);y,n=read(args.linux)
    wsl=lambda s:bool(re.search(r'microsoft|wsl',s['platform'],re.I))
    if not wsl(x) or wsl(y):raise ValueError('需要一份 WSL 记录和一份独立 Linux 记录，不可重复使用同一环境')
    if x['build']!=y['build']:raise ValueError('构建摘要不同')
    if x['qemu'].split(' (')[0]!=y['qemu'].split(' (')[0]:raise ValueError('QEMU 版本不同，不能按同版本比较')
    print('判定仅依据运行记录，物理主机或虚拟机类型须由运行者注明。')
    print('| 指标 | WSL2 | Linux |');print('|---|---:|---:|')
    for label,fn in [('海上循环',lambda z:z['loops']),('按键观测 P95 / ms',lambda z:z['album_input_ms']['p95']),
                     ('静音窗总数，含启动',lambda z:len(z['audio']['zero_s'])),('串口故障计数',lambda z:z['faults'])]:
        print(f'| {label} | {fn(x)} | {fn(y)} |')
    for a,b in zip(m,n):
        print('| 第 %d 分钟游戏画面发布间隔 P95 / ms | %s | %s |' %
              (round(a['elapsed_s']/60),a['observed_publication_gap_ms']['p95'],b['observed_publication_gap_ms']['p95']))
    print('| QEMU 进程采样峰值 / KiB | %s | %s |' % (m[-1]['max_rss_kib'],n[-1]['max_rss_kib']))
if __name__=='__main__':
    try:main()
    except (OSError,ValueError,KeyError,TypeError) as e:sys.exit('不能对比，'+str(e))
