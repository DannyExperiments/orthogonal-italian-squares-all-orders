# Two orthogonal non-Latin Italian squares in every order from five onward

[![Repository verification](https://github.com/DannyExperiments/orthogonal-italian-squares-all-orders/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/orthogonal-italian-squares-all-orders/actions/workflows/verify.yml)
[![Exact Italian-square replay](https://github.com/DannyExperiments/orthogonal-italian-squares-all-orders/actions/workflows/replay.yml/badge.svg)](https://github.com/DannyExperiments/orthogonal-italian-squares-all-orders/actions/workflows/replay.yml)
[![Partial Lean verification](https://github.com/DannyExperiments/orthogonal-italian-squares-all-orders/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/orthogonal-italian-squares-all-orders/actions/workflows/lean.yml)
[![PDF build](https://github.com/DannyExperiments/orthogonal-italian-squares-all-orders/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/orthogonal-italian-squares-all-orders/actions/workflows/pdf.yml)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24640238-blue)](https://doi.org/10.5281/zenodo.24640238)

**For every integer n ≥ 5, there are two orthogonal Italian squares of order n, each containing a negative entry.** This answers both alternatives in Problem 8.1 of Ernst, Lia, O’Brien, Sheekey and Zumbrägel. In their definition an Italian square is a signed cube whose nonzeros alternate along every line, beginning and ending with +1. Orthogonality means that each symbol plane of one cube has signed inner product one with each symbol plane of the other.

[Paper with complete witness tables (PDF)](paper/main.pdf) · [Full proof and appendix](proof/PROOF.md) · [LaTeX source](paper/main.tex) · [Original question](https://arxiv.org/html/2606.25884v1#S8)

## How a small signed pair gives all larger orders

Take an ordinary incomplete orthogonal Latin pair with a shared five-by-five hole. Its exterior supplies every ordered symbol pair except those with both symbols in the hole alphabet. Fill the common hole with the two signed order-five squares of Ernst et al. Their inner products supply exactly the missing pairs, and their negative entries survive. Relabel the hole rows, columns and symbols first, so all three directions of alternation retain their order.

![The signed contributions at order 15: both hole symbols use three cells of the filling, whereas a pair involving an outside symbol is supplied by one exterior cell](figures/guide.gif)

For the displayed order-15 example, planes 1 and 2 meet with contributions +1 at (2,2), −1 at (3,3), and +1 at (5,4). Their sum is one. For planes 1 and 6 the only contribution is +1 at (11,6), outside the hole. [Illustrated guide and offline controls](figures/README.md)

The incomplete-MOLS existence theorem supplies the common order-five hole at every n ≥ 15. Published examples cover 5, 6, 7 and 11. The appendix supplies pairs at 8, 9, 10, 12, 13 and 14. These six finite boards passed 4,524 line checks and 754 signed plane products. The order-13 existence conclusion also follows from the earlier [fixed-diamond theorem](https://doi.org/10.5281/zenodo.24639736). The unrestricted result allows both members of the pair to vary with n.

[Replay the certificates](REPRODUCIBILITY.md) · [Lean scope](formalization/README.md) · [Claims and evidence](CLAIMS_EVIDENCE_MATRIX.md) · [Prior work](audits/PRIORITY.md) · [AI disclosure](AI_DISCLOSURE.md)

Internally reviewed, not peer reviewed.
