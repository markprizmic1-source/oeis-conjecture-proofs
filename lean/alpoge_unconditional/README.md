# Unconditional versions of the Alpöge-conditional results (15 December 2026)

On 7 December 2026 L. Alpöge published 41 Lean statements without proofs. Several results in this
repository were proved in Lean *from* those statements (`lean/four_term`, `lean/erdos52`,
`lean/serre_uniformity`) or stated with explicit hypotheses (`lean/erdos782`). On 12 December
Alpöge sent A. Sutherland the Lean proofs; Sutherland posted them on 14 December, reporting that all
41 statements are proved, with Lean's three standard axioms, and that the checks do not settle
whether the statements say what is intended.

This folder discharges the hypotheses with those proofs. Each `project-NN/Mark/` folder is added
as an extra library to Alpöge's `project-NN` (Lean v4.34.1, Mathlib `d13f23b7`), taken from the
unmodified mirror [Deicyde/alpoge-dec14](https://github.com/Deicyde/alpoge-dec14) at commit
`e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92` (checked by its author against Sutherland's SHA-256 list).
Every statement file our code relies on was compared with the copy used in the conditional version:
they are identical up to blank lines.

| Project | Alpöge theorem used | Our theorem | Conclusion |
|---|---|---|---|
| project-12 | `w532850.w765667 : FourTermEquation.Statement` | `FourTermUnconditional.lps_four_terms`, `euler_three`, `primitive_solutions_finite`, `no_solution_large` | four-term equal sums of like powers (as in `lean/four_term`) |
| project-03 | `w574923.w765667 : ErdosSzemeredi.Statement` | `Erdos52Unconditional.erdos_52`, `many_fold` | Erdős #52 in the exact form of formal-conjectures' `Erdos52.erdos_52`; m-fold version |
| project-07 | `w041520.w765667 : SerreUniformityRatAbove (2^2^161)` | `SerreUnconditional.serre_uniformity` | formal-conjectures' `SerreUniformity.serre_uniformity`, **still assuming** the classical CM classification (`CMClassification`, not in Mathlib) |
| project-04 | `w823025.w765667 : UniformBombieriLang.Statement` | `Erdos782Unconditional.erdos_782_parts_ii_false`, `cube_dim_le_unconditional` | Erdős #782 (ii) is **false**: the negation of formal-conjectures' `erdos_782.parts.ii`; every Hilbert cube in the squares with nonzero generators has dimension ≤ ack(23,7)+4 |

## Erdős #782 (ii): what is new

`lean/erdos782` reduced the question to two hypotheses: a uniform bound for integer points on
`y² = (x²+a₁)(x²+a₂)(x²+a₁+a₂)`, and Fermat's theorem on four squares in progression. Both are now
removed. The new files (project-04/Mark):

* `FunctionFieldDeriv.lean` — for `K = k(x, y)` with `x` transcendental and `y² = f(x)`
  (characteristic 0): a `k`-derivation `D` with `D x = 1` (via `k[X] → K` formally étale and
  `Ω[K⁄k] ≃ K ⊗ Ω[k[X]⁄k]`), and `x` is a transcendence basis.
* `HyperellipticGT.lean` — `y² = f(x)`, `f` monic separable of degree 6, is of general type in
  the sense of Alpöge's `UniformBombieriLang.BirationalTypes.GeneralType` (`g = 1/y`, `m = 1`): the
  forms `dx/y` and `x dx/y` are regular at every valuation ring containing `k`.
* `HyperellipticCount.lean` — from `UniformBombieriLang.Count` (with `k = ℂ`, `σ = 6`, `t = ∅`,
  `K = ℚ`): such a curve has at most `ack 23 7` points with rational coordinates.
* `Erdos782Reduction.lean` — the earlier reduction (`lean/erdos782/Erdos782.lean`), unchanged.
* `Erdos782.lean` — the main case from the first bound; the degenerate case (all generators equal)
  from the curve `y² = x(x+1)⋯(x+5)` instead of Fermat; reduction of arbitrary nonzero generators to
  positive ones; the negation of `erdos_782.parts.ii`, all from `UniformBombieriLang.Statement`.
* `Erdos782Unconditional.lean` — the same with Alpöge's proof.

The conditional theorem `Erdos782Unconditional.not_erdos_782_parts_ii` (from the statement alone)
compiles against Mathlib and the statement file only: axioms `propext, Classical.choice, Quot.sound`.

The mathematics of the reduction is Cilleruelo–Granville's (Lang's conjecture ⇒ uniform bound);
the uniform bound is Alpöge's theorem. Part (i) of #782 is not addressed here.

## Building

`scripts/build.sh <project> <module>` fetches the project from the mirror, adds `Mark/`, runs
`lake exe cache get`, `lake build Mark.<module>` (which compiles the needed part of Alpöge's
project), and checks `#print axioms`. The workflow `.github/workflows/alpoge-unconditional.yml`
runs the four builds on GitHub's runners.
