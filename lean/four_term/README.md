# Equal sums of like powers from Alpöge's `FourTermEquation` statement (Lean 4 + Mathlib)

`FourTerm.lean` contains, in this order:

1. L. Alpöge's statement file `statements_only/FourTermEquation.lean` (sha256
   `d3f2dd28ba65e089b505f5f7b7d706464e4b41dcfa8828cb2b170cd33820ca2e`), word for word,
   except that the line `theorem statement : Statement := sorry` is removed. Its `OffLines` says: for every
   number field `F`, every `N ≥ 7` with `N ≠ 8`, and every solution of `∑ cᵢ xᵢ^N = 0` (all `cᵢ ≠ 0`) in which
   no two terms cancel, `N · h(x) ≤ h(c⁻¹) + ack(13,28) · Σ_{bad v} log Nv + ack(13, [F:ℚ] + 29) · (1 + log |disc F|)`,
   where `h` is Mathlib's logarithmic (projective) height.
2. Proofs, with no `sorry`, of the following. Throughout, `c ∈ {±1}⁴`.

| Lean name | Statement |
|---|---|
| `core` | over `ℚ`: `N · h(x) ≤ ack 13 30` for every integer solution of `∑ cᵢ xᵢ^N = 0` with no cancelling pair (`7 ≤ N`, `N ≠ 8`) |
| `core_primitive` | the same with `h(x) = log max |xᵢ|` for a primitive vector (Mathlib's `Rat.logHeight_eq_max_abs_of_gcd_eq_one`) |
| `primitive_solutions_finite` | for each `N ≥ 7`, `N ≠ 8`: only finitely many primitive solutions without a cancelling pair |
| `no_solution_large` | if `N · log 2 > ack 13 30`: no integer solution at all without a cancelling pair |
| `lps_four_terms_of_alpoge` | the Lander–Parkin–Selfridge statement of formal-conjectures holds for every `(k, n, m)` with `n + m = 4` and `k · log 2 > ack 13 30` (no solutions exist) |
| `euler_three_of_alpoge` | the case `n = 3` of formal-conjectures' Euler sum-of-powers statement, for `k · log 2 > ack 13 30` |

The definitions `LanderParkinSelfridgeStatement` and `EulerSumOfPowersStatement` repeat word for word the
statements `LanderParkinSelfridge.lander_parkin_selfridge` and
`EulerSumOfPowers.eulers_sum_of_powers_conjecture` of google-deepmind/formal-conjectures (commit `ebeedec`),
and `example … := Iff.rfl` checks that they are the conjunctions, over all `(k, n, m)` resp. `(n, k)`, of
`LPSInstance` resp. `EulerInstance`. We prove those instances with `n + m = 4` resp. `n = 3`, for `k · log 2 > ack 13 30`.

`#print axioms` gives `propext, Classical.choice, Quot.sound` for all four main theorems. Lean v4.33.1,
Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`. Build: `lake env lean FourTerm.lean`.

## What is and is not covered

* Exponents 5, 6 and 8 are not covered (Alpöge's statement excludes them), so the open cases
  `x₁⁵ + x₂⁵ + x₃⁵ = y⁵` (formal-conjectures `lander_parkin_selfridge.variants.five_three`) and the taxicab
  question for fifth powers stay open.
* For `7 ≤ k ≤ ack(13,30)/log 2`, `k ≠ 8`, the result is finiteness of primitive solutions, not their absence.
* `ack 13 30` is an Ackermann value, far beyond any computation, so the "large `k`" results are purely
  existential in practice.
* Everything is conditional on Alpöge's announced theorem, whose proof had not been released when this
  file was written (8 December 2026).

## Credit

That a Bombieri–Lang type statement for diagonal surfaces gives finiteness for these equations is the
expected, standard consequence (compare B. Poonen, *Multivariable polynomial injections on rational
numbers*, Acta Arith. 145 (2010) 123–127, for the same reasoning on `x^n + 3y^n = z^n + 3w^n`). What this file
adds is the machine-checked passage from Alpöge's exact statement over number fields to the exact
formal-conjectures statements over `ℕ`, including the height computation over `ℚ`.
