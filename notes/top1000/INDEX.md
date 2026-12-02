# Top-1000 OEIS conjecture run (2–3 Dec 2026)

Targets: the 1,000 highest-ranked open OEIS conjectures that were not already proved in open-math-agents or the OEIS Open benchmark (ranking sheet built 2 Dec 2026). Each note below contains the full argument; scripts are in `scripts/top1000/`.

Entries settled in the main run (top-1000 targets plus companion entries): **99** (corrected: 7, disproved: 3, proved: 89). Partial results (not counted): 9.

Bonus entries ranked above 1000 (outside the top-1000 list), settled in the same run: **28** (corrected: 4, disproved: 1, proved: 23). They are listed separately below.

| Note | Entry / result | Status |
|---|---|---|
| [a001250_gladkovskii_cf.md](a001250_gladkovskii_cf.md) | A001250 — S. N. Gladkovskii's conjectural continued fraction (Nov 19 2013) | corrected. As printed, the conjecture refers to an undefined Q(k+1), and it is off by one in the offset. Reading Q as T, the continued fract |
| [a001523_stacks_reid.md](a001523_stacks_reid.md) | A001523 (stacks) — C. Reid's conjecture a(n) - a(n-1) = A342528(n-1): proved | proved, with a bijective step and the crank partial-fraction identity. |
| [a003185_a063164_cusp_dimension.md](a003185_a063164_cusp_dimension.md) | A003185 (and A063164) — R. J. Mathar's conjecture a(n+1) − a(n) = A063164(n+2) | proved. open-math-agents has a Lean statement for this conjecture (`statements/oeis-a003185.lean`), with partial sub-goal proofs (R1.H2, R1. |
| [a005321_a289314_a289315_fishburn_cf.md](a005321_a289314_a289315_fishburn_cf.md) | A005321, A289314, A289315 — Bala's two continued fractions for primitive Fishburn matrices | proved, for every q. Peter Bala conjectured (Jul 2017) two continued fractions for the o.g.f.s of A005321 (q = 2), A289314 (q = 3) and A2893 |
| [a005799_bernoulli_formula.md](a005799_bernoulli_formula.md) | A005799 — Bala's Bernoulli-number formula for the generalized Euler numbers of type 2ⁿ | proved. Peter Bala's "Conjectures" block (Dec 21 2019) contains two statements. The continued fraction for the e.g.f. was later proved by Fu |
| [a010913_janjic_hessenberg.md](a010913_janjic_hessenberg.md) | A010913 — Janjić's Hessenberg-determinant conjecture: proved | proved. It follows from the recurrence a(n) = 6a(n-1) - 2a(n-2), which Sloane proved with PtoRv, together with the standard composition expa |
| [a019952_valianatos_product.md](a019952_valianatos_product.md) | A019952: Valianatos's product equals tan(π/5), not tan(3π/10) | **False as stated**, and corrected below. With a_n + b_n = 10n + 5 (n ≥ 0) the product equals **tan(π/5) = 1/A019952 ≈ 0.72654**. Equivalent |
| [a020748_a048582_pisot.md](a020748_a048582_pisot.md) | A020748 (Pisot T(4,10)) and A048582 (Pisot L(4,9)): the conjectured g.f. and recurrence are proved | proved, with a computer-assisted argument: an exact check over a finite range plus an explicit tail bound. The entries warn that conjectured |
| [a024283_tangent_cf.md](a024283_tangent_cf.md) | A024283 — Bala's conjectural continued fraction: proved | proved. Contracting Bala's fraction gives a J-fraction, and the same J-fraction comes from the classical Stieltjes–Rogers S-fraction for the |
| [a025358_four_positive_squares.md](a025358_four_positive_squares.md) | A025358: even numbers that are a sum of 4 positive squares in exactly 2 ways | Proved below (computer-assisted). OMA has a statement (oeis-a025358.lean) but no proof. |
| [a026010_recurrence.md](a026010_recurrence.md) | A026010 — Mathar's conjectural recurrence: proved | proved. Reflection gives a three-binomial formula, so the sequence is hypergeometric on each parity class, and the recurrence reduces to one |
| [a028362_heine_sfraction.md](a028362_heine_sfraction.md) | A028362 — Bala's S-fraction for the self-dual code counts: proved | proved. It is the case c = 0, b = 1 of Heine's continued fraction; a self-contained proof is below. |
| [a038505_pascal_quarters.md](a038505_pascal_quarters.md) | A038505 — Dement's conjectured identity: proved | proved, using roots-of-unity filters. |
| [a054120_mcgarvey_conj2.md](a054120_mcgarvey_conj2.md) | A054120 — McGarvey's second conjecture: proved (assuming the first, proved by R. J. Hendel in 2015) | proved, given conjecture 1, which R. J. Hendel's comment in the entry proves. |
| [a055615_abel_sum_disproof.md](a055615_abel_sum_disproof.md) | A055615 — McGarvey's Abel-limit conjectures are false | both are disproved. With x = 1/b and x = b respectively, the two conjectures say the same thing: F(t) := Σ_{n≥1} n μ(n) e^{−nt} → −12 as t → |
| [a062747_recurrence.md](a062747_recurrence.md) | A062747 — Bala's conjectural recurrence: proved | proved, by direct algebra on the explicit sum. |
| [a062870_displacement_values.md](a062870_displacement_values.md) | A062870: the total displacement takes exactly the even values 0, 2, …, 2⌊n²/4⌋ | **Proved.** For n ≥ 1, D takes exactly the values 0, 2, 4, …, 2⌊n²/4⌋ on S_n. So both statements hold. The maximum ⌊n²/2⌋ is the classical b |
| [a063019_scambler_dyck.md](a063019_scambler_dyck.md) | A063019 — Scambler's interpretation (Dyck paths whose ascents have length ≡ 0 or 1 mod 4): proved | proved. |
| [a090238_lists_of_permutations.md](a090238_lists_of_permutations.md) | A090238 — Bala's conjectural o.g.f. and continued fraction: proved | proved. Both of Bala's claims (May 27 2017) follow from the combinatorial definition and Euler's continued fraction. |
| [a090494_a092143_padic_products.md](a090494_a092143_padic_products.md) | A090494 and A092143 — Bala's conjectured prime factorizations | both proved by elementary counting. The related A092287 (including the rectangle case) and A129454 already have Lean proofs in Open Math Age |
| [a094294_recurrence.md](a094294_recurrence.md) | A094294 — Mathar's homogeneous recurrence: proved | proved, by eliminating the inhomogeneous term. |
| [a097042_fine_numbers_bala.md](a097042_fine_numbers_bala.md) | A097042 — Bala's conjectural g.f. for twice Fine's numbers L(n) | proved (Peter Bala's conjecture of Feb 19 2021). It follows from two formulas that the OEIS already lists without proof (V. Jovovic's g.f. f |
| [a098384_hook_factorizations.md](a098384_hook_factorizations.md) | A098384 (and A098348) — Bala's conjectural formulas | all four formulas Bala lists as conjectural in A098384 (Apr 20 2012) hold. So does his conjectural formula in A098348. |
| [a103905_vandermonde_sum.md](a103905_vandermonde_sum.md) | A103905 — Bala's formula as a sum of squared Vandermonde determinants | corrected. As printed, the formula fails: with the entry's indexing (k ≥ 0, row 1 = 1, 2, 3, …) the sum is 0 whenever k < n, yet T(2,1) = 6. |
| [a104977_somos_cfraction.md](a104977_somos_cfraction.md) | A104977 — Somos's continued fraction with coefficients (−1)^{A090678(n+1)} | proved (Michael Somos's conjecture, Jan 03 2013). |
| [a120078_hydrogen_ogf.md](a120078_hydrogen_ogf.md) | A120078 and A027451: the denominators A(n) = (lcm(1..n)/n)² | - 1 and 2 are **proved**. |
| [a120778_a141244_catalan_partial_sums.md](a120778_a141244_catalan_partial_sums.md) | A120778 and A141244 — numerators of Σ C(k)/4^k | proved. The conjectural formula a(n) = A141244(2n+2) = A141244(2n+3) (G. Martin 2014, corrected by M. F. Hasler) is true. So is A. Hernandez |
| [a122835_planar_topologies.md](a122835_planar_topologies.md) | A122835 — Reshetnikov's conjectured closed form | proved. Below we also prove the recurrence in %F, which the entry states without proof. |
| [a136092_usp6_moments_weiner.md](a136092_usp6_moments_weiner.md) | A136092 — Weiner's sum formula and recurrence for the USp(6) trace moments | both of Weiner's conjectures (May 2016) are proved. Open Math Agents has a Lean statement (`statements/oeis-a136092.lean`) but no proof. |
| [a136577_hankel_hfraction.md](a136577_hankel_hfraction.md) | A136577 (and A136576, A086616) — the conjectured Hankel transform | proved, but the main identity is prior art. The A136576/A136577 Hankel identity also has a formal Lean proof in open-math-agents (`proofs/oe |
| [a138155_nondecreasing_peaks.md](a138155_nondecreasing_peaks.md) | A138155 — Bala's conjectural g.f.: proved | proved, by a direct decomposition of paths with nondecreasing peaks. |
| [a139544_same_primes.md](a139544_same_primes.md) | A139544: forms x² + nxy + y² and x² + my² representing the same primes | Proved below. |
| [a154146_pell.md](a154146_pell.md) | A154146 — the conjectured recurrence and g.f.: proved | proved. The generalized Pell equation has exactly two solution classes (by Nagell's bound), and they interleave. |
| [a163940_divergent_series_triangle.md](a163940_divergent_series_triangle.md) | A163940 — Bala's explicit formula and row recurrence | partial. Bala's conjectural explicit formula (Jul 2013) and his row-polynomial recurrence are proved here. His third observation, that the r |
| [a163945_bivariate_gf.md](a163945_bivariate_gf.md) | A163945 — Bala's conjectural g.f. sqrt(1+t)/(1+(1-4x)t)^(3/2): proved | proved. This is a signed binomial transform. |
| [a171814_bivariate_gf.md](a171814_bivariate_gf.md) | A171814 — Bala's conjectural bivariate g.f.: proved | proved. This is a binomial convolution. |
| [a173102_partitions_sum.md](a173102_partitions_sum.md) | A173102 — Barker's formulas and Hurt's double sum: proved | proved. |
| [a176848_compositions.md](a176848_compositions.md) | A176848 — Barker's conjectural g.f.: proved | proved, using the standard composition g.f. |
| [a186433_inverse_square_triangle.md](a186433_inverse_square_triangle.md) | A186433 — Bala's conjectural e.g.f. for the inverse of the "squares" triangle A186432: proved | proved. The e.g.f. is the unique solution of the linear equation that says the matrix product is the identity. |
| [a188288_lunar_divisors.md](a188288_lunar_divisors.md) | A188288: lunar (base 2) divisors of 2ⁿ − 3, Sloane's generating function | Proved below for all n ≥ 3. The cases n = 1, 2 are conventions and match the series. |
| [a189628_morphism_table.md](a189628_morphism_table.md) | A189628: the table of fifteen (3,3) morphisms — every identification checked | **Corrected and settled.** |
| [a194530_rigid_interval_posets.md](a194530_rigid_interval_posets.md) | A194530: rigid interval posets with 2 maximal elements | Both forms are proved below. The proof combines a short functional-equation computation with the identity F₁ = F₃ of Andrews–Jelínek ("On q- |
| [a195442_a195443_mod4_catalan.md](a195442_a195443_mod4_catalan.md) | A195442 and A195443 — all of Hanna's conjectures | all conjectures in both entries are proved: |
| [a203246_ogf.md](a203246_ogf.md) | A203246 — Bala's conjectural o.g.f.: proved | proved. Both sides are quasi-polynomials of period 2 and degree <= 4. |
| [a204021_charpoly.md](a204021_charpoly.md) | A204021 — Bala's three conjectures (o.g.f., explicit coefficients, link with A211957): proved | proved, from a determinant recurrence obtained by one row and one column operation. |
| [a204217_consecutive_parts.md](a204217_consecutive_parts.md) | A204217 — Pol's conjecture (total number of parts in partitions into consecutive parts): proved | proved, by reading off the g.f. |
| [a208730_a208731_a208732_torus_knot_sfractions.md](a208730_a208731_a208732_torus_knot_sfractions.md) | A208730, A208731, A208732 — Bala's S-fractions for Hikami's sequences b_n(5), b_n(7), b_n(9) | proved (all three conjectured S-fractions, Peter Bala, Mar 01 2012). The case p = 3 is A079144, which Bala proved; the argument below covers |
| [a211898_3adic_valuation.md](a211898_3adic_valuation.md) | A211898 — the conjectured 3-adic valuation | proved. |
| [a215041_real_cyclotomic_discriminant.md](a215041_real_cyclotomic_discriminant.md) | A215041: n^δ(n)/disc(C(n,x)) for the minimal polynomial of 2cos(π/n) | All three are proved below from standard facts about cyclotomic fields. (OMA has a formal statement, oeis-a215041.lean, but no proof yet.) |
| [a215594_cf_theta_quotient.md](a215594_cf_theta_quotient.md) | A215594 — Bala's observations on the continued fractions of A(1/(2m)) | proved, for all four explicit claims (Peter Bala, Jun 10 2025). The general remark that these expansions "may be predictable" is made precis |
| [a224928_triangular_pairs_powers_of_two.md](a224928_triangular_pairs_powers_of_two.md) | A224928: T(x) + T(y) = 2^n — conjecture 1 proved, conjecture 2 reduced | - **Partial.** Conjecture 1 is proved below. |
| [a226513_meixner_sfraction.md](a226513_meixner_sfraction.md) | A226513 rows (A226515, A226738, A226739, A226740): Bala's S-fractions — proved | proved for every row n >= 0 at once. The rows are moment sequences of the negative binomial (Meixner) distribution with c = 1/2, and the cla |
| [a235140_israel_formula.md](a235140_israel_formula.md) | A235140: a(n) = (2n+7)/3 when every prime factor of n is ≡ 1 (mod 3) | Proved below. |
| [a249457_a249458_curvature_denominators.md](a249457_a249458_curvature_denominators.md) | A249457, A249458: the curvature denominators are 7·3^n and 3·7^n | Both are proved below. |
| [a254048_identity.md](a254048_identity.md) | A254048 — "a(n) = A126760(A139391(n))": proved | proved. The entry calls this a conjecture and says the proof "should be easy"; it is. |
| [a256037_a256038_brauer_idempotents.md](a256037_a256038_brauer_idempotents.md) | A256037 (proved) and A256038 (data corrected) — idempotents in R-classes of the Brauer monoid |  |
| [a259557_harmonic_binomial_sum.md](a259557_harmonic_binomial_sum.md) | A259557 — Bala's harmonic-number sum for binomial(4n-1, 2n): proved | proved, by differentiating a generalized Chu–Vandermonde identity. |
| [a260333_triboard_diagonals.md](a260333_triboard_diagonals.md) | A260333 / A260334: the 4th and 5th diagonals of the brook triangle | **Proved.** |
| [a260844_tower_discriminants_r5.md](a260844_tower_discriminants_r5.md) | A260844: a(n)² divides a(n+1) (start r = 5) | Proved for every n ≥ 0. The proof is the one written for A260481 (start r = 1), in `a260481_tower_discriminants.md`. It works unchanged for  |
| [a260876_m_shape_recurrence.md](a260876_m_shape_recurrence.md) | A260876: Hadjicostas's recurrence and closed formula for m-shape set partitions | **Proved** (both, for every m ≥ 1). The Maple and Mathematica programs in the entry already compute the array with recurrence 2, so this als |
| [a266489_hanna_divisibility.md](a266489_hanna_divisibility.md) | A266489: divisibility conjectures for [x^n] A(x/A(x)^n) = 0 | Both are proved below. |
| [a267090_square_rows.md](a267090_square_rows.md) | A267090 — the three conjectures: proved (the first one, read in its evident sense) | proved. These are direct binary computations. |
| [a267482_gaussian_chebyshev.md](a267482_gaussian_chebyshev.md) | A267482 — the general Gaussian-polynomial conjecture | proved. The general-m conjecture stated in the entry is a direct consequence of the q-binomial theorem. Baruchel's conjecture was already pr |
| [a272102_elliptic_F_recurrence.md](a272102_elliptic_F_recurrence.md) | A272102: recurrence for the Taylor coefficients of F(m, φ) | - The recurrence, the boundary values and the t(h,1) formula are proved below. |
| [a272266_a272267_a272398_unions.md](a272266_a272267_a272398_unions.md) | A272266, A272267, A272398 — unions of figurate numbers: all conjectured formulas proved | proved. In each case the union is an exact quasi-polynomial in n, so the conjectured g.f.s, recurrences and closed forms all hold. |
| [a276469_cyclotomic_mod_n.md](a276469_cyclotomic_mod_n.md) | A276469 — cyclotomic values C_m(k) mod m: all conjectures settled (conjecture 2 is false as stated; corrected version proved) | settled in full. |
| [a277410_hanna_column_gf.md](a277410_hanna_column_gf.md) | A277410 — Hanna's column-g.f. conjecture | proved, including the degree claim. Hanna's remark that the top coefficient of P(k,x) is A059332(k+1) holds up to the sign (−1)^k. Open Math |
| [a279840_3adic_valuation.md](a279840_3adic_valuation.md) | A279840: the 3-adic valuation of n![x^n] exp(∫₀ˣ e^{t²} dt) | Both conjectures are proved below. The proof also gives the exact residue of a(n)/3^{⌊(n+6)/9⌋} mod 3. |
| [a281000_catalan_triangle.md](a281000_catalan_triangle.md) | A281000 — three conjectures for T(n,k) = C(2n+1,2k+1)·Catalan(n-k): (1) and (3) proved; (2) proved after correcting its indexing | - (1) proved; |
| [a292042_euler_real_part.md](a292042_euler_real_part.md) | A292042 — Bala's conjectural g.f. for Re((ix;x)_inf): proved | proved, using Euler's identity at z = i. |
| [a294115_hanna_reversion_log.md](a294115_hanna_reversion_log.md) | A294115: Hanna's conjectures on exp(Σ L(n)xⁿ/n) with Σ L(n)xⁿ/n! = Reversion(log G) | Both are proved below. |
| [a295738_residues_legendre.md](a295738_residues_legendre.md) | A295738: residues mod 24 and Legendre symbols | Both are proved below, for every term that exists. Whether the sequence is infinite is a separate question that the conjectures don't addres |
| [a298826_twin_prime_dirichlet.md](a298826_twin_prime_dirichlet.md) | A298826 (and A298825) — the closed form behind the conjectures | settled. The entry lists conjectures by D. Suteu, M. Granvik, R. Oudra, S. F. Clark, V. Kotesovec and W. Schulte, and A298825 repeats one of |
| [a305756_roots_of_j.md](a305756_roots_of_j.md) | A305756: integrality of (q·(j(q) + b))^{1/f(b)} | Proved below. |
| [a320591_euler_identity.md](a320591_euler_identity.md) | A320591 — Bala's conjectural o.g.f. for Prod (1 + x^k/(1+x)^k): proved | proved. It is Euler's identity, after the substitution y = x/(1+x). |
| [a325173_squares.md](a325173_squares.md) | A325173 — Barker's formula and Spezia's e.g.f.: proved | proved, by an elementary factorization. |
| [a325686_strict_compositions.md](a325686_strict_compositions.md) | A325686 — Barker's conjectured g.f. and recurrence | proved. Barker (May 2019) conjectured a g.f. and a recurrence of order 9; Cariboni confirmed them for n ≤ 5000. |
| [a328078_conant_left_half.md](a328078_conant_left_half.md) | A328078 / A328079: the left half of the Conant gasket is the previous generation | **Partial.** |
| [a334596_symmetric_xor_triangles.md](a334596_symmetric_xor_triangles.md) | A334596 — rotationally symmetric XOR-triangles | the conjectured formula is proved. It reads a(1) = 2; a(n) = 0 if n = 2^k + 1; otherwise a(n) = 2^{A008611(n−4)}. |
| [a340883_periodicity_mod_m.md](a340883_periodicity_mod_m.md) | A340883 — periodicity modulo m: conjecture 1 is false as stated, conjecture 2 is true | - **Conjecture 1** says a(n) mod m is eventually periodic, with pre-period 0 or 1 and minimal period dividing φ(m). It is **disproved**: for |
| [a341920_simple_strong_triangulations_pentagon.md](a341920_simple_strong_triangulations_pentagon.md) | A341920 — simple strong triangulations of a pentagon: Bala's closed form | proved (both of Peter Bala's conjectures, Feb 06 2022). The proof uses Tutte's census of strong triangulations (the formula in A341856 / A34 |
| [a348484_four_grids.md](a348484_four_grids.md) | A348484: no two chosen squares two steps apart in a row or column | Proved below. |
| [a348567_symmetric_sandpiles.md](a348567_symmetric_sandpiles.md) | A348567: fully symmetric recurrent sandpiles, a(n)² = b(n)·2^{A030451(n)} | Proved below. The proof also establishes J. Guillochon's product formula for a(n) (Nov 2026). |
| [a376628_nu_mock_theta.md](a376628_nu_mock_theta.md) | A376628 — Bala's conjectural g.f. via the mock theta function nu: proved | proved (telescoping plus a first-order q-difference equation). |
| [a377979_pentagonal_halves.md](a377979_pentagonal_halves.md) | A377979 — both of Bala's conjectures: proved, with a closed form for the series | proved. The series is the even part, in p = q^(1/2), of (1+p)(p;p)_inf. So the exponents are the numbers ceil(g/2), where g runs over the ge |
| [a398189_v2_schenker_sums.md](a398189_v2_schenker_sums.md) | A398189 — the conjectured 2-adic valuations of generalized Schenker sums | proved. This covers all four listed cases. The case n odd, k ≡ 14 (mod 16) is excluded in the entry itself. |

## Bonus items (rank > 1000)

| Note | Entry / result | Status |
|---|---|---|
| [a000071_a349948_strong_divisibility.md](a000071_a349948_strong_divisibility.md) | A000071 and A349948: Bala's strong-divisibility conjectures for a(k^n) | Both conjectures proved. They follow from the classical fact that the orbit of 0 under an integer polynomial is a strong divisibility sequen |
| [a005411_qed_continued_fraction.md](a005411_qed_continued_fraction.md) | A005411: the conjectured continued fraction is the odd part of the Stieltjes fraction | **Proved.** The ingredients are close to P. Bala's 2022 comment in the entry, which gives the Stieltjes fraction via Stokes's theorem and it |
| [a007106_odd_degree_trees.md](a007106_odd_degree_trees.md) | A007106: the e.g.f. of odd-degree trees, as a series reversion and as an x-adic limit | **Proved** (both). |
| [a059970_nim_factorials.md](a059970_nim_factorials.md) | A059970: nim-factorials at 2^n − 1 and 2^n + 2^(n−1) − 1 | Both are proved below for all n ≥ 1. |
| [a082582_nonnesting_graphs.md](a082582_nonnesting_graphs.md) | A082582: maximal graphs without weakly nesting edges | **Proved.** The proof also establishes A. Heinz's comment that a(n) counts the lattice paths from (0,0) to (n,n) with steps (1,k) and (k,1), |
| [a098411_hankel_determinants.md](a098411_hankel_determinants.md) | A098411: Hankel determinants of 1/√(1 − 16x + 48x²) | As written, the comment is **false for every n ≥ 9**. The correct evaluation is |
| [a119537_denumerant_determinants.md](a119537_denumerant_determinants.md) | A119537: the denumerant determinants vanish for every n ≥ 8 | **Proved.** |
| [a122249_hankel_numerators.md](a122249_hankel_numerators.md) | A122249: numerators of the Hankel transform of 1/(2n+1) are 4^A122247(n) | **Proved.** |
| [a153641_swiss_knife_ogf.md](a153641_swiss_knife_ogf.md) | A153641: Bala's conjectural o.g.f. for the Swiss-Knife polynomials | **Proved.** We also found an index slip in the entry's %F definition, described at the end. |
| [a161800_theta_quadrasection.md](a161800_theta_quadrasection.md) | A161800: the vanishing quadrasections and the theta quotient | **Proved.** |
| [a173238_shifted_partition_triangles.md](a173238_shifted_partition_triangles.md) | A173238: Adamson's conjectures on the shifted partition triangles | **Proved** (both). |
| [a187968_complement.md](a187968_complement.md) | A187968: "complement (conjectured) of A098021" holds by the current definitions | **Proved**, trivially. |
| [a205497_zigzag_columns.md](a205497_zigzag_columns.md) | A205497 family (zig-zag Eulerian numbers): column g.f.s, ratio limits, and two formula typos | A205495 proved; A205496 g.f. corrected (2 coefficients); A205497 Conj. 5.4 corrected (sign of x^14); rest prior art. |
| [a221834_frozen_compositions.md](a221834_frozen_compositions.md) | A221834: the "frozen single 1" interpretation fails at n = 8 | **Disproved.** The interpretation agrees with the data for n ≤ 7 and fails for every n from 8 to 16. The first counterexample is n = 8, wher |
| [a232820_gaussian_square_sums.md](a232820_gaussian_square_sums.md) | A232820: Im Σ (a+bi)^{4n} = 0 | Proved below, together with three companion identities. |
| [a260481_tower_discriminants.md](a260481_tower_discriminants.md) | A260481: a(n)² divides a(n+1) | Proved below, for every n ≥ 0. As a by-product, every a(n) is odd, because 2 is inert in each field. |
| [a276472_modified_pascal.md](a276472_modified_pascal.md) | A276472: the 35 conjectured relations of the modified Pascal triangle | - **34 of the 35 relations are proved.** **Relation 8 is false as printed.** It should read T(2n,n+1) − T(2n,n) = A026671(**n−2**) for n ≥ 2 |
| [a285160_a285164_morphism_frequencies.md](a285160_a285164_morphism_frequencies.md) | A285160, A285161, A285163, A285164: a(n)/n → 2 | Proved below for all four. |
| [a298300_typeD_motzkin.md](a298300_typeD_motzkin.md) | A298300: the algebraic equation for type-D Motzkin numbers | **Proved.** |
| [a336244_two_row_subdivisions.md](a336244_two_row_subdivisions.md) | A336244: the coefficient conjectures for subdivisions of a two-row grid | **Proved** (all four). |
| [a342645_major_index_diagonals.md](a342645_major_index_diagonals.md) | A342645: the diagonals of the stable major-index triangle | **Proved** (all of them). |
| [a350520_compositional_squares.md](a350520_compositional_squares.md) | A350520: compositional squares over F₂ — the odd case | - **Odd case proved** for every n ≥ 1. |
| [a361190_wedge_excursions.md](a361190_wedge_excursions.md) | A361190: the excursion exponent is 1 + π/arctan(√2) | Kotesovec's conjecture is proved. The proof applies Denisov and Wachtel's local limit theorem for random walks in cones. As a corollary, the |
