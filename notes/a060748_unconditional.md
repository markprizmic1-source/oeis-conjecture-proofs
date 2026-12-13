# A060748: a(6) = 9902523 and a(7) = 1144421889 are minimal, without BSD or GRH; a(8) = 1683200989470 assuming GRH

**Status: new (3 December 2026).** [A060748](https://oeis.org/A060748) lists the least m > 0 such that the elliptic curve E_m : x³ + y³ = m has rank n. Elkies and Rogers (ANTS VI, 2004, [arXiv:math/0403116](https://arxiv.org/abs/math/0403116)) found a(6) and a(7) and proved them minimal assuming the weak Birch–Swinnerton-Dyer conjecture and GRH for the L-functions involved. This note removes both assumptions.

**Theorem.** Every cube-free m with 1 ≤ m < 9902523 has rank E_m(Q) ≤ 5, and every cube-free m with 1 ≤ m < 1144421889 has rank E_m(Q) ≤ 6. The curves E_9902523 and E_1144421889 have rank exactly 6 and 7. Hence a(6) = 9902523 and a(7) = 1144421889.

(If m is not cube-free, E_m is isomorphic to E_{m/c³}, which is covered.)

Section 5 adds the rank-8 term a(8) = 1683200989470, conditional on GRH.

What is and is not claimed is spelled out in [Limits of the claim](#limits-of-the-claim). Code and logs: [scripts/a060748](../scripts/a060748).

## 1. The 3-descent bound

Let K = Q(ω), ω² + ω + 1 = 0, and λ = 1 − ω. Over K the curve E_m has the endomorphism λ (multiplication by √−3 up to a unit), and E_m(K)[λ] is the group of the three points at infinity. Since E_m(K) is a Z[ω]-module of rank r = rank E_m(Q) with nontrivial λ-torsion,

  dim_{F₃} E_m(K)/λE_m(K) ≥ r + 1,

and E_m(K)/λE_m(K) embeds in the Selmer group Sel^λ(E_m/K). Writing X + Y, X + ωY, X + ω²Y for the three linear factors of X³ + Y³, the Selmer group is

  Sel^λ = { β ∈ K(S,3) : u³ + βv³ + (m/β)w³ = 0 is soluble in K_v for every v },

where S is the set of primes of K dividing 3m and K(S,3) is generated modulo cubes by ω, λ and the primes dividing m. So

  **rank E_m(Q) ≤ D(m) − 1, D(m) = dim_{F₃} Sel^λ(E_m/K).**

Local conditions:

- **π | m, π ∤ 3.** Let e = v_π(m) ∈ {1, 2} and k = v_π(β). The cubic is soluble at π if and only if χ_π(β/π^k) = (k/e)·χ_π(m/π^e) in F₃, where χ_π is the cubic residue character (as an element of F₃). This is one linear condition on the exponent vector of β.
- **λ.** K_λ*/K_λ*³ has dimension 4, and classes are determined modulo λ⁴. For each of the 81 classes of m the soluble classes of β are found by exhaustive search: for each choice of which variable to solve for, run over the other two modulo λ⁴ and test whether the remaining term is a unit cube. The program asserts that the answer is a subgroup of order 9 for every class (it is). This gives two more linear conditions.

D(m) is then the corank of a matrix over F₃ with one row per prime of K above m and two rows for λ. `sel3.py` is the reference implementation and `sel3seg.c` the fast one.

**Checks.**

| Check | Result |
|---|---|
| D(m) − 1 ≥ proven rank lower bound (PARI `ellrank`), all 24,952 cube-free m < 30000 | 0 violations |
| D(m) − 1 ≡ rank (mod 2) whenever `ellrank` determines the rank, same range | 0 mismatches |
| Same two tests, 150 random m in [10⁸, 1.14·10⁹] | 0 violations, 0 mismatches |
| C code against Python reference, about 10,000 values including windows near 1.14·10⁹ | identical |
| Bound at the record curves m = 657, 21691, 489489, 9902523, 1144421889 | 3, 4, 5, 6, 7: equal to the true rank |

## 2. The filter

| Range | Cube-free m with D(m) − 1 ≥ target | Time (2 cores) |
|---|---|---|
| m < 9902523, target rank 6 | 12 | 10 s |
| m < 1144421889, target rank 7 | 226 | 15 min |

The 12 values for a(6): 3741870, 5290230, 6064410, 6670290, 6838590, 7483740, 7612770, 7646430, 8622570, 9024510, 9161130, 9598710. The 226 values for a(7) are in [logs/surv8.txt](../scripts/a060748/logs/surv8.txt). Almost all are products of eight primes from {2, 3} ∪ {p ≡ 2 mod 3}: for such m the conditions at inert primes are nearly empty, the Selmer group is large, and the excess is Ш[λ] rather than rank.

## 3. Certified 2-descent on the leftovers

For each leftover curve, PARI's `ellrankinit` builds the cubic field L = Q(∛(2m²)) used by the 2-descent; its class group and units are computed under GRH. Once that `bnf` is proved correct, `ellrank` on the same structure gives an unconditional upper bound.

**a(6).** PARI's `bnfcertify` proves all 12 fields (13–34 s each). Rank bounds: 0, 2 or 4. See \[logs/certify_a6.txt](../scripts/a060748/logs/certify_a6.txt).

**a(7).** `bnfcertify` needs 15–25 minutes per field at |d_L| ≈ 2·10¹⁷–10¹⁸ and hours at 10¹⁹–10²⁰ (it checks every prime ideal up to a bound of order √|d_L|). A different certificate is used (`acert.py`). Let h′, R′, g_i (generators of orders e_i) and ε′ be PARI's class number, regulator, class group generators and unit.

1. *Exact checks.* The factored unit ε′ generates the unit ideal and log|ε′| = R′ at the real place. For each i, bnfisprincipal gives α_i with (α_i) = g_i^{e_i}; this is re-checked by valuations at every prime ideal involved.
2. *Saturation.* By Artin's inequality |d_L| < 4ε³ + 24, the regulator satisfies R ≥ R_min = (1/3)·log((|d_L| − 24)/4), so ε′ = ±ε^k with k ≤ R′/R_min. For every prime p ≤ R′/R_min a prime Q of degree 1 is exhibited at which ε′ is not a p-th power. For each prime p | 6h′, the elements −1 (p = 2), ε′ and the α_i with p | e_i are shown independent modulo p-th powers by characters at degree-1 primes. It follows that k = 1 and that the subgroup H generated by the g_i has order exactly h′.
3. *Analytic class number formula.* For a complex cubic field, ζ_L(s) = ζ(s)·Σ a_n n^{−s} with Λ(s) = |d_L|^{s/2}(2π)^{−s}Γ(s)·Σ a_n n^{−s} entire and Λ(s) = Λ(1 − s), which gives

  h·R = Σ_{n ≥ 1} a_n·[e^{−x_n}/x_n + E₁(x_n)], x_n = 2πn/√|d_L|.

  The sum is taken to x_n ≤ 6. Since |a_n| ≤ d(n), Σ_{n ≤ u} d(n) ≤ u(log u + 1) and E₁(x) < e^{−x}/x, the tail beyond n = M is at most (√|d_L|/π)·e^{−x_M}·[(log M + 1) + (log M + 2)/x_M]. By step 2, h·R = [Cl_L : H]·h′R′, so if (sum + tail) < 1.9·h′R′ the index is 1 and the `bnf` is correct.

**Checks of the certificate.** The formula reproduces h·R to 10 digits on 15 fields with |d_L| from 108 to 2.5·10¹⁵, covering both ramification types at 3. The certificate agrees with `bnfcertify` on all 12 a(6) fields, on the field of 9902523, and on the six a(7) fields that were also run through full `bnfcertify` ([logs/bnfcertify_crosscheck_a7.txt](../scripts/a060748/logs/bnfcertify_crosscheck_a7.txt)). A planted p-th power unit (p = 5, 7, 101) is detected.

**Result for a(7).** All 226 fields pass. The computed ratio (h·R)/(h′R′) lies in [0.99999994, 1.00000005] for every field, and the rigorous upper bound is at most 1.204. Certified rank upper bounds: 1 for 184 curves, 3 for 37, 5 for 5. Per-curve data: [logs/cert_table.md](../scripts/a060748/logs/cert_table.md).

## 4. The two record curves

- m = 9902523 = 3·73·103·439: D = 7, so rank ≤ 6; `ellrank` finds six independent points (height regulator 357096.70). Rank 6.
- m = 1144421889 = 3·13·19·41·139·271: D = 8, so rank ≤ 7; seven independent points (regulator 6092151.33). In (x, y) with x³ + y³ = m:
  (81524/93, 72349/93), (11259083/9651, −7359122/9651), (1063238/981, −495347/981), (168895040/162837, 49802773/162837), (285942823/314919, 231226544/314919), (13255455065/12664326, −1658531921/12664326), (862971197/884844, 531529987/884844). Rank 7.

## 5. The rank-8 term, assuming GRH

**Status: new (4 December 2026), conditional on GRH.** Elkies and Rogers found m = 1683200989470 = 2·3·5·7·11·13·17·29·41·47·59 with E_m of rank 8; it is the value listed as a(8).

**Theorem (assuming GRH for the Dedekind zeta functions of the cubic fields used in 2-descent).** Every cube-free m with 1 ≤ m < 1683200989470 has rank E_m(Q) ≤ 7. Hence a(8) = 1683200989470. BSD is not assumed.

*Proof by computation.* The filter of section 2 (128-bit version, [`sel8.c`](../scripts/a060748/a8/sel8.c)) was run over all cube-free m < 1683200989470 and kept those with D(m) ≥ 9; all others have rank ≤ D − 1 ≤ 7 unconditionally by section 1. This left 187,660 values of m (187,488 with D = 9 and 172 with D = 10). PARI/GP `ellrank` was run on each of them. Its rank upper bound is at most 6 for every one (0 for 100,649 curves, 1 for 136, 2 for 82,764, 3 for 35, 4 for 4,013, 5 for 1, 6 for 62), with no errors. `ellrank` computes class groups and units of cubic fields assuming GRH and they were not certified here, which is the only place GRH enters. Counts, check sums and key lines: [results.md](../scripts/a060748/a8/results.md).

*The curve itself.* For m = 1683200989470, `ellrank` on y² = x³ − 432m² returns eight independent points (height regulator 2145812661.93), so the rank is at least 8 unconditionally:
(1079754316, 5909735311264), (2579128204, 126222744727808), (6716689996, 549356275889056), (8746272844, 817216147010528), (12633038716, 1419481965027664), (1214093521, 23783909305031), (1502372041, 46552218884261), (5468797489, 402908772015287). Its rank upper bound is also 8 (under GRH).

**Limits specific to this section.**
- Conditional on GRH. The unconditional method of section 3 would need the class group certificate on about 188,000 cubic fields with discriminants up to about 10²⁶; this was not attempted.
- **Update, 13 December 2026.** The hypothesis used is GRH for the Dedekind zeta functions of the cubic fields Q(∛(2m²)) (the Bach bound behind PARI's class groups). This is the extended Riemann hypothesis, which OpenAI claims to prove for all Dedekind zeta functions (preprint "The extended Riemann hypothesis for Dedekind zeta functions", 11 Dec 2026, github.com/openai/math commit 0a7d702, Lean declaration `OAI.NumberTheory.ERH.extended_riemann_hypothesis`; not yet refereed). If that claim stands, a(8) = 1683200989470 is minimal with no further hypothesis. Alpöge's certified November 2026 proof covers only Dirichlet L-functions and does not suffice here (the fields are non-abelian cubic fields).
- The filter ran once, on three rented machines (44 cores, about 19 hours). The complete lists of kept m and the complete `ellrank` output were not archived; only the summary in `results.md` was. The filter is deterministic and can be re-run.
- `sel8.c` is the section 2 code with wider integer types. It was compared with that code on test ranges but has no independent second implementation.
- No rank-7 statement is made for this range: curves with D = 8 were not examined.

## Limits of the claim

- The values 9902523 and 1144421889 and their conditional minimality are due to Elkies and Rogers. What is new is the unconditional proof of minimality.
- The analytic sum in step 3 is evaluated in double precision, not interval arithmetic. The margin is wide: the computed ratio is 1 to seven digits and the threshold is 1.9.
- For a(7), 220 of the 226 fields rest on the certificate of section 3 alone; six were also proved by `bnfcertify`. Re-running all 226 with `bnfcertify` (`stage3.py`, roughly 200–300 core-hours) would give an independent confirmation. The a(6) result uses `bnfcertify` throughout.
- PARI's exact arithmetic, its 2-descent and its BPSW primality test are trusted, as is usual for results of this kind.
- The local conditions of section 1 were derived by hand and by exhaustive local search, and validated against about 25,000 curves; they have not been formally verified.
- This has not been refereed.

## Related work

- N. D. Elkies and N. F. Rogers, *Elliptic curves x³ + y³ = k of high rank*, ANTS VI, LNCS 3076 (2004), 184–193.
- J. Guillochon, [oeis-results/A031507](https://github.com/guillochon/oeis-results/tree/main/A031507) (September 2026): unconditional minimality of the rank-7 records for y² = x³ ± k, by a 3-isogeny bound followed by `bnfcertify` and `ellrank`. The overall plan here (3-descent filter, then certified 2-descent) follows that work; the exact Selmer computation over Q(ω) and the analytic class group certificate are different.
