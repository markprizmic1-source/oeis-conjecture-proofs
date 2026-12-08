# The Density Hypothesis for ζ, from the Riemann Hypothesis (Lean)

[DensityFromRH.lean](DensityFromRH.lean) proves `density_hypothesis_of_RH`:

```lean
theorem density_hypothesis_of_RH (hRH : RiemannHypothesis) (ε : ℝ) (hε : 0 < ε) :
    ∃ C : ℝ, 0 < C ∧ ∀ σ T : ℝ, 1 / 2 ≤ σ → σ ≤ 1 → 2 ≤ T →
      (DensityHypothesis.zetaZeroCount σ T : ℝ) ≤ C * T ^ (2 * (1 - σ) + ε)
```

The conclusion is the statement of `DensityHypothesis.density_hypothesis_zeta_zeros` in [formal-conjectures](https://github.com/google-deepmind/formal-conjectures), word for word. It is recorded there as open (`research open`) at commit ebeedec and still at 456aa8e (8 December 2026, 19:06 UTC). `zetaZeroCount σ T` is the number of zeros ρ of ζ, counted with multiplicity, with σ ≤ Re ρ ≤ 1 and 0 < Im ρ ≤ T.

The hypothesis is Mathlib's `RiemannHypothesis`. L. Alpöge's Lean proof of it was released on 20 November 2026 (<https://github.com/leanprover-community/riemann-hypothesis>) and certified by the Lean FRO and the Mathlib Initiative; formal-conjectures marks `RiemannHypothesis.riemannHypothesis` solved. Together the two give the Density Hypothesis.

## What is proved here

- **Unconditional zero count** (`zeroCount_half_le`). For every ε > 0 there is C with N(1/2, T) ≤ C·T^(1+ε) for T ≥ 2. The proof goes through `zeroCount_le`, which gives N(1/2, T) ≤ (⌊T + 1/2⌋ + 1)·log((T + 5)K/m₀)/log(19/16), i.e. O(T log T). It uses Jensen's inequality (Mathlib's `AnalyticOnNhd.sum_divisor_le`) for the alternating zeta function η(s) = Σ (−1)^(n−1) n^(−s) on the discs |s − (2 + j i)| ≤ 8/5, j = 0, 1, …, ⌊T + 1/2⌋:
  - |η(s)| ≤ K|s| for Re s ≥ 1/10, because |(2k+1)^(−s) − (2k+2)^(−s)| ≤ |s|(2k+1)^(−Re s − 1). The same bound gives analyticity on Re s > 0.
  - |η(2 + it)| ≥ m₀ = (2 − π²/6)/2 > 0.
  - η = (1 − 2^(1−s))ζ on Re s > 1 (Dirichlet series), and hence on Re s > 0, Im s > 0 (identity theorem). So each zero of ζ in the counted region is a zero of η of at least the same order: the factor does not vanish for Re s < 1, and ζ has no zeros on Re s = 1.
- **RH ⇒ DH.** On RH there are no zeros with Re ρ > 1/2, so N(σ, T) = 0 for σ > 1/2. At σ = 1/2 the zero count gives the exponent 1 + ε = 2(1 − σ) + ε.

## Credit

RH ⇒ Density Hypothesis, and N(T) = O(T log T) (Riemann–von Mangoldt), are classical. Jensen's formula and inequality in Mathlib are due to S. Kebekus and coauthors. The Riemann Hypothesis is Alpöge's. What is new is the formal proof of the formal-conjectures statement.

## Checking

The file copies `Complex.zeroCountOn` (with three of its lemmas) and `DensityHypothesis.zetaZeroCount` verbatim from formal-conjectures (`FormalConjecturesForMathlib/NumberTheory/RiemannZetaZeros.lean`, `FormalConjectures/Wikipedia/DensityHypothesis.lean`).

Built with Lean v4.33.1 and Mathlib 0df444a3 (`lake build`, or `lake env lean DensityFromRH.lean`). The file has no `sorry`. `#print axioms` reports only `propext`, `Classical.choice` and `Quot.sound` for both `zeroCount_half_le` and `density_hypothesis_of_RH`.

A port to Lean v4.36.0 and Mathlib v4.36.0, in the layout of the Palomar registry (Challenge, Solution, comparator and metadata files, `module` headers), is in [../../palomar/density_hypothesis](../../palomar/density_hypothesis).
