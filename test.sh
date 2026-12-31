#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
python3 -m py_compile lift.py check.py imports.py
python3 -c 'import lift; lift.sources(lift.ROOT / ".private")'
gcc -O2 -std=gnu11 -DHLE_BOUNDED_MEMORY -I.private/include probe.c -o .private/probe
.private/probe
echo "Synthetic guest-memory checks passed"
