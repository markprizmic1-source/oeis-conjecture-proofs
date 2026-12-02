# Top-1000 OEIS conjecture run (2–3 Dec 2026)

Targets: the 1,000 highest-ranked open OEIS conjectures that were not already proved in open-math-agents or the OEIS Open benchmark (ranking sheet built 2 Dec 2026). Each note below contains the full argument; scripts are in `scripts/top1000/`.

Entries settled so far: **57** (corrected: 4, proved: 53). Partial results (not counted): 3.

| Note | Entry / result | Status |
|---|---|---|
| [a001250_gladkovskii_cf.md](a001250_gladkovskii_cf.md) | A001250 — S. N. Gladkovskii's conjectural continued fraction (Nov 19 2013) | corrected. As printed, the conjecture refers to an undefined Q(k+1), and it is off by one in the offset. Reading Q as T, the continued fract |
| [a001523_stacks_reid.md](a001523_stacks_reid.md) | A001523 (stacks) — C. Reid's conjecture a(n) - a(n-1) = A342528(n-1): proved | proved, with a bijective step and the crank partial-fraction identity. |
| [a005321_a289314_a289315_fishburn_cf.md](a005321_a289314_a289315_fishburn_cf.md) | A005321, A289314, A289315 — Bala's two continued fractions for primitive Fishburn matrices | proved, for every q. Peter Bala conjectured (Jul 2017) two continued fractions for the o.g.f.s of A005321 (q = 2), A289314 (q = 3) and A2893 |
| [a005799_bernoulli_formula.md](a005799_bernoulli_formula.md) | A005799 — Bala's Bernoulli-number formula for the generalized Euler numbers of type 2ⁿ | proved. Peter Bala's "Conjectures" block (Dec 21 2019) contains two statements. The continued fraction for the e.g.f. was later proved by Fu |
| [a010913_janjic_hessenberg.md](a010913_janjic_hessenberg.md) | A010913 — Janjić's Hessenberg-determinant conjecture: proved | proved. It follows from the recurrence a(n) = 6a(n-1) - 2a(n-2), which Sloane proved with PtoRv, together with the standard composition expa |
| [a020748_a048582_pisot.md](a020748_a048582_pisot.md) | A020748 (Pisot T(4,10)) and A048582 (Pisot L(4,9)): the conjectured g.f. and recurrence are proved | proved, with a computer-assisted argument: an exact check over a finite range plus an explicit tail bound. The entries warn that conjectured |
| [a024283_tangent_cf.md](a024283_tangent_cf.md) | A024283 — Bala's conjectural continued fraction: proved | proved. Contracting Bala's fraction gives a J-fraction, and the same J-fraction comes from the classical Stieltjes–Rogers S-fraction for the |
| [a026010_recurrence.md](a026010_recurrence.md) | A026010 — Mathar's conjectural recurrence: proved | proved. Reflection gives a three-binomial formula, so the sequence is hypergeometric on each parity class, and the recurrence reduces to one |
| [a028362_heine_sfraction.md](a028362_heine_sfraction.md) | A028362 — Bala's S-fraction for the self-dual code counts: proved | proved. It is the case c = 0, b = 1 of Heine's continued fraction; a self-contained proof is below. |
| [a038505_pascal_quarters.md](a038505_pascal_quarters.md) | A038505 — Dement's conjectured identity: proved | proved, using roots-of-unity filters. |
| [a054120_mcgarvey_conj2.md](a054120_mcgarvey_conj2.md) | A054120 — McGarvey's second conjecture: proved (assuming the first, proved by R. J. Hendel in 2015) | proved, given conjecture 1, which R. J. Hendel's comment in the entry proves. |
| [a062747_recurrence.md](a062747_recurrence.md) | A062747 — Bala's conjectural recurrence: proved | proved, by direct algebra on the explicit sum. |
| [a063019_scambler_dyck.md](a063019_scambler_dyck.md) | A063019 — Scambler's interpretation (Dyck paths whose ascents have length ≡ 0 or 1 mod 4): proved | proved. |
| [a090238_lists_of_permutations.md](a090238_lists_of_permutations.md) | A090238 — Bala's conjectural o.g.f. and continued fraction: proved | proved. Both of Bala's claims (May 27 2017) follow from the combinatorial definition and Euler's continued fraction. |
| [a094294_recurrence.md](a094294_recurrence.md) | A094294 — Mathar's homogeneous recurrence: proved | proved, by eliminating the inhomogeneous term. |
| [a097042_fine_numbers_bala.md](a097042_fine_numbers_bala.md) | A097042 — Bala's conjectural g.f. for twice Fine's numbers L(n) | proved (Peter Bala's conjecture of Feb 19 2021). It follows from two formulas that the OEIS already lists without proof (V. Jovovic's g.f. f |
| [a103905_vandermonde_sum.md](a103905_vandermonde_sum.md) | A103905 — Bala's formula as a sum of squared Vandermonde determinants | corrected. As printed, the formula fails: with the entry's indexing (k ≥ 0, row 1 = 1, 2, 3, …) the sum is 0 whenever k < n, yet T(2,1) = 6. |
| [a120778_a141244_catalan_partial_sums.md](a120778_a141244_catalan_partial_sums.md) | A120778 and A141244 — numerators of Σ C(k)/4^k | proved. The conjectural formula a(n) = A141244(2n+2) = A141244(2n+3) (G. Martin 2014, corrected by M. F. Hasler) is true. So is A. Hernandez |
| [a136577_hankel_hfraction.md](a136577_hankel_hfraction.md) | A136577 (and A136576, A086616) — the conjectured Hankel transform | proved. Three claims are settled: |
| [a138155_nondecreasing_peaks.md](a138155_nondecreasing_peaks.md) | A138155 — Bala's conjectural g.f.: proved | proved, by a direct decomposition of paths with nondecreasing peaks. |
| [a154146_pell.md](a154146_pell.md) | A154146 — the conjectured recurrence and g.f.: proved | proved. The generalized Pell equation has exactly two solution classes (by Nagell's bound), and they interleave. |
| [a163945_bivariate_gf.md](a163945_bivariate_gf.md) | A163945 — Bala's conjectural g.f. sqrt(1+t)/(1+(1-4x)t)^(3/2): proved | proved. This is a signed binomial transform. |
| [a171814_bivariate_gf.md](a171814_bivariate_gf.md) | A171814 — Bala's conjectural bivariate g.f.: proved | proved. This is a binomial convolution. |
| [a173102_partitions_sum.md](a173102_partitions_sum.md) | A173102 — Barker's formulas and Hurt's double sum: proved | proved. |
| [a176848_compositions.md](a176848_compositions.md) | A176848 — Barker's conjectural g.f.: proved | proved, using the standard composition g.f. |
| [a186433_inverse_square_triangle.md](a186433_inverse_square_triangle.md) | A186433 — Bala's conjectural e.g.f. for the inverse of the "squares" triangle A186432: proved | proved. The e.g.f. is the unique solution of the linear equation that says the matrix product is the identity. |
| [a203246_ogf.md](a203246_ogf.md) | A203246 — Bala's conjectural o.g.f.: proved | proved. Both sides are quasi-polynomials of period 2 and degree <= 4. |
| [a204021_charpoly.md](a204021_charpoly.md) | A204021 — Bala's three conjectures (o.g.f., explicit coefficients, link with A211957): proved | proved, from a determinant recurrence obtained by one row and one column operation. |
| [a204217_consecutive_parts.md](a204217_consecutive_parts.md) | A204217 — Pol's conjecture (total number of parts in partitions into consecutive parts): proved | proved, by reading off the g.f. |
| [a208730_a208731_a208732_torus_knot_sfractions.md](a208730_a208731_a208732_torus_knot_sfractions.md) | A208730, A208731, A208732 — Bala's S-fractions for Hikami's sequences b_n(5), b_n(7), b_n(9) | proved (all three conjectured S-fractions, Peter Bala, Mar 01 2012). The case p = 3 is A079144, which Bala proved; the argument below covers |
| [a226513_meixner_sfraction.md](a226513_meixner_sfraction.md) | A226513 rows (A226515, A226738, A226739, A226740): Bala's S-fractions — proved | proved for every row n >= 0 at once. The rows are moment sequences of the negative binomial (Meixner) distribution with c = 1/2, and the cla |
| [a254048_identity.md](a254048_identity.md) | A254048 — "a(n) = A126760(A139391(n))": proved | proved. The entry calls this a conjecture and says the proof "should be easy"; it is. |
| [a259557_harmonic_binomial_sum.md](a259557_harmonic_binomial_sum.md) | A259557 — Bala's harmonic-number sum for binomial(4n-1, 2n): proved | proved, by differentiating a generalized Chu–Vandermonde identity. |
| [a267090_square_rows.md](a267090_square_rows.md) | A267090 — the three conjectures: proved (the first one, read in its evident sense) | proved. These are direct binary computations. |
| [a272266_a272267_a272398_unions.md](a272266_a272267_a272398_unions.md) | A272266, A272267, A272398 — unions of figurate numbers: all conjectured formulas proved | proved. In each case the union is an exact quasi-polynomial in n, so the conjectured g.f.s, recurrences and closed forms all hold. |
| [a276469_cyclotomic_mod_n.md](a276469_cyclotomic_mod_n.md) | A276469 — cyclotomic values C_m(k) mod m: all conjectures settled (conjecture 2 is false as stated; corrected version proved) | settled in full. |
| [a281000_catalan_triangle.md](a281000_catalan_triangle.md) | A281000 — three conjectures for T(n,k) = C(2n+1,2k+1)·Catalan(n-k): (1) and (3) proved; (2) proved after correcting its indexing | - (1) proved; |
| [a292042_euler_real_part.md](a292042_euler_real_part.md) | A292042 — Bala's conjectural g.f. for Re((ix;x)_inf): proved | proved, using Euler's identity at z = i. |
| [a298826_twin_prime_dirichlet.md](a298826_twin_prime_dirichlet.md) | A298826 (and A298825) — the closed form behind the conjectures | settled. The entry lists conjectures by D. Suteu, M. Granvik, R. Oudra, S. F. Clark, V. Kotesovec and W. Schulte, and A298825 repeats one of |
| [a320591_euler_identity.md](a320591_euler_identity.md) | A320591 — Bala's conjectural o.g.f. for Prod (1 + x^k/(1+x)^k): proved | proved. It is Euler's identity, after the substitution y = x/(1+x). |
| [a325173_squares.md](a325173_squares.md) | A325173 — Barker's formula and Spezia's e.g.f.: proved | proved, by an elementary factorization. |
| [a341920_simple_strong_triangulations_pentagon.md](a341920_simple_strong_triangulations_pentagon.md) | A341920 — simple strong triangulations of a pentagon: Bala's closed form | proved (both of Peter Bala's conjectures, Feb 06 2022). The proof uses Tutte's census of strong triangulations (the formula in A341856 / A34 |
| [a376628_nu_mock_theta.md](a376628_nu_mock_theta.md) | A376628 — Bala's conjectural g.f. via the mock theta function nu: proved | proved (telescoping plus a first-order q-difference equation). |
| [a377979_pentagonal_halves.md](a377979_pentagonal_halves.md) | A377979 — both of Bala's conjectures: proved, with a closed form for the series | proved. The series is the even part, in p = q^(1/2), of (1+p)(p;p)_inf. So the exponents are the numbers ceil(g/2), where g runs over the ge |
