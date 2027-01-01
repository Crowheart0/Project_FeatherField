from pathlib import Path

p = Path("scripts/test.py")
lines = p.read_text(encoding="utf-8").splitlines()

guard_idxs = [i for i, l in enumerate(lines) if l.startswith("if __name__")]
summary_idxs = [i for i, l in enumerate(lines) if l.startswith("def summarize")]
assert len(guard_idxs) == 2 and len(summary_idxs) == 2, (guard_idxs, summary_idxs)

first_guard = guard_idxs[0]
head = lines[:first_guard]

# the tail copy holds SAVE-04 / SOAK-01 between the first guard and the second summarize
tail_start = first_guard + 1
tail_end = summary_idxs[1]
extra = [l for l in lines[tail_start:tail_end]]
# keep only the two new functions, trimmed of duplicates of known ones
blocks, cur, name = [], [], None
for l in extra:
    if l.startswith("def "):
        if cur:
            blocks.append((name, cur))
        name, cur = l, [l]
    elif cur is not None:
        cur.append(l)
if cur:
    blocks.append((name, cur))

wanted = {"def test_save_repeat(out, record):": None, "def test_soak(out, record):": None}
for fname, body in blocks:
    if fname in wanted and wanted[fname] is None:
        wanted[fname] = body
assert all(v for v in wanted.values()), wanted.keys()

new_lines = []
for fname in wanted:
    new_lines.extend(wanted[fname])
    new_lines.extend(["", ""])
while new_lines and new_lines[-1] == "":
    new_lines.pop()
new_lines.append("")

out = head + new_lines + ["if __name__=='__main__':sys.exit(main())", ""]
text = "\n".join(out)
p.write_text(text, encoding="utf-8")

for probe in ("def test_save_repeat", "def test_soak", "def summarize", "def main(", "if __name__"):
    print(probe, text.count(probe))
print("lines", len(text.splitlines()))
