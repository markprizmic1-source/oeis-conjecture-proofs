# Fermat–Catalan, weak Hall, equal sums of like powers, and polynomial maps ℚ×ℚ→ℚ from Alpöge's statements

Paper: [paper/alpoge_diophantine_lean.pdf](../paper/alpoge_diophantine_lean.pdf) (9 December 2026). Zenodo: [10.5281/zenodo.24982466](https://doi.org/10.5281/zenodo.24982466) (all versions: 10.5281/zenodo.24982465). PDF sha256 5ffc167a6b61369dfef95b16cff8aed1107e759bea0ac7dfab0062a302a90ebf.

All results are conditional on L. Alpöge's announced theorems (statements released 7–8 December 2026, proofs not yet public).

| Result | Alpöge statement used | Lean | Target statement |
|---|---|---|---|
| Fermat–Catalan conjecture; every coprime solution has c^k ≤ T^1764, T = 2^2^2^582 | AbcInequalityRationals | [lean/fermat_catalan](../lean/fermat_catalan) | formal-conjectures `FermatCatalanConjecture.fermatCatalanConjecture` (FC100OpenSet2) |
| Weak Hall: \|y² − x³\| > C(ε)·\|x\|^{1/2−ε}, all integers | AbcInequalityRationals | [lean/weak_hall](../lean/weak_hall) | formal-conjectures `Hall.weak_hall_conjecture` (FC100OpenSet2) |
| Four-term equal sums of like powers: finitely many primitive solutions for k ≥ 7, k ≠ 8; none for k·log 2 > ack(13,30) | FourTermEquation (OffLines) | [lean/four_term](../lean/four_term) | formal-conjectures LPS (n+m = 4) and Euler (n = 3) instances |
| No polynomial bijection ℚ×ℚ→ℚ; Friedman's injection question answered (x^n + 3y^n, n odd and huge) | FueterPolyaConjecture (NoRatPairing), FueterPolyaExplicit | [lean/polynomial_maps](../lean/polynomial_maps) | formal-conjectures `Mathoverflow21003.mathoverflow_21003` (shown false) |

Not covered: exponents 5, 6, 8 in the four-term results; LPS with n+m ≥ 5; Euler with n ≥ 4; Zagier's x^7 + 3y^7; Beal (only finitely many counterexamples).

Credit: abc ⇒ Fermat–Catalan (classical; Granville–Tucker 2002), abc ⇒ weak Hall (classical; see Dujella, arXiv:1005.3448; Laniewski–Müller 2026 for all solutions), Bombieri–Lang ⇒ no bijection (Bresciani, Amer. J. Math. 2025), injection under generalized abc / Bombieri–Lang (Cornelissen 1999, Poonen 2010). The Lean derivations from Alpöge's exact statements are new.

Reviewed by an independent agent on 9 December 2026 (all findings applied; the weak Hall section was added after that review and is checked by its Lean proof).
