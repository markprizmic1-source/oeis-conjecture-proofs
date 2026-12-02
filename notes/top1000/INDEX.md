# Top-1000 OEIS conjecture run (2–3 Dec 2026)

Targets: the 1,000 highest-ranked open OEIS conjectures that were not already proved in open-math-agents or the OEIS Open benchmark (ranking sheet built 2 Dec 2026). Each note below contains the full argument; scripts are in `scripts/top1000/`.

Entries settled so far: **17** (corrected: 1, proved: 16).

| Note | Entry / result | Status |
|---|---|---|
| [a028362_heine_sfraction.md](a028362_heine_sfraction.md) | A028362 — Bala's S-fraction for the self-dual code counts: proved | proved. It is the case c = 0, b = 1 of Heine's continued fraction; a self-contained proof is below. |
| [a062747_recurrence.md](a062747_recurrence.md) | A062747 — Bala's conjectural recurrence: proved | proved, by direct algebra on the explicit sum. |
| [a090238_lists_of_permutations.md](a090238_lists_of_permutations.md) | A090238 — Bala's conjectural o.g.f. and continued fraction: proved | proved. Both of Bala's claims (May 27 2017) follow from the combinatorial definition and Euler's continued fraction. |
| [a163945_bivariate_gf.md](a163945_bivariate_gf.md) | A163945 — Bala's conjectural g.f. sqrt(1+t)/(1+(1-4x)t)^(3/2): proved | proved. This is a signed binomial transform. |
| [a171814_bivariate_gf.md](a171814_bivariate_gf.md) | A171814 — Bala's conjectural bivariate g.f.: proved | proved. This is a binomial convolution. |
| [a203246_ogf.md](a203246_ogf.md) | A203246 — Bala's conjectural o.g.f.: proved | proved. Both sides are quasi-polynomials of period 2 and degree <= 4. |
| [a204021_charpoly.md](a204021_charpoly.md) | A204021 — Bala's three conjectures (o.g.f., explicit coefficients, link with A211957): proved | proved, from a determinant recurrence obtained by one row and one column operation. |
| [a226513_meixner_sfraction.md](a226513_meixner_sfraction.md) | A226513 rows (A226515, A226738, A226739, A226740): Bala's S-fractions — proved | proved for every row n >= 0 at once. The rows are moment sequences of the negative binomial (Meixner) distribution with c = 1/2, and the cla |
| [a259557_harmonic_binomial_sum.md](a259557_harmonic_binomial_sum.md) | A259557 — Bala's harmonic-number sum for binomial(4n-1, 2n): proved | proved, by differentiating a generalized Chu–Vandermonde identity. |
| [a276469_cyclotomic_mod_n.md](a276469_cyclotomic_mod_n.md) | A276469 — cyclotomic values C_m(k) mod m: all conjectures settled (conjecture 2 is false as stated; corrected version proved) | settled in full. |
| [a320591_euler_identity.md](a320591_euler_identity.md) | A320591 — Bala's conjectural o.g.f. for Prod (1 + x^k/(1+x)^k): proved | proved. It is Euler's identity, after the substitution y = x/(1+x). |
| [a325173_squares.md](a325173_squares.md) | A325173 — Barker's formula and Spezia's e.g.f.: proved | proved, by an elementary factorization. |
| [a376628_nu_mock_theta.md](a376628_nu_mock_theta.md) | A376628 — Bala's conjectural g.f. via the mock theta function nu: proved | proved (telescoping plus a first-order q-difference equation). |
