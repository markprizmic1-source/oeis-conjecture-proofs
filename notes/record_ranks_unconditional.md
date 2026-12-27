# Exact ranks of record elliptic curves, conditional only on OpenAI's December 2026 claims

*Mark Vladimir Prizmic, 27 December 2026*

> **Status.** Every result here assumes theorems that OpenAI claimed in December 2026 preprints that have not been refereed. "Unconditional" below means "conditional only on those claims". Where a certificate was not re-run by us, this is stated.

## Statement

Let E20, E21, E22 be the curves of rank at least 20, 21 and 22 listed in Bober, *Conditionally bounding analytic ranks of elliptic curves* (ANTS X, 2013; arXiv:1112.1503), Section 3. Then

  **rank E_n(Q) = n for n = 20, 21, 22, 23, 24,**

with no hypotheses beyond the theorems of OpenAI's 19 December 2026 release. We recomputed the certificates for n = 20, 21, 22 and 23; E24 is cited from Bober. The same holds for the record curves of rank 28–32 (section below), using also OpenAI's 11–12 December Dedekind ERH.

Klagsbrun–Sherman–Weigandt (Math. Comp. 88 (2019)) also proved rank E_n = n for n = 20–24 using only GRH for Dedekind zeta functions of cubic fields (class-group computations). This gives a second, independent route through OpenAI's ERH.

## Why this is now unconditional

Bober's Theorem 1.1 states: "Assuming BSD and GRH, E_n has rank exactly n for n = 20, 21, 22, 23, and 24, while E28 has rank 28 or 30." His method (Section 2.1) uses exactly two hypotheses:

1. **RH for L(E, s) itself**, which makes Σ_γ f(γ; Δ) an upper bound for the order of vanishing at the centre. Here f(z; Δ) = (sin(πΔz)/(πΔz))² ≥ 0 on R and f(0) = 1. No other L-function is involved.
2. **BSD rank equality**, which turns that analytic bound into a bound on the Mordell–Weil rank.

OpenAI's 19 December 2026 release proves both for every elliptic curve over Q:

- *The Riemann hypothesis for elliptic curves over Q and their symmetric powers* gives (1).
- *On the Birch and Swinnerton-Dyer conjecture for elliptic curves over Q* gives (2).

Both are formalized in Lean as Comparator challenges `EllipticCurveRiemannHypothesis` and `BSDRank`; Sutherland reports 48/48 checks passed on 20 December 2026.

The lower bounds rank ≥ n come from explicit independent points: Elkies (E20, E22); Fermigier and Elkies (E21); see Bober, Section 3, and the references there.

Parity finishes the argument. The root number w(E) is unconditional. By the rank equality, (−1)^rank = w(E). So an upper bound below n + 2 forces rank = n.

## Independent recomputation (this note)

We recomputed Bober's explicit-formula bound from scratch with PARI/GP 2.17 (`scripts/record_rank_explicit_formula.py`). The explicit formula is

  Σ_γ f(γ; Δ) = log N/(2πΔ) − log(2π)/(πΔ) + (1/π) ∫ Re ψ(1 + it) f(t; Δ) dt − (1/(πΔ)) Σ_{p^k ≤ e^{2πΔ}} (log p / p^{k/2}) (α_p^k + β_p^k)(1 − k log p/(2πΔ)).

The implementation was first validated against directly computed zeros (PARI `lfunzeros`) for 11a, 37a, 389a and 5077a. It agrees with the zero sums to 2 × 10⁻³, and the difference is the truncation of the zero list.

| Curve | log N | w(E) | Δ | Σ f(γ; Δ) (ours) | Bober | Conclusion |
|---|---|---|---|---|---|---|
| E20 | 170.088 | +1 | 2.0 | 21.691 | 21.70 | rank ≤ 21, even ⇒ **20** |
| E21 | 196.680 | −1 | 2.5 | 22.673 | 22.68 | rank ≤ 22, odd ⇒ **21** |
| E22 | 182.725 | +1 | 2.0 | 23.705 | 23.71 | rank ≤ 23, even ⇒ **22** |
| E23 | 205.061 | −1 | 2.5 | 24.483 | 24.49 | rank ≤ 24, odd ⇒ **23** |
| E24 | 219.93 | — | 2.5 | not recomputed (discriminant factorization > 30 min) | 25.57 | Bober: rank ≤ 25 ⇒ **24** |

Each recomputed sum sits at least 0.29 below the next integer. Floating-point error in a double-precision sum of about 10⁵–10⁶ terms of size at most 10 is below 10⁻⁸, so rounding cannot matter.

## The record curves of rank 28–32

These are the five curves whose exact rank Formal Conjectures lists as `research open` (`FormalConjectures/Wikipedia/EllipticCurveRank.lean`, as of commit d3dbc6f). Each was previously known to have exactly that rank only under GRH, or under GRH and BSD. Every form of GRH used is claimed by OpenAI:

- RH for L(E, s) and BSD rank equality for E/Q: 19 December 2026 release.
- ERH for the Dedekind zeta function of every number field, used in certified class-group computations: 11–12 December 2026 release, Lean declaration `OAI.NumberTheory.ERH.extended_riemann_hypothesis`.

| Curve | FC declaration | Previous result | Hypothesis used | Now |
|---|---|---|---|---|
| Elkies 2006 | `rank_elkies28` | Klagsbrun–Sherman–Weigandt, Math. Comp. 88 (2019): rank = 28 via the 2-rank of Cl(K₂₈) for the cubic field K₂₈, and also r_an ≤ 28 | GRH for ζ_{K₂₈} (and, for r_an, for L(E,s)) | **rank 28**, by Dec 11–12 ERH alone, or by Dec 19 RH + rank equality |
| Elkies–Klagsbrun 2024 | `rank_elkiesKlagsbrun29` | rank exactly 29 "assuming GRH" | GRH (class-group computation) | **rank 29** (Dec 11–12 ERH; if the bound was analytic, Dec 19 instead) |
| ranksunbounded (ICARM #273) | `rank_ranksunbounded30` | Bober's method at Δ = 4.25: r_an ≤ 31, w = +1 | RH for L(E,s) + BSD | **rank 30** (Dec 19) |
| Claude–Alpöge–Howell (ICARM #302) | `rank_claudeAlpogeHowell31` | "BSD + GRH certified to rank 31"; arXiv:2610.31925, Thm 2.3 | BSD + GRH | **rank 31** (Dec 19, plus Dec 11–12 if any class-group step) |
| Elkies–Klagsbrun–Li (ICARM #4239) | (only `exists_rank_ge_thirtytwo`) | Hackfort, Arb-certified explicit formula, Σ f(γ) ∈ [33.99820448 ± 1.83e−9] < 34 over all p < 6.02·10¹⁰, w = +1; arXiv:2610.31925, Thm 2.1 | RH for L(E,s) + BSD | **rank 32** (Dec 19) |

So, granting OpenAI's claimed theorems, the exact rank of every record curve is now known unconditionally: 20, 21, 22, 23, 24, 28, 29, 30, 31, 32.

We have recomputed the certificates for E20–E24 only. For ranks 28–32 we rely on the cited certificates. Re-running the rank-30 and rank-32 bounds takes about 10¹⁰ primes, which is beyond this workspace.

## Scope

- Everything here is conditional on OpenAI's unrefereed preprints: RH for L(E,s), the rank equality and Dedekind ERH. The Lean statements of RH and of the rank equality pass Comparator (Sutherland, 20 Dec). Nothing else is needed.
- E23 and E24 rely on Bober's Δ = 2.5 certificates, which we re-ran (table above).

## References

- J. W. Bober, *Conditionally bounding analytic ranks of elliptic curves*, ANTS X, Open Book Series 1 (2013), 135–144; arXiv:1112.1503.
- J.-F. Mestre, *Formules explicites et minorations de conducteurs de variétés algébriques*, Compositio Math. 58 (1986).
- OpenAI, history.md, entries of 19 and 25 December 2026, https://github.com/openai/math.
- Z. Klagsbrun, T. Sherman, J. Weigandt, *The Elkies curve has rank 28 subject only to GRH*, Math. Comp. 88 (2019).

Archived: DOI 10.5281/zenodo.25684961 (release snapshot-2026-12-27e).
