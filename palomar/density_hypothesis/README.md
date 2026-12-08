# Palomar package: the Density Hypothesis for ζ from the Riemann Hypothesis

This directory is a self-contained Lean project in the layout of the [Palomar registry](https://palomar-registry.org/). It uses Lean v4.36.0 and Mathlib v4.36.0, and every file has a `module` header.

- [Challenge.lean](Challenge.lean) is the statement file to audit. It holds two definitions copied verbatim from [formal-conjectures](https://github.com/google-deepmind/formal-conjectures) and two theorem statements:
  - `DensityFromRH.zeroCount_half_le`, unconditional: for every ε > 0 there is C with N(1/2, T) ≤ C·T^(1+ε) for T ≥ 2.
  - `DensityFromRH.density_hypothesis_of_RH`, the Density Hypothesis assuming Mathlib's `RiemannHypothesis`. Its conclusion is formal-conjectures' `DensityHypothesis.density_hypothesis_zeta_zeros`, word for word.
- [Solution.lean](Solution.lean) proves both statements from the development in [DensityFromRH/Basic.lean](DensityFromRH/Basic.lean).
- [comparator.json](comparator.json) names the declarations that must match. [formalization.yaml](formalization.yaml) holds the metadata.

The repository's root licence ([../../LICENSE](../../LICENSE), MIT) covers this directory.

The proof is the same as the Lean v4.33.1 version in [../../lean/density_hypothesis](../../lean/density_hypothesis), ported to Lean v4.36.0 with three small changes.

To check it:

```text
lake exe cache get
lake build
```

The build has no `sorry` outside `Challenge.lean`. `#print axioms` gives only `propext`, `Classical.choice` and `Quot.sound` for both Solution theorems.
