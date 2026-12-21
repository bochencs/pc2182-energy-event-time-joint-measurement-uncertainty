#!/usr/bin/env bash
set -euo pipefail
shasum -a 256 -c SHA256SUMS.txt
for s in check_pointer.py check_general.py; do
  python3 -B "$s" > "${s%.py}.replay.log"
  diff -u "${s%.py}.log" "${s%.py}.replay.log"
  rm -f "${s%.py}.replay.log"
done
echo "REPLAY PASS: both PC-2182 standard-library verification scripts matched byte-for-byte."
