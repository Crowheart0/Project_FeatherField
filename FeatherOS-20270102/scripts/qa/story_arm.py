#!/usr/bin/python3
"""Targeted ARM assertions in a private kernel. Normal regression and boot images are unchanged."""
from pathlib import Path
import re, sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from qa.guest import session

if __name__=='__main__':
    serial=session("scripts/qa/story_guest.c")
    print(serial)
    for group,count in (('STORY',24),('HIDE',12)):
        lines=re.findall(r'^EXTRA '+group+r' .*',serial,re.M)
        assert len(lines)==1 and re.fullmatch(
            rf'EXTRA {group} PASS checks=[1-9]\d* observed={count} failed_line=0',lines[0].strip()
        ),lines
    print("PASS 24 tasks and 12 lookouts")
