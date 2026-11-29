#!/bin/sh
set -eu
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
python3 -IB verification/check_appendix.py proof/PROOF.md > "$work/appendix"
diff -u receipts/appendix-replay.txt "$work/appendix"
python3 -IB verification/independent.py object/witnesses.json > "$work/boards"
diff -u receipts/submitted-replay.txt "$work/boards"
