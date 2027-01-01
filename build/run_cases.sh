#!/usr/bin/env bash
# Usage: bash build/run_cases.sh CASES...  (runs from the project root)
cd "$(dirname "$0")/.." || exit 1
for c in "$@"; do
  out=$(python3 scripts/test.py --case "$c" 2>&1)
  echo "$out" | grep -E "$c (PASS|FAIL)" | head -1
  echo "$out" | grep -E "FAIL Condition|FAIL [A-Z]" | grep -v "$c PASS" | head -2
done
