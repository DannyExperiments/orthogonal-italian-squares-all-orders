# Independent audit of Problem 8.1

**Mathematical verdict: pass (high confidence).** For every integer n≥5, a pair of orthogonal Italian squares exists with a negative entry in each member. This gives affirmative answers to both questions in Problem 8.1, since the condition that neither square be Latin implies that they are not both Latin. The first member is free to vary. The fixed-diamond classification addresses another question in the same section. [Ernst et al., §§7–8](https://arxiv.org/html/2606.25884v1#S8)

## Reconstructing the general step

Use an incomplete orthogonal Latin pair with a common h-by-h block of empty cells and designated hole symbols in each alphabet. Row, column and alphabet names can be chosen before filling: take the hole rows and columns first, and place the hole symbols first in each of the two symbol orders. Ordinary Latin lines in the exterior contain at most a single positive for each symbol, hence prefill relabeling does not harm their alternation. The signed fills themselves are embedded in their specified order.

Fix one cube. On a hole row, the exterior supplies all symbols outside the hole exactly once and none of the hole symbols. For a hole symbol the signed entries along that row consequently form exactly the corresponding filling row followed by zeros; for an outside symbol there is exactly one positive. On an outside row the cube retains its previous Latin data and the same check holds for columns. At an exterior cell there is a single symbol; at a hole cell the vertical signs are those of the filling followed by zeros. Thus the cube is Italian. Every inherited negative survives because the two regions of cells are disjoint.

For two hole symbols a,b the superposition of the exterior excludes their ordered pair; the sum of products is exactly the filling product one. If either symbol is outside, at least one filling plane is zero inside, while the exterior includes the ordered pair once. Thus all n² products equal one. The argument only needs existence of the incomplete pair and a signed pair of size h.

I inspected the definition and Theorem 1.2 on the actual journal page 176. In the source notation IMOLS(v,h) means two mutually orthogonal incomplete squares and its existence criterion includes equality v=3h. The single exception is (6,1). For h=5 the conclusion covers every n≥15. This published dependency is attributed there to Heinrich and Zhu. Ernst et al. Theorem 7.7 at multiplier one provides n in {5,6,7,11}, including the common signed filler at order 5. [Colbourn and Zhu, pp. 175–176](https://ajc.maths.uq.edu.au/pdf/12/ajc-v12-p175.pdf#page=2) · [Ernst et al., Theorem 7.7](https://arxiv.org/html/2606.25884v1#S7)

## Fresh finite verification

The independent verifier parses the human-readable letter cells directly from the six appendix boards in Proof.md. It validates shape, symbol range and absence of duplicate symbols per cell; reconstructs the signed cube; tests the explicit alternating word in all row, column and vertical lines; requires at least one negative in each member; and calculates each full integer dot product of the two planes. A one-entry mutation is rejected. The algorithm never uses the seeds, trade parameters, search code or a supplied verifier. The six witnesses certify existence without any completeness requirement for the original search.

| n | Negative entries, first and second | Signed lines checked | Products checked |
|---|---|---:|---:|
| 8 | 4, 3 | 384 | 64 |
| 9 | 4, 4 | 486 | 81 |
| 10 | 5, 3 | 600 | 100 |
| 12 | 6, 4 | 864 | 144 |
| 13 | 6, 5 | 1,014 | 169 |
| 14 | 5, 5 | 1,176 | 196 |
| Total | | 4,524 | 754 |

All products were exactly one. Run `python3 -IB verification/check_appendix.py proof/PROOF.md` from the repository root. [Standalone checker](../verification/check_appendix.py) · [Exact replay output](../receipts/appendix-replay.txt)
