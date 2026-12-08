# The Density Hypothesis for ζ from the Riemann Hypothesis (Lean 4, Palomar layout)

This branch holds only a self-contained Lean project in the layout of the [Palomar registry](https://palomar-registry.org/), with Lean v4.36.0 and Mathlib v4.36.0. Every Lean file has a `module` header. The rest of the repository is on the `main` branch.

- [Challenge.lean](Challenge.lean) is the statement file to audit. It holds two definitions copied verbatim from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures) and two theorem statements:
  - `DensityFromRH.zeroCount_half_le` holds unconditionally: for every ε > 0 there is C with N(1/2, T) ≤ C·T^(1+ε) for T ≥ 2.
  - `DensityFromRH.density_hypothesis_of_RH` is the Density Hypothesis, assuming Mathlib's `RiemannHypothesis`. Its conclusion is formal-conjectures' `DensityHypothesis.density_hypothesis_zeta_zeros`, word for word.
- [Solution.lean](Solution.lean) proves both statements from [DensityFromRH/Basic.lean](DensityFromRH/Basic.lean).
- [comparator.json](comparator.json) names the declarations that must match. [formalization.yaml](formalization.yaml) holds the metadata. [LICENSE](LICENSE) is MIT.

Proof outline: on RH there are no zeros with Re ρ > 1/2. The bound N(1/2, T) = O(T log T) comes from Jensen's inequality (Mathlib's `AnalyticOnNhd.sum_divisor_le`) applied to the alternating zeta function η(s) = (1 − 2^(1−s)) ζ(s) on the discs |s − (2 + j i)| ≤ 8/5.

To check it:

```text
lake exe cache get
lake build
```

The build has no `sorry` outside `Challenge.lean`. `#print axioms` gives only `propext`, `Classical.choice` and `Quot.sound` for both Solution theorems.
