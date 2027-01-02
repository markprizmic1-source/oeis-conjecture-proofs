# Proofs and disproofs of OEIS conjectures

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25755294.svg)](https://doi.org/10.5281/zenodo.25755294)

Archived on Zenodo: snapshot of 1 Jan 2027 with the near-Euclidean colorings paper, https://doi.org/10.5281/zenodo.25890682. Earlier: snapshot of 31 Dec 2026 with the Chabauty–Kim and Navier–Stokes papers, https://doi.org/10.5281/zenodo.25856028. Earlier: snapshot of 29 Dec 2026 with Poonen N = 6 and A286885, https://doi.org/10.5281/zenodo.25755294. Earlier: snapshot of 17 Dec 2026 with A186705(25), https://doi.org/10.5281/zenodo.25303514; snapshot of 13 Dec 2026 with the unconditional Lean proofs, https://doi.org/10.5281/zenodo.25134529; snapshot 2 with the complete Lean proofs, https://doi.org/10.5281/zenodo.24973749 (first snapshot, same day: https://doi.org/10.5281/zenodo.24971377)

**13 Dec 2026: unconditional versions.** OpenAI's Lean proof of the *abc* conjecture ([openai/math](https://github.com/openai/math), 12 Dec 2026) turns the *abc*-conditional results here into unconditional Lean theorems: **Erdős #373 (the full problem: finitely many solutions of n! = a₁!⋯a_k!)**, Erdős #935 (i, iii), #367 (i), #137, #977 (n!+1); Fermat–Catalan; Pillai; weak Hall; infinitely many non-Wieferich primes; Brocard/Dąbrowski. See [lean/openai_unconditional](lean/openai_unconditional/README.md).

**20 Dec 2026: A399997(18) = 133, computer-assisted.** At most 133 distinct differences among 18 marks in {0,...,153}. The lower bound is proved by an explicit set. The upper bound rests on an exhaustive search of 291 billion steps that has not been fully reproduced by an independent program. The OEIS lists terms through a(17). See [notes/a399997-18-marks](notes/a399997-18-marks/README.md).

**17 Dec 2026: A186705(25) = 72, conditional.** At most 72 unit distances among 25 points in the plane, provided the intermediate graph counts of the published 23- and 24-point searches cover every case. The OEIS lists terms only through a(21), and the best published upper bound is 78. Includes a checker that reruns in about 20 seconds and a review. See [notes/a186705-unit-distance-25](notes/a186705-unit-distance-25/README.md). Zenodo: https://doi.org/10.5281/zenodo.25303514.

**15 Dec 2026: checks of OpenAI's Beal and Erdős–Mollin–Walsh preprints.** Computer checks, not proofs: the repunit claim behind their Nagell–Ljunggren result (Theorem 8.1) for x ≤ 100, 12 ≤ n ≤ 36, and no powerful triples with step 1 or 2 below 10¹⁴. See [notes/openai385_checks.md](notes/openai385_checks.md).

Proofs, counterexamples and corrections for open conjectures recorded in the [On-Line Encyclopedia of Integer Sequences](https://oeis.org). Every result comes with a written argument and a script that checks it against the OEIS data.

**Author:** Mark Vladimir Prizmic. The proofs and computer checks were produced with the assistance of Claude (Anthropic). Nothing here has been refereed.

| | Entries | Details |
|---|---|---|
| **Conjectures disproved** | 34 | [docs/disproved.md](docs/disproved.md) |
| **New proofs** (no earlier proof found) | 921 | [docs/catalog.md](docs/catalog.md#new-proofs) |
| Continued fractions, generating functions and recurrences | 168 | [docs/continued-fractions.md](docs/continued-fractions.md) (150 write-ups; partial results and re-derivations of earlier proofs are labelled there and not counted) |
| Longer results with papers | about 100 | [docs/highlights.md](docs/highlights.md) · [papers](docs/papers.md) |
| Misprints found in OEIS formulas | 39 | [docs/errata.md](docs/errata.md) |
| Independent proofs of results already proved elsewhere | 304 | [docs/catalog.md](docs/catalog.md#independent-proofs-of-known-results) |

## Conjectures disproved

Each of these was stated on an OEIS page and is false. [disproved.md](docs/disproved.md) gives a one-line check for each counterexample, and a proof of the statement that is actually true.

| Entry | Conjecture | Counterexample |
|---|---|---|
| [A065126](https://oeis.org/A065126) | Hasler: σ₂(m²) ≡ 3 (mod 10) iff a prime ≡ ±1 (mod 10) divides m | m = 121 |
| [A373310](https://oeis.org/A373310) | a(n) odd iff n = 2^j with j ∈ A279430 | n = 2048 |
| [A344409](https://oeis.org/A344409) | k ∈ A006832 iff k/4 is not a term | k = 1332 |
| [A376230](https://oeis.org/A376230) | a(n) odd iff n = 4·A000695(k) + {0,…,3} | n = 4 (the correct factor is 8) |
| [A385912](https://oeis.org/A385912) | mod-3 conjectures C.2 and C.3 | n = 2 (residues 1 and 2 are swapped) |
| [A362293](https://oeis.org/A362293), [A362300](https://oeis.org/A362300) | Bala: the period mod k is a multiple of k | k = 2 |
| [A276371](https://oeis.org/A276371), [A365782](https://oeis.org/A365782) | Bala: the period mod k divides φ(k) | k = 4 |
| [A185095](https://oeis.org/A185095) | conjecture 1, a cosine-sum formula | q = n = 1 |
| [A276469](https://oeis.org/A276469) | conjecture 2, cyclotomic values mod 2^e | m = 4 |
| [A298826](https://oeis.org/A298826) | Granvik's formula for c(n) | n = 4 |
| [A184894](https://oeis.org/A184894) | a(m) ≡ 0 (mod 3) except when m = (3^j+1)/2 | m = 365 |
| [A027451](https://oeis.org/A027451) | Detlefs: a(n) = denominator of n²·Σ_{k≤n} 1/k² | n = 11 |
| [A055615](https://oeis.org/A055615) | McGarvey: the Abel limit of Σ n μ(n) b^(−n) is −12 | no limit exists (zeros of ζ) |
| [A340883](https://oeis.org/A340883) | pre-period 0 or 1 modulo every m | m = 64 (pre-period 2) |
| [A221834](https://oeis.org/A221834) | Simay: compositions with a single frozen 1 | n = 8 (110 classes, a(8) = 111) |
| [A019952](https://oeis.org/A019952) | Valianatos: a product equals tan(3π/10) | it equals tan(π/5) |
| [A008617](https://oeis.org/A008617) | Layman: a(n) counts partitions of 4n into an 8-term AP, and a(n) = ⌊n/2⌋ − ⌊3n/7⌋ | n = 7 (both hold for a(n−2)) |
| [A202013](https://oeis.org/A202013) | almost all endofunctions have an even number of recurrent elements | the proportion tends to 1/2; n = 3 already fails the stated interpretation |
| [A152749](https://oeis.org/A152749) | Nye: a(A182991(n)) ≡ 0 (mod n) | n = 5 |
| [A348183](https://oeis.org/A348183) | rank(M) = n/2 when 4 divides n | n = 48 (rank 22) |
| [A129062](https://oeis.org/A129062) | Skirrow: for even d the diagonal factor P_d is divisible by x + d − 1 | d = 4 (the true factor is x + d/2) |
| [A094999](https://oeis.org/A094999) | Shusterman: ⌊(12/11)ⁿ⌋ = ⌊2^(n/8)⌋ | n = 35 (21 vs 20), and every n ≥ 45 |
| [A073870](https://oeis.org/A073870) | for n > 3, a(n) = n if n is odd composite, else 2n | n = 9 (a(9) = 18) and n = 30 (a(30) = 30) |
| [A144020](https://oeis.org/A144020) | numbers ≡ 1 (mod 16) are missing | 49 = 1 + 4² + 4² + 4² |
| [A391105](https://oeis.org/A391105) | C((k+1)n, n) − C(kn, n) ≡ 1 (mod n^k) for every prime n | k = 4, n = 3 (235 ≡ 73 mod 81) |
| [A003499](https://oeis.org/A003499) | Ramsey: every composite C ≡ ±3 (mod 8) has some i < (C−1)/2 with a(i) ≡ −6 (mod C) | C = 21 (never ≡ −6 mod 7) |
| [A051831](https://oeis.org/A051831) | Detlefs: F(kp) mod p is F(k) or p − F(k) whenever p > F(k) | p = 5, k = 1 (F(5) ≡ 0) |
| [A007412](https://oeis.org/A007412) | Jasinski: the noncubes are exactly the k for which y² = x³ − k has trivial torsion | k = 432 ((12, 36) has order 3) |
| [A067793](https://oeis.org/A067793) | Detlefs: the terms are the composite n with Σk² ≡ 0 (mod n) | n = 385 (φ(385) = 240 < 2·385/3) |
| [A084865](https://oeis.org/A084865) | Detlefs: the primes 2x² + 3y² are those with (p mod 6)(F(p) mod 6) = 25 | p = 2 and p = 3 (true for p > 3) |
| [A296205](https://oeis.org/A296205), [A307370](https://oeis.org/A307370) | Wiseman: the terms are the cubefree numbers with two distinct prime factors | k = 810000 = 30⁴ |
| [A115772](https://oeis.org/A115772), [A178891](https://oeis.org/A178891) | Detlefs: the terms are the numbers x OR 4x | 325 = 65 OR 260 |
| [A345992](https://oeis.org/A345992) | a(n) = n/3 iff n ∈ 3·{2^odd, primes ≡ −1 (mod 6)} | n = 375 = 3·5³ (a(375) = 125) |
| [A254636](https://oeis.org/A254636) | the same as A091529 except for the first few terms | n = 1092 (1093 is a Wieferich prime) |

We also disproved one conjecture outside the OEIS: Wang–Zhu Conjecture 5.2 ([details](docs/disproved.md#outside-the-oeis)).

## New proofs by area

| Area | Entries |
|---|---|
| [Recurrences from finite automata (R. H. Hardin's "empirical" formulas)](docs/catalog.md#hardins-empirical-recurrences-finite-automata) | 473 |
| [Formulas, generating functions and identities](docs/catalog.md#formulas-generating-functions-and-identities) | 215 |
| [Continued fractions, generating functions and recurrences](docs/continued-fractions.md) | 168 |
| [Number theory and characterizations](docs/catalog.md#number-theory-and-characterizations) | 110 |
| [Congruences and parity patterns](docs/catalog.md#congruences-and-parity-patterns) | 52 |
| [Integrality and divisibility](docs/catalog.md#integrality-and-divisibility) | 49 |
| [Periodicity modulo k](docs/catalog.md#periodicity-modulo-k) | 14 |
| [Supercongruences](docs/catalog.md#supercongruences) | 8 |

## Selected results

- **OEIS comment drafts** (`notes/oeis_sato_tate_moments_and_a378125.md`): Sutherland's Sato–Tate moment sequences A138349, A138356, A138540, A138549 and A138551 follow from OpenAI's claimed Sato–Tate for all abelian varieties. A378125's "assuming BSD" statement is already unconditional, by Kolyvagin plus modularity.

- **Exact ranks of the record elliptic curves, given OpenAI's claimed (unrefereed) theorems** (`notes/record_ranks_unconditional.md`, `scripts/record_rank_explicit_formula.py`). These are the curves of rank 20–24 in Bober (2013) and the record curves of rank 28, 29, 30, 31 and 32. Each was previously known to have exactly that rank only under GRH, or under GRH plus BSD. If OpenAI's claimed RH for L(E,s), BSD rank equality and Dedekind ERH hold, the hypotheses are removed. We recomputed Bober's explicit-formula certificates for E20–E22; for ranks 28–32 we cite the published certificates without re-running them.
- **Six classical conditional results that follow from OpenAI's claims** (`notes/bsd_rh_three_unconditional_results.md`). Items 4–6 cover explicit Sato–Tate for semistable curves, the failure of Goldfeld over number fields, and Lang–Trotter bounds. Items 1–3:
  - rank E(Q) ≪ log N / log log N (Mestre);
  - superexponential decay of the proportion of curves with rank ≥ R (Heath-Brown);
  - a positive proportion of genus-2 Jacobians have nonsquare #Ш (Poonen–Stoll).

- **Mahler measures of elliptic type are transcendental (and algebraically independent).** OpenAI's 25 December 2026 strong-BSD preprint proves that the values L(E, m), m ≥ 2, are algebraically independent over a large field 𝒫 of periods containing π. So every proven Boyd-type identity m(P) = r·L′(E, 0) makes m(P) transcendental, for example m(x + 1/x + y + 1/y + 1) = L′(E₁₅, 0) (Rogers–Zudilin) and m(x + 1/x + y + 1/y + 3) = 2L′(E₂₁, 0), and also the 3-variable m((1 + x)(1 + y) + z) = −2L′(E₁₅, −1) (Brunault), through L(E, 3). The proven cases with conductors 14, 15, 20, 21, 30 and 36 are jointly algebraically independent. The same note gives |Ш| of the congruent-number curves from Tunnell's counts, the mod-24 classes of θ-congruent numbers (θ = π/3, 2π/3), and an explicit root-number formula for Mordell curves y² = x³ + k. [Write-up](notes/bsd_dec25_four_consequences.md) ([doi:10.5281/zenodo.25684139](https://doi.org/10.5281/zenodo.25684139))
- **Sums of two rational cubes (generalized Sylvester conjecture).** With the rank part of BSD posted by OpenAI on 19 December 2026, every cube-free n ≥ 3 whose curve x³ + y³ = n has root number −1 is a sum of two rational cubes, and the rank has parity (1 − w(n))/2. Explicit criterion for w(n), checked against PARI to 20000. Corollaries: p² for p ≡ 4, 7, 8 (mod 9), 3p for p ≡ 2 (mod 3), 9p for p ≡ 1 (mod 3). Affects [A166246](https://oeis.org/A166246), [A159843](https://oeis.org/A159843), [A185345](https://oeis.org/A185345), [A260823](https://oeis.org/A260823), [A060838](https://oeis.org/A060838). [Write-up](notes/generalized_sylvester_dec2026.md) ([doi:10.5281/zenodo.25683855](https://doi.org/10.5281/zenodo.25683855))
- **BSD consequences ([A290349](https://oeis.org/A290349), congruent numbers, Sha orders of Mordell curves).** With the Birch and Swinnerton-Dyer theorems posted by OpenAI in December 2026, Jackson's conditional statement holds: A290349(n) ∈ {1, 2, 3, 5} for all n. Tunnell's criterion becomes an exact test for congruent numbers ([A003273](https://oeis.org/A003273), [A006991](https://oeis.org/A006991), [A072068](https://oeis.org/A072068)–[A072071](https://oeis.org/A072071)). The analytic Sha orders in [A179127](https://oeis.org/A179127)–A179144 are the true orders. [Write-up](notes/bsd_release_consequences_dec2026.md) · [Lean](lean/a290349/) ([doi:10.5281/zenodo.25683034](https://doi.org/10.5281/zenodo.25683034))
- **The Lindelöf hypothesis from the Riemann hypothesis, in Lean.** `Lindelof.lindeloef_hypothesis_of_riemannHypothesis` proves, from Mathlib's `RiemannHypothesis`, that ‖ζ(1/2 + it)‖ ≤ C(1 + |t|)^ε for every real ε > 0, following Littlewood (1912). About 1,100 new lines on Mathlib v4.36.0, no `sorry`, standard axioms only. [Paper](paper/lindelof_rh_lean.pdf) ([doi:10.5281/zenodo.25004367](https://doi.org/10.5281/zenodo.25004367)) · [Lean](https://github.com/markprizmic1-source/lindelof-rh-lean)
- **Consequences of the abc conjecture, in Lean, from formal-conjectures' `ABC.abc`.** The Fermat–Catalan, weak Hall and Pillai conjectures ([branch](https://github.com/markprizmic1-source/oeis-conjecture-proofs/tree/palomar-abc-consequences)); finiteness for Erdős Problems 137 (each k ≥ 3), 364, 366 and 398, and Dąbrowski's n! + A = m² ([branch](https://github.com/markprizmic1-source/oeis-conjecture-proofs/tree/palomar-erdos-abc)). Also Erdős Problem 212 from the non-Zariski-density of rational-distance sets ([branch](https://github.com/markprizmic1-source/oeis-conjecture-proofs/tree/palomar-erdos212-ulam)). Each branch is a Palomar package (Lean v4.36.0).
- **Erdős Problem #935, part (iii), in Lean from Alpöge's abc statement, for every ℓ ≥ 2.** The theorem `erdos_935_parts_iii_of_abc` proves the formal-conjectures statement `erdos_935.parts.iii` word for word, with no `sorry`; its proof uses abc only for the triples n(n+2) + 1 = (n+1)². Together with part (i) for ℓ ≤ 2 and #367(i) for k ≤ 3. [Paper](paper/erdos935_abc.pdf) · [Lean](lean/erdos935/)
- **Figurate coincidences, a census of 460 cases.** All common values of 23 solid and 20 plane figurate families, from integral points on 456 elliptic curves. New: [A307491](https://oeis.org/A307491) and [A307492](https://oeis.org/A307492) are complete, [A226499](https://oeis.org/A226499) is complete (the curve 43a1), and the only octahedral squares are 0, 1 and 1156 (a question recorded in [A309009](https://oeis.org/A309009)). Also confirms [A353064](https://oeis.org/A353064) (first proved by Dujella, Győry and Pintér, 2012) and [A378948](https://oeis.org/A378948) (from Alekseyev's A152463). [Paper](paper/figurate_coincidences.pdf) · [Data](scripts/figurate_census/)
- **[A000926](https://oeis.org/A000926), [A025052](https://oeis.org/A025052): independent proof.** Euler's 65 idoneal numbers are all of them, and so are the 18 numbers not of the form xy + yz + zx. This was first proved in Lean by Steven Enamakel ([weinberger-grh](https://github.com/senamakel/weinberger-grh), 24 Nov 2026), using GRH as proved by Levent Alpöge. Our write-up gives an independent proof by the classical route (Weinberger 1973 and class numbers of orders). [Write-up](notes/a000926_a025052_idoneal_complete.md)
- **[A309029](https://oeis.org/A309029), [A309028](https://oeis.org/A309028):** four new terms. The smallest k for which y² = x³ − kx has rank 6 and 7 is 3129357 and 145020166; for y² = x³ + kx it is 2020343 and 381105043. Both sequences had stopped at rank 5 since 2019. [Write-up](notes/a309029_a309028_rank6_rank7.md)
- **[A309068](https://oeis.org/A309068):** a(5) = 293410, the least k for which y² = x³ − k² has rank 5, with an unconditional proof of minimality. [Write-up](notes/a309068_rank5.md)
- **[A060748](https://oeis.org/A060748):** a(8) = 1683200989470, the least m for which x³ + y³ = m has rank 8, is minimal assuming GRH only (no BSD): none of the 187,660 smaller candidates that pass the 3-descent bound has rank above 6. [Write-up](notes/a060748_unconditional.md#5-the-rank-8-term-assuming-grh)
- **[A060748](https://oeis.org/A060748):** a(6) = 9902523 and a(7) = 1144421889, the least m for which x³ + y³ = m has rank 6 and 7, are minimal without assuming BSD or GRH (Elkies and Rogers proved this conditionally in 2004). [Write-up](notes/a060748_unconditional.md)
- **[A333593](https://oeis.org/A333593):** a full proof of Bala's supercongruence a(mp^r) ≡ a(mp^{r−1}) (mod p^{3r}), together with his two-parameter family. [Paper](paper/a333593_supercongruence.pdf)
- **[A244973](https://oeis.org/A244973):** Sun's (pn)³ supercongruence for all n. The last step uses Coleman integration. [Write-up](notes/a244973_full_proof.md)
- **[A357508](https://oeis.org/A357508) family, and A352655, A357506, A357507:** Bala's p^{3r+3} supercongruences for every p ≥ 5 and r ≥ 2. [Write-up](notes/bala_p3r3_supercongruences.md)
- **Erdős #373 from abc with any one fixed exponent.** Luca (2007) deduced from the abc conjecture that n! = a₁!⋯a_k! has only finitely many nontrivial solutions; the later argument of Luca, Saradha and Shorey needs only exponent 7/4. Here one inequality c ≤ K·rad(abc)^σ with any fixed σ is shown to suffice, with a Lean 4 proof. The full list of solutions has since been proved by C. Xiao and by R. Banthia. Not refereed. [Paper](paper/factorials_weak_abc.pdf) · [Lean](lean/erdos373_any_exponent/)
- **Measurable colorings near the Euclidean plane: norms, spheres, hyperbolic plane (given OpenAI's χ(ℝ²) = 7).** OpenAI's December 2026 preprint with a Lean proof (unrefereed) claims the Hadwiger–Nelson number, [Erdős #508](https://www.erdosproblems.com/508), is 7. Granting it, every norm close enough to Euclidean has measurable chromatic number exactly 7, while a typical such norm has chromatic number 4 (Alon–Bucić–Sauermann). Large spheres have measurable chromatic number at least 7. The hyperbolic plane needs at least 7 colors at every small distance, for arbitrary colorings (using Voronov's transfer theorem). With de Grey's bound alone, the same proofs give 5 in place of 7. #508 itself is OpenAI's result, not ours. [Paper](paper/near_euclidean_colorings.pdf) · [Checks](scripts/check_near_euclidean.py) · [alphaXiv](https://www.alphaxiv.org/abs/2701.measurable-colorings-euclidean-norms-spheres) · [doi:10.5281/zenodo.25890682](https://doi.org/10.5281/zenodo.25890682)
- **Explicit bounds for rational and S-integral points on curves over ℚ, with a correction to Betts–Corwin–Leonhardt.** Betts, Corwin and Leonhardt (IMRN 2024) bounded the Chabauty–Kim locus explicitly, assuming finiteness of Ш and a Bloch–Kato vanishing. OpenAI's December 2026 preprints (unrefereed) claim both, so their bounds hold given those preprints. We also find a sign error in their Lemma 2.12 (independent of OpenAI): the projective bound survives, but for genus 0 with all boundary points real (e.g. ℙ¹ − {0,1,∞}) their proof of Lemma 3.2 fails; we repair it with M = 2^(2s̄+5). [Paper](paper/ck_explicit_bounds.pdf) · [Code](scripts/ck_explicit_bounds/) · [alphaXiv](https://www.alphaxiv.org/abs/2701.rational-integral-points-curves-chabauty-kim) · [doi:10.5281/zenodo.25856028](https://doi.org/10.5281/zenodo.25856028)
- **Minimal critical blowup data for Navier–Stokes exist (given OpenAI's unforced blowup).** Rusin–Šverák (Ḣ^{1/2}) and Jia–Šverák (L³) proved that if some critical data blow up, data of least norm do, forming a set compact modulo symmetries. OpenAI's 31 Dec 2026 preprint (unrefereed) claims unforced blowup from smooth compactly supported data, so both sets are nonempty; also ρ_max(L³) < ‖a*‖_{L³}. [Paper](paper/ns_minimal_blowup_data.pdf) · [alphaXiv](https://www.alphaxiv.org/abs/2701.navier-stokes-minimal-blowup-data) · [doi:10.5281/zenodo.25856028](https://doi.org/10.5281/zenodo.25856028)
- **Cohomology of smooth proper schemes over ℤ in degrees ≤ 22 (Chenevier–Lannes predictions, given gln).** With the Lean library constantterm/gln supplying automorphy of geometric Galois representations, Chenevier–Lannes's unconditional classification of level-one algebraic cusp forms of motivic weight ≤ 22 gives: for X smooth proper over ℤ, H^k = 0 for odd k ≤ 9, H^k is of Tate type (h^{p,q} = 0 for p ≠ q) for even k ≤ 20, and every constituent for k ≤ 22 is a Tate twist of one of the eleven. Previously known unconditionally only for k ≤ 3 (Fontaine, Abrashkin). Unrefereed library. [Paper](paper/cohomology_over_Z_gln.pdf) · [alphaXiv](https://www.alphaxiv.org/abs/2612.smooth-proper-schemes-cohomology-predictions) · Zenodo [doi:10.5281/zenodo.25758090](https://doi.org/10.5281/zenodo.25758090)
- **No smooth hypersurfaces over ℤ in small dimension (Chenevier's bounds, unconditional given gln).** Chenevier (arXiv:2611.41105, 1 Dec 2026) proved, assuming the Hasse–Weil conjecture for smooth hypersurfaces over ℤ, that a degree-d ≥ 3 hypersurface in P^(n−1) smooth over ℤ needs n(d−2)/d > 661.168 (n odd) or > 555.6408 (n even). The Lean library constantterm/gln supplies that hypothesis (with r_Z replaced by the Tate multiplicity for even n), so, unconditionally given gln (unrefereed): none exists for 3 ≤ n ≤ 555, or odd n ≤ 661. [Paper](paper/smooth_hypersurfaces_gln.pdf) · [alphaXiv](https://www.alphaxiv.org/abs/2612.smooth-hypersurfaces-chenevier-bounds) · [doi:10.5281/zenodo.25757463](https://doi.org/10.5281/zenodo.25757463)
- **Generalized Fermat equations x² + y³ = z¹¹, x⁵ + y⁵ = z¹¹, x⁵ + y⁵ = z¹³, x⁷ + y⁷ = z¹¹.** Freitas–Naskręcki–Stoll and Dahmen–Siksek solved these assuming GRH, which they used only to certify class groups of specific number fields (degrees 22, 26, 36). That is ERH, now a Lean theorem of OpenAI (11 Dec 2026; also implied by constantterm/gln), so the four results are unconditional, given that proof (unrefereed). [Write-up](notes/generalized_fermat_grh_removed_dec2026.md) ([doi:10.5281/zenodo.25756309](https://doi.org/10.5281/zenodo.25756309))
- **Poonen's conjecture, period 6: no rational 6-cycles for x² + c.** Stoll (2008) proved this assuming (H1) the functional equation of L(J,s) and (H2) weak BSD for the Jacobian J of the genus-4 curve X₀^dyn(6). (H1) follows from the Hasse–Weil theorem in the Lean library constantterm/gln, and (H2) from OpenAI's Lean BSD theorem for abelian varieties (both unrefereed). We certify L'''(J,1) = 0.836013594… ± 4·10⁻¹⁰ by ball arithmetic. [Paper](paper/poonen_period6.pdf) · [Code](scripts/poonen_period6/) ([doi:10.5281/zenodo.25755294](https://doi.org/10.5281/zenodo.25755294); [alphaXiv](https://www.alphaxiv.org/abs/2612.rational-6-cycles-quadratic-polynomials))
- **[A286885](https://oeis.org/A286885):** Sun's 6n+1 = x²+3y²+54z², proved (Dec 29 2026), using the Lean proofs of GRH for Dirichlet L-functions (Alpöge) and of RH for elliptic curves over Q (OpenAI); verified independently of these to 2.1·10¹². [Paper](paper/a286885_ternary_grh.pdf)
- **[A228143](https://oeis.org/A228143):** positivity of Sun's Hankel determinants for the ζ(2)-Apéry numbers. [Write-up](notes/a228143_apery_hankel.md)
- **[A232686](https://oeis.org/A232686) and [A233319](https://oeis.org/A233319):** Hanna's infinite families of congruences (2^k and 3^k), for all k. [Write-up](notes/dec2026/A232686.md)
- **Propp's 2-adic conjectures for Aztec diamonds (Integers 2023):**
  - [A356523](https://oeis.org/A356523): tilings by dominoes and straight tetrominoes satisfy a(n) ≡ F(n−1) (mod 2), so a(n) is even exactly when n ≡ 1 (mod 3). [Write-up](notes/dec2026b/A356523.md)
  - [A356514](https://oeis.org/A356514): 2^⌊n/2⌋ divides the number of skew, straight and square tetromino tilings. [Write-up](notes/dec2026b/A356514.md)
  - [A356512](https://oeis.org/A356512): for domino and square tilings, M(n) ≡ 2⌈n/2⌉ + 1 (mod 16), which proves Conjecture 1 for k ≤ 4. [Write-up](notes/dec2026b/A356512.md)
- **[A185072](https://oeis.org/A185072) and [A229128](https://oeis.org/A229128):** the question "does A229128 consist entirely of integers?" has the answer yes: (n+1) divides [x^n] A(x)² for every n. The name of A185072 also misstates its defining exponent. [Write-up](notes/dec2026b/A185072.md)
- **[A160523](https://oeis.org/A160523):** n^(n−1) divides the determinant of MATLAB's magic(n) for every n, with an exact formula for odd n. [Write-up](notes/dec2026b/A160523.md)
- **[A131454](https://oeis.org/A131454):** Bala's three congruences for 2-up-2-down permutations, a(n) ≡ 1 + 70n + 200n(n−1) (mod 1000), hold for all n, and a(n) mod m is eventually periodic for every m. [Write-up](notes/dec2026b/A131454.md)
- **R. H. Hardin's array tables [A250656](https://oeis.org/A250656), [A250755](https://oeis.org/A250755), [A250812](https://oeis.org/A250812), [A250853](https://oeis.org/A250853), [A250877](https://oeis.org/A250877):** the empirical closed forms for whole tables hold, which settles 71 entries (tables, rows, columns and diagonals) and every formula stated in them. Fifty-two of the row and column entries already had one-at-a-time proofs (open-math-agents, and Perez Fontelles and Moulinier's OEIS-Settled repository), so those count as independent; the table formulas, the diagonals and 9 other entries are new. After the first row every row is sorted, so the count reduces to walks among sorted words. [Write-up](notes/dec2026b/A250755_family.md)
- **R. H. Hardin's cross-base relations (380 entries, A124696–A126553 and others):** for words over {0, …, b−1} with adjacent letters differing by at most d (n-digit numbers, circular numbers, n × n arrays), Hardin's 2006 comments relating the counts for bases b and b − 1 all hold. One lemma does it: the difference is the number of shapes (words up to translation) of range at most b − 1. 129 of the comments cite a sequence with an index one too high. [Write-up](notes/dec2026b/hardin_base_family.md)
- **Bala's series F(x) with a(n) = [xⁿ]F(x)^(Kn), 18 entries ([A002894](https://oeis.org/A002894), [A006480](https://oeis.org/A006480), [A002897](https://oeis.org/A002897), [A008977](https://oeis.org/A008977), [A071549](https://oeis.org/A071549) and 13 more):** for a(n) = Π C(kᵢn, n) and K = Π kᵢ, the series F and E(x) = exp((1/K) Σ a(n)xⁿ/n) have integer coefficients, as conjectured in each entry. The proof combines Lagrange inversion with the Gauss congruences. For two of the entries (A186420, A307618) open-math-agents has earlier Lean proofs. [Write-up](notes/dec2026b/bala_Fkn_family.md)
- **Kimberling's polynomial reductions (33 entries, A192142–A192475):** reducing p(n, x) by x² → x + v leaves a(n) + b(n)x, and p(n, r) = a(n) + b(n)r at both roots r. So the generating functions of a(n) and b(n) are exact symmetric expressions in G(r₁, t) and G(r₂, t), and every one of Barker's empirical g.f.s follows symbolically. The names of A192344 and A192345 point to the wrong polynomials (A161516 for A162516), and A192345 is a coefficient of x, not a constant term. Forty-three other entries of the family were proved earlier in open-math-agents. [Write-up](notes/dec2026b/kimberling_reductions.md)
- **Karttunen's carryless-multiplication sets (A115767–A115877, A391848–A391857):** the sets {i : k·i = m ⊗ i} and {i : a·i XOR b·i = c·i} are regular in base 2, so every inclusion between them is decidable by a finite automaton. All ten conjectured inclusions recorded in these entries hold, as do the XOR identities listed in A115423 and A115424. Detlefs's characterization of A115772 as the numbers x OR 4x fails at 325, though every term is of that form. open-math-agents proved the two equalities in A115770 and A115801 the same way. [Write-up](notes/dec2026b/carryless_automata.md)

## Repository layout

| Path | Contents |
|---|---|
| [`docs/`](docs/) | Start here: [disproved](docs/disproved.md), [catalog](docs/catalog.md), [continued fractions](docs/continued-fractions.md), [highlights](docs/highlights.md), [papers](docs/papers.md), [methods](docs/methods.md), [errata](docs/errata.md) |
| [`paper/`](paper/) | Typeset papers (PDF and LaTeX) |
| [`notes/`](notes/) | Markdown write-ups ([index](notes/README.md)) |
| [`scripts/`](scripts/) | Verification scripts, laid out the same way as `notes/` |
| [`tools/`](tools/) | Generator for the catalog pages |

File paths are kept stable because OEIS entries link to them.

## Checking a result

Each write-up names its script. Most use only the Python standard library; a few need `sympy` or PARI/GP.

```sh
python3 scripts/a333593.py
python3 scripts/dec2026/A373310_additive_check.py
```

## Prior art and attribution

Before claiming a result as new, we check the OEIS entry, [open-math-agents](https://github.com/lefttosolve2/open-math-agents), the OEIS Open benchmark and the literature. When a proof already existed, the result is listed as an *independent proof* and the earlier work is credited ([audit note](notes/dec2026/PRIOR_ART_open_math_agents_audit.md)).

Corrections are submitted to the OEIS one entry at a time, as a link plus a one-line comment, following the [OEIS policy on AI-assisted contributions](https://oeis.org/wiki/Use_of_AI_for_OEIS_Submissions_is_Forbidden).

## Related repositories

- [isthmus-free-toroidal-maps](https://github.com/markprizmic1-source/isthmus-free-toroidal-maps): proof of the conjectured g.f. for [A343093](https://oeis.org/A343093)
- [cyclic-latin-transversals](https://github.com/markprizmic1-source/cyclic-latin-transversals): new terms of [A006717](https://oeis.org/A006717) and [A003111](https://oeis.org/A003111)
- [preprints](https://github.com/markprizmic1-source/preprints): other preprints by the author

## Adding a result

1. Put the write-up in `notes/<folder>/` and the checking script in `scripts/<folder>/`.
2. Add a row to [`docs/catalog_rows.tsv`](docs/catalog_rows.tsv). The columns are sequences, result, write-up, status (`new`, `disproved`, `errata` or `independent`) and area.
3. Run `python3 tools/build_catalog.py`. A disproof also goes in [`docs/disproved.md`](docs/disproved.md), and a misprint in [`docs/errata.md`](docs/errata.md).

## License

Text: [CC BY 4.0](LICENSE-TEXT.md). Code: [MIT](LICENSE).
