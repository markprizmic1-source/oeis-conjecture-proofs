# Four generalized Fermat equations whose GRH hypothesis is now discharged

Mark Vladimir Prizmic, 29 December 2026 · archived at [doi:10.5281/zenodo.25756309](https://doi.org/10.5281/zenodo.25756309)

## Statement

**Theorem.** The following equations have no non-trivial primitive integer solutions other than those listed:

1. x² + y³ = z¹¹: the only primitive solutions are the trivial ones (±1, 0, 1), ±(0, 1, 1), (±1, −1, 0) and the Catalan solutions (±3, −2, 1).
2. x⁵ + y⁵ = z¹¹ and x⁵ + y⁵ = z¹³: no non-trivial primitive solutions.
3. x⁷ + y⁷ = z¹¹: no non-trivial primitive solutions.

Each of these was proved earlier **assuming the Generalized Riemann Hypothesis**:

- (1) is Theorem 7.1 of N. Freitas, B. Naskręcki and M. Stoll, *The generalized Fermat equation with exponents 2, 3, n* (arXiv:1703.05058).
- (2) and (3) are Theorem 3 of S. R. Dahmen and S. Siksek, *Perfect powers expressible as sums of two fifth or seventh powers* (arXiv:1309.4030).

In both papers GRH is used for one thing only: to certify class groups and unit groups of specific number fields in a 2-Selmer (descent) computation. Computer algebra systems compute these unconditionally up to a bound, and GRH for the Dedekind zeta function of the field (Bach's bound) guarantees that the bound is large enough. So what is needed is GRH for Dedekind zeta functions of number fields, the extended Riemann hypothesis (ERH):

- Freitas–Naskręcki–Stoll say that GRH "is only used to verify the correctness of the computation of the class groups of five specific number fields of degree 36" (Section 7, after Theorem 7.1). These are the cubic extensions L_E = K_E(θ), θ a root of 4x³ − 4x² − 40x − 79, of the degree-12 fields K_E for E ∈ {54a1, 96a1, 864a1, 864b1, 864c1} (Section 7.2, Table 5).
- Dahmen–Siksek use GRH only for the class and unit group data behind the 2-Selmer rank bounds of Section 5. Their Section 5.3 says the remaining unconditional input is the triviality of the class groups of L₁₁ = Q(t), t²² + 2t¹¹ − 4 = 0, and L₁₃ = Q(t), t²⁶ + 22t¹³ − 4 = 0; the unit groups are easy to check.

## Why the hypothesis is now discharged

ERH, for every number field, is the Lean theorem `OAI.NumberTheory.ERH.extended_riemann_hypothesis` in OpenAI's openai/math repository (preprint of 11 December 2026). We compiled it on 13 December 2026; it uses only the standard axioms (propext, Classical.choice, Quot.sound). It is not refereed.

A second, independent route: the anonymous Lean library constantterm/gln (commit `9924a353b`, 29 December 2026) proves GRH for all automorphic L-functions of GL_n over number fields together with automorphy of Galois representations (`Results.grandRiemann`, `Results.galois_to_automorphic`). The Dedekind zeta function of a number field is a product of Artin L-functions, so this also gives ERH. Independent checks of gln are still in progress (math.mit.edu/~drew/gln: 4 of 8 passed, none failed, as of 29 December 06:34 UTC). We rely on the OpenAI theorem; gln is a cross-check.

With ERH, Bach's bound is valid for every number field. So the class group and unit group computations in both papers are correct, and their conditional theorems become unconditional, given the OpenAI Lean proof. ∎

## What we did and did not check

- We read the hypothesis statements in both papers and confirmed that GRH enters only through class and unit group certification.
- We did not rerun either paper's Magma computations. We also did not try to certify the degree-22, -26 and -36 class groups directly (with PARI's `bnfcertify`, for example). For fields this large that is not feasible.
- Nothing here is refereed. If OpenAI's ERH proof were found to be wrong, these results would revert to conditional.

## Prior art

Web searches on 29 December 2026 found no other claim that these four equations are now solved unconditionally.

## References

- N. Freitas, B. Naskręcki, M. Stoll, *The generalized Fermat equation with exponents 2, 3, n*, arXiv:1703.05058.
- S. R. Dahmen, S. Siksek, *Perfect powers expressible as sums of two fifth or seventh powers*, arXiv:1309.4030.
- E. Bach, *Explicit bounds for primality testing and related problems*, Math. Comp. 55 (1990), 355–380.
- OpenAI, openai/math, `OAI.NumberTheory.ERH.extended_riemann_hypothesis` (preprint, 11 December 2026).
- constantterm/gln, https://github.com/constantterm/gln (commit 9924a353b78b2920c20fdf585ae0e302d6206451).
