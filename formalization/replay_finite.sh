#!/bin/sh
set -eu
data=${1:?Provide the path to witnesses.json}
tempdir=$(mktemp -d)
trap 'rm -rf "$tempdir"' EXIT
python3 -IB generate_finite.py "$data" "$tempdir/Finite.lean"
cmp Finite.lean "$tempdir/Finite.lean"
lean -DwarningAsError=true Finite.lean > "$tempdir/axioms.txt"
diff -u ../receipts/finite-axioms.txt "$tempdir/axioms.txt"
lean -DwarningAsError=true Hole.lean > "$tempdir/hole.txt"
diff -u ../receipts/hole-axioms.txt "$tempdir/hole.txt"
