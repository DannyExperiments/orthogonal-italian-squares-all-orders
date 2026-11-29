# Reproduce the proof checks

Run `sh verification/replay.sh` at the repository root with standard Python 3.9 or later. The first verifier reads the displayed letters in the public Markdown appendix. The second reads the signed-integer witness tables. Each independently checks all six finite orders, including every line and every signed plane product; the second also tests the published order-five seed, a concrete order-15 completion at the threshold, and eight corrupted or invalid controls. The expected output is in [receipts](receipts/).

Run `cd formalization && sh replay_finite.sh ../object/witnesses.json` for the separate Lean replay. The pinned toolchain is Lean 4.30.0. Six concrete certificates use kernel reduction, and the two gluing lemmas are checked symbolically. The unlimited range of orders follows from the [paper](paper/main.pdf) and its stated existence theorems.

For the file manifest run `sha256sum -c SHA256SUMS.txt`, or `shasum -a 256 -c SHA256SUMS.txt` on macOS.
