# Kernel replay of the six appendix pairs

Lean 4.30.0 checks the explicit pairs of orders 8, 9, 10, 12, 13 and 14 in [Finite.lean](Finite.lean). The propositions assert that the transparent Boolean checker `validPair` reduces to true on each actual pair. The six proofs use `decide +kernel` and each printed axiom list contains only `propext`. They use neither native_decide nor an oracle for arithmetic.

A signed plane is given by two nonnegative integers. Bit n·i+j records the sign in physical row i, column j. The checker bounds both integers below 2^(n²), tests that the positive and negative masks are disjoint, and checks the sign changes on each row, column and vertical line. In a scan, a positive entry is allowed exactly when the running level is zero, and a negative entry exactly when it is one. Every line must end at level one. The finite operation checks this simultaneously on many bit positions. Each cube has exactly n planes and contains at least one negative entry. Finally for each plane pair it counts matching-sign and opposite-sign intersections and requires the former to exceed the latter by one. Population count removes the lowest set bit at each step, with fuel n²; an n²-cell plane cannot have more than n² nonzero bits.

The input conversion from the numerically encoded board in witnesses.json is audited Python, separate from Lean. Regeneration and comparison with the checked source guard against hand transcription. A second, independent Python checker reads the letter tables from the manuscript rather than the signed-integer file. The correspondence between the bit specifications and the prose definitions is documented above. A general semantic equivalence theorem for arbitrary board encodings is outside the formal scope.

From this directory run:

```sh
sh replay_finite.sh ../object/witnesses.json
```

The abstract all-orders theorem still invokes the published IMOLS and small-order existence results. The six concrete Lean certificates and the two gluing lemmas in Hole.lean cover separate parts of its proof.
