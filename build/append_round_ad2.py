"""Round 32: append reproduction result to the chat log."""
from pathlib import Path

p = Path("docs/chat-log-20251201.md")
t = p.read_text(encoding="utf-8")
add = """
- **复现通过**：`python3 scripts/check_reproduction.py dist/524030910003_王练文_Project.zip` 输出 `PASS: clean source rebuild, 44 QEMU cases, mGBA, byte-identical kernel/ROM/PCM`——临时目录清 `build/` 后从源码重建、重跑 44 项、做 mGBA 校验，并逐字节比对内核/ROM/PCM。
"""
t = t.rstrip("\n") + "\n" + add
p.write_text(t, encoding="utf-8")
print("reproduction result logged")
