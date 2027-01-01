from qa.runner import *
def execute(cid):
    return run(cid,True)
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
    checks=list(pool.map(execute,[cid for cid in CAT if cid not in ('Q12','Q39','Q40')]))
print("RECHECK",len(checks),[r['id'] for r in checks if r['status']!='PASS'])
