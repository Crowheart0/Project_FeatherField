#!/bin/bash
python3 - <<'PY'
from pathlib import Path
try:
    from compression import zstd
    raw=zstd.decompress(Path('/mnt/c/Users/xinji/.dsh/sessions/--D-files-OS-final--/session-d9690998-55f2-4dcf-b320-9eb96b815603/session.v4.jsonl.zstd').read_bytes())
except Exception as e:
    print('ERR',repr(e)); raise
Path('/mnt/d/files/OS/final/session_dump.jsonl').write_bytes(raw)
print('bytes',len(raw))
PY