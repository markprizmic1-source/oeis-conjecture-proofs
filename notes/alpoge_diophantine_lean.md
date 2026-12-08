# Diophantine consequences of Alpöge's statements, with Lean derivations

Paper: [paper/alpoge_diophantine_lean.pdf](../paper/alpoge_diophantine_lean.pdf), version 2 (9 December 2026), 7 pages. PDF sha256 058c94e1baf0b9687ef54b8dcd549c26cd1becf53fa0dee400d9f8ff1ba322c6.

Zenodo: version 2 is [10.5281/zenodo.24983435](https://doi.org/10.5281/zenodo.24983435) (published 8 December 2026, 18:12 UTC); version 1 is [10.5281/zenodo.24982466](https://doi.org/10.5281/zenodo.24982466) (v1 PDF sha256 5ffc167a6b61369dfef95b16cff8aed1107e759bea0ac7dfab0062a302a90ebf); all versions: [10.5281/zenodo.24982465](https://doi.org/10.5281/zenodo.24982465). Version 2 adds Pillai, Brocard–Dąbrowski and non-Wieferich primes.

OEIS: the comment texts for the affected entries (A214618, A078933, A046881, A374418, A347773, A001220, A002064, A050914, A135518, A076427, A189117, A147306, A147639, A147641, A232802, A321883, A305237) are in [oeis_alpoge_comments.md](oeis_alpoge_comments.md).

All results are conditional on L. Alpöge's announced theorems (statements released 7–8 December 2026, proofs not yet public).

| Result | Alpöge statement used | Lean | Target statement |
|---|---|---|---|
| Fermat–Catalan conjecture; every coprime solution has c^k ≤ T^1764, T = 2^2^2^582 | AbcInequalityRationals | [lean/fermat_catalan](../lean/fermat_catalan) | formal-conjectures `FermatCatalanConjecture.fermat_catalan` (FC100OpenSet2) |
| Pillai's conjecture: for a, b, c ≥ 1, finitely many (x, y, m, n) with a·x^n − b·y^m = c, x, y, m, n ≥ 2, (m, n) ≠ (2, 2); explicit bound | AbcInequalityRationals | [lean/pillai](../lean/pillai) | formal-conjectures `Catalan.pillais_conjecture` (FC100OpenSet2), binders and conclusion word for word |
| Weak Hall: \|y² − x³\| > C(ε)·\|x\|^{1/2−ε}, all integers | AbcInequalityRationals | [lean/weak_hall](../lean/weak_hall) | formal-conjectures `Hall.weak_hall_conjecture` (FC100OpenSet2) |
| x! + A = y² has finitely many solutions for every A ≥ 1; the Brocard set {n : n! + 1 is a square} is finite | AbcInequalityRationals | [lean/brocard](../lean/brocard) | the set of formal-conjectures `Erdos398.erdos_398` (its question whether the set is {4, 5, 7} is not decided) |
| Infinitely many primes are not Wieferich primes | AbcInequalityRationals | [lean/non_wieferich](../lean/non_wieferich) | formal-conjectures definitions `IsWieferichPrimeBase`, `IsWieferichPrime`, copied word for word |
| Four-term equal sums of like powers: finitely many primitive solutions for k ≥ 7, k ≠ 8; none for k·log 2 > ack(13,30) | FourTermEquation (OffLines) | [lean/four_term](../lean/four_term) | formal-conjectures LPS (n+m = 4) and Euler (n = 3) instances |
| No polynomial bijection ℚ×ℚ→ℚ; Friedman's injection question answered (x^n + 3y^n, n odd and huge) | FueterPolyaConjecture (NoRatPairing), FueterPolyaExplicit | [lean/polynomial_maps](../lean/polynomial_maps) | formal-conjectures `Mathoverflow21003.mathoverflow_21003` (shown false) |

Not covered: exponents 5, 6, 8 in the four-term results; LPS with n+m ≥ 5; Euler with n ≥ 4; Zagier's x^7 + 3y^7; Beal (only finitely many counterexamples); whether the Brocard set is exactly {4, 5, 7}; infinitely many Wieferich primes.

Credit: abc ⇒ Fermat–Catalan (classical; Granville–Tucker 2002); abc ⇒ Pillai (classical; see Waldschmidt, arXiv:0908.4031); abc ⇒ weak Hall (classical; see Dujella, arXiv:1005.3448; Laniewski–Müller 2026 for all solutions); x! + A = y²: Overholt 1993 (A = 1 under weak Szpiro), Dąbrowski 1996 (unconditional for non-square A, weak abc for square A), so Alpöge's statement adds square A, including Brocard's A = 1; abc ⇒ infinitely many non-Wieferich primes (Silverman 1988; Graves–Murty 2013, Chen–Ding 2017, Ding 2019 in progressions); Bombieri–Lang ⇒ no bijection (Bresciani, Amer. J. Math. 2025); injection under generalized abc / Bombieri–Lang (Cornelissen 1999, Poonen 2010). The Lean derivations from Alpöge's exact statements are new.

Every Lean file compiles with Lean v4.33.1 and Mathlib 0df444a3, contains no `sorry`, and `#print axioms` reports only `propext`, `Classical.choice`, `Quot.sound`.

Version 1 was reviewed by an independent agent on 9 December 2026 (all findings applied). The sections added in version 2 are checked by their Lean proofs, and their citations were checked against the publishers' records.
