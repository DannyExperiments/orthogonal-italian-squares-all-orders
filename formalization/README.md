# Formal verification

Six explicit finite pairs are checked by Lean 4.30.0 kernel reduction in [Finite.lean](Finite.lean). Each theorem verifies two signed Italian cubes and every required plane product via bit masks. Each depends only on propext. [Witness encoding and formal scope](FINITE_SCOPE.md)

[Hole.lean](Hole.lean) separately proves two supporting statements used in the unbounded part. The sign word survives padding with zeros; the interior and exterior contributions for an ordered plane pair sum to one given their complementary support values. The article proves those support hypotheses from the definition of incomplete MOLS, with published existence dependencies.

From this directory run `sh replay_finite.sh ../object/witnesses.json`. It regenerates and compares the finite theorem source, invokes the kernel on both files, and compares the axiom reports in receipts/. No mathlib package is required.
