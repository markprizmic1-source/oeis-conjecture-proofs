# Highlights: the longer results

These are the results with full papers or long write-ups, mostly from November 2026. Each section says plainly whether the result is new, or whether a proof already existed (in which case ours is an independent proof and we claim no priority). Shorter December results are listed in [catalog.md](catalog.md).

## Contents

- [Generating functions for five OEIS sequences (first paper)](#generating-functions-for-five-oeis-sequences-first-paper)
- [A208425: Sun's supercongruence (already proved by Pan and Sun, 2020)](#a208425-suns-supercongruence-already-proved-by-pan-and-sun-2020)
- [Periodicity of A370092 modulo k (independent proof of Bala's conjecture)](#periodicity-of-a370092-modulo-k-independent-proof-of-balas-conjecture)
- [A277060: a short alternative proof (already proved by Epstein)](#a277060-a-short-alternative-proof-already-proved-by-epstein)
- [A296056: a product formula for the "Catbert" determinants](#a296056-a-product-formula-for-the-catbert-determinants)
- [A183069 / A003162 / A003161 / A333592: Bala's supercongruence, full proof (independent; first proved by Wentao Li)](#a183069--a003162--a003161--a333592-balas-supercongruence-full-proof-independent-first-proved-by-wentao-li)
- [A333593: Bala's supercongruence, full proof (new); also the family a_{A,B}](#a333593-balas-supercongruence-full-proof-new-also-the-family-a_ab)
- [A122251 / A122250: numerators of the Hankel transform of 1/(pn+1)](#a122251--a122250-numerators-of-the-hankel-transform-of-1pn1)
- [Bala-type periodicity conjectures for e.g.f.s G(eˣ−1): 26 OEIS entries](#bala-type-periodicity-conjectures-for-egfs-geˣ1-26-oeis-entries)
- [Bala periodicity for A179929, A276371, A365777, A365782, A365794 (with a counterexample at k = 4)](#bala-periodicity-for-a179929-a276371-a365777-a365782-a365794-with-a-counterexample-at-k--4)
- [Plane-partition congruences (A049505, A005157; also A008793): independent proofs](#plane-partition-congruences-a049505-a005157-also-a008793-independent-proofs)
- [A262242 and A117547: Barker's conjectures, via exponential Diophantine equations](#a262242-and-a117547-barkers-conjectures-via-exponential-diophantine-equations)
- [A286885 (Sun): 6n+1 = x²+3y²+54z². Proved, using the Lean proofs of Dirichlet GRH and of RH for elliptic curves](#a286885-sun-6n1--x²3y²54z²-proved-using-the-lean-proofs-of-dirichlet-grh-and-of-rh-for-elliptic-curves)
- [A193236, A193237, A202210, A111984, A202438: Bala's mod 5 / mod 7 congruences (independent proof; Lean proofs already in open-math-agents)](#a193236-a193237-a202210-a111984-a202438-balas-mod-5--mod-7-congruences-independent-proof-lean-proofs-already-in-open-math-agents)
- [A007820: m² divides S(2m, m) for odd m (Bala's conjecture; independent proof, first proved in Lean in open-math-agents)](#a007820-m²-divides-s2m-m-for-odd-m-balas-conjecture-independent-proof-first-proved-in-lean-in-open-math-agents)
- [Bala's fractional-factorial integrality conjectures: 24 OEIS entries, plus A324478 (independent proofs; Lean proofs already in open-math-agents)](#balas-fractional-factorial-integrality-conjectures-24-oeis-entries-plus-a324478-independent-proofs-lean-proofs-already-in-open-math-agents)
- [A035378: Bala's mod 5 congruences for the strange series at q = −1 (independent proof; all three congruences already proved in Lean in open-math-agents)](#a035378-balas-mod-5-congruences-for-the-strange-series-at-q--1-independent-proof-all-three-congruences-already-proved-in-lean-in-open-math-agents)
- [Bala's q-series "exponent" conjectures: A174114, A266883, A039825, A054925, A132411 (independent proofs; Lean proofs of most already in open-math-agents)](#balas-q-series-exponent-conjectures-a174114-a266883-a039825-a054925-a132411-independent-proofs-lean-proofs-of-most-already-in-open-math-agents)
- [A058265: Bala's product formula for the tribonacci constant (classical in substance)](#a058265-balas-product-formula-for-the-tribonacci-constant-classical-in-substance)
- [Bala's p^{3r+3} supercongruences: the full A357508 family (new); A352655, A357506, A357507 for all p ≥ 5, r ≥ 2 (new, not refereed)](#balas-p3r3-supercongruences-the-full-a357508-family-new-a352655-a357506-a357507-for-all-p--5-r--2-new-not-refereed)
- [A228143 and Sun's companion conjecture for the ζ(2)-Apéry numbers: positivity of b(n) and the n²-asymptotics (new)](#a228143-and-suns-companion-conjecture-for-the-ζ2-apéry-numbers-positivity-of-bn-and-the-n²-asymptotics-new)
- [A244973: Sun's (pn)³ supercongruence: proved for all n (new; the last step uses Coleman theory)](#a244973-suns-pn³-supercongruence-proved-for-all-n-new-the-last-step-uses-coleman-theory)
- [A049997: Fibonacci products that are perfect powers (known theorem; citation only)](#a049997-fibonacci-products-that-are-perfect-powers-known-theorem-citation-only)
- [A030063: no Diophantine quintuple (known theorem; citation only)](#a030063-no-diophantine-quintuple-known-theorem-citation-only)
- [A188475 and A002067: independent proofs (Lean proofs already exist)](#a188475-and-a002067-independent-proofs-lean-proofs-already-exist)

## Generating functions for five OEIS sequences (first paper)

Paper: [`paper/five_oeis_conjectures.pdf`](../paper/five_oeis_conjectures.pdf)

| Sequence | Conjecture (by) | Proof idea | Script |
|---|---|---|---|
| [A048285](https://oeis.org/A048285) | Dyck paths with nondecreasing peaks: Σ (x(1−x))ⁿ / Π_{i=2..n+1} (1−2x+xⁱ) (P. Bala, 2017) | recursion on the height of each peak, plus 1−2x+xⁱ = (1−x)(1−x−…−x^{i−1}) | `scripts/a048285.py` |
| [A225114](https://oeis.org/A225114) | skew partitions without empty rows/columns: 1/(2 − S), where S is the continued fraction with numerators x,x,x²,x²,… (M. Kurkov, 2024) | split into connected components (parallelogram polyominoes); odd contraction of S gives the Bousquet-Mélou–Viennot J-fraction | `scripts/a225114.py` |
| [A167638](https://oeis.org/A167638) | 1 + x³·exp(Σ g(n,x) x^{2n}/n) (P. Bala, 2024) | logarithmic g.f. of Σ_k C(n,k)² y^k, then algebra | `scripts/a167638.py` |
| [A237757](https://oeis.org/A237757) | Σ q^{2(n+1)²} / (q;q)_{2n+1} (P. Bala, 2021) | partitions into exactly 2m parts ≥ m, minus those with all parts ≥ m+1 | `scripts/a237757.py` |
| [A118301](https://oeis.org/A118301), [A118302](https://oeis.org/A118302) | limits of alternating sums of 1/(x;x²)ₙ (P. Bala, 2021) | telescoping, then Fine's refinement of Euler's partition theorem | `scripts/a118301.py`, `scripts/fine_refinement.py` |

## A208425: Sun's supercongruence (already proved by Pan and Sun, 2020)

Paper: [`paper/a208425_supercongruence.pdf`](../paper/a208425_supercongruence.pdf). Script: `scripts/a208425.py`.

**Correction:** Z.-W. Sun's conjecture that (a(pn) − a(n))/(pn)³ is a p-adic integer ([A208425](https://oeis.org/A208425)) was **proved in full by H. Pan and Z.-W. Sun** ([arXiv:2012.05121](https://arxiv.org/abs/2012.05121), Theorem 1.2; Frontiers in Combinatorics and Number Theory 2 (2026)). We missed this at first because the OEIS page and DeepMind's formal-conjectures still list the conjecture as open.

Their proof uses MacMahon's identity to write a(n) = Σ_k C(n,k)³(−ω)^{2k−n}, where ω is a cube root of unity. The paper now presents:
- their argument, credited;
- our weaker independent result a(pn) ≡ a(n) (mod p³) for all n, via block sums;
- a stronger blockwise statement that, as far as we know, is still open.

## Periodicity of A370092 modulo k (independent proof of Bala's conjecture)

Paper: [`paper/a370092_periodicity.pdf`](../paper/a370092_periodicity.pdf). Script: `scripts/a370092.py`.

For a(n) with e.g.f. 2eˣ/(1 + eˣ + e²ˣ − e³ˣ) ([A370092](https://oeis.org/A370092)), P. Bala (2024) conjectured that a(n) mod k is eventually periodic with period dividing φ(k), for every k > 2. **This was first proved by P. Danesh** ([Cambridge Open Engage preprint, 26 Aug 2026](https://doi.org/10.33774/coe-2026-4d6jr)), together with the A000670 general case; we found that preprint after our work. A second independent proof, with Lean 4, is by [Mishra and Senthilkumar](https://github.com/anshM123/OEIS-A370092). Our proof is independent and uses a different method. The paper also gives an independent proof of Bala's more general conjecture at [A000670](https://oeis.org/A000670) (e.g.f. G(eˣ−1) with G integral; there the period even divides the Carmichael function λ(k)).

Proof idea:
- The e.g.f. identity says L[(1+S+S²−S³)P] = 2P(1) for the umbral functional L[xⁿ] = a(n), where S is the shift operator.
- Inverting the operator gives a(n) = Σ_k ψ_k Δᵏ\[xⁿ\](1), where Σ ψ_k wᵏ = 1/(1 − w² − w³/2).
- Odd prime powers then follow from Euler's theorem.
- For powers of 2, a sharp estimate v₂(Δᵏ\[xⁿ(x^{2^{e−1}} − 1)\](1)) ≥ e + ⌊k/3⌋ beats the denominators v₂(ψ_k) ≥ −⌊k/3⌋. The estimate uses Mahler coefficients and Waring's formula, with a finite range k ≤ 15 checked by computer.

## A277060: a short alternative proof (already proved by Epstein)

Paper: [`paper/a277060_short_proof.pdf`](../paper/a277060_short_proof.pdf). Script: `scripts/a277060.py`.

P. Bala's congruences a(p−1) ≡ 1 (mod p⁴) and a(p²−1) ≡ 1 (mod p⁵) for [A277060](https://oeis.org/A277060) were **first proved by A. R. Epstein (2026)**, linked from the OEIS entry. Here we give an independent short proof. It uses a product formula for the summands, splits the sum by residue classes mod p, and needs only the classical facts Σ k⁻ʲ ≡ 0 (mod p).

## A296056: a product formula for the "Catbert" determinants

Paper: [`paper/a296056_catbert.pdf`](../paper/a296056_catbert.pdf). Script: `scripts/a296056.py` (needs sympy).

Let A_n be the matrix with entries 1/C(i+j−2), where C(k) is the k-th Catalan number. The OEIS comment at [A296056](https://oeis.org/A296056) still calls the integrality of det(A_n⁻¹) a conjecture, but it **follows from T. M. Richardson's 2020 theorem** that A_n⁻¹ has integer entries ([arXiv:2005.08939](https://arxiv.org/abs/2005.08939)). We give a different proof that also yields an explicit product formula:
- det A_n is a Hankel determinant of beta-type moments, which evaluates through the norms of the Jacobi polynomials.
- This gives a(n+1)/a(n) = 4 C(2n−1)² (4n−1)(2n−1)²(2n−3) / (3(n+1)).
- Kummer's theorem shows this ratio is an integer.

## A183069 / A003162 / A003161 / A333592: Bala's supercongruence, full proof (independent; first proved by Wentao Li)

Paper: [`paper/a183069_supercongruence.pdf`](../paper/a183069_supercongruence.pdf). Script: `scripts/a183069.py` (standard library; 11,070 checks).

For a(n) = Σ_k ((n−k)/n)·C(n+k−1,k)² ([A183069](https://oeis.org/A183069)), P. Bala conjectured that a(np^k) ≡ a(np^{k−1}) (mod p^{3k}) for all primes p ≥ 5. The same conjecture is recorded at [A003162](https://oeis.org/A003162) and [A003161](https://oeis.org/A003161).

**This was first proved by Wentao Li (October 2026)** in Lean, recorded in [google-deepmind/formal-conjectures PR #7108](https://github.com/google-deepmind/formal-conjectures/pull/7108). We give an independent, short human-readable proof:
- Pfaff's transformation and a telescoping identity give a(N) = (3u(N) − C(2N,N)²)/2, where u(N) = C(2N,N)·Σ_j ((N−j)/(N+j))·C(N,j)².
- The terms with p | j match termwise by Jacobsthal's congruence.
- The terms with p ∤ j cancel by Jacobsthal again.
- The A003161/A003162 consequences use the cubic ballot identity of Miana–Ohtsuka–Romero.

## A333593: Bala's supercongruence, full proof (new); also the family a_{A,B}

Paper: [`paper/a333593_supercongruence.pdf`](../paper/a333593_supercongruence.pdf). Script: `scripts/a333593.py` (standard library).

For a(n) = Σ_{k=0..n} (−1)^{n+k} C(n+k−1,k)² ([A333593](https://oeis.org/A333593)), P. Bala conjectured (2020) that a(mp^r) ≡ a(mp^{r−1}) (mod p^{3r}) for all primes p ≥ 5. He proved only the case a(p) ≡ 0 (mod p³). **We prove the full conjecture.** The proof also covers Bala's two-parameter family a_{A,B}(n) = Σ_{k=0..An} (−1)^{n+k} C(Bn+k−1,k)² for all A, B ≥ 1. The B ≤ −1 case is checked numerically only.
- Terms with p | k: these match a(n/p) termwise, by Jacobsthal's congruence.
- Terms with p ∤ k: these reduce to Σ_{K<N} (−1)^K C(N+K,K)² ψ(K), where ψ is an alternating sum of inverse squares.
  - ψ expands in odd powers of p(2K+1).
  - A new odd-symmetry lemma finishes the proof: Σ_{K<L} (−1)^K C(M+K,K)² φ(K) ≡ 0 (mod p^{min(v(L),v(M))}) for every φ with φ(−1−x) = −φ(x). The lemma is proved by induction on the valuation, using Jacobsthal.
- Prior work: we found no proof in the OEIS entry, in open-math-agents, or by web search (29 Nov 2026).

## A122251 / A122250: numerators of the Hankel transform of 1/(pn+1)

Paper: [`paper/a122251_hankel.pdf`](../paper/a122251_hankel.pdf). Script: `scripts/a122251.py`.

The comments at [A122251](https://oeis.org/A122251) conjecture that for every prime p the numerators of the Hankel transform of 1/(pn+1) are (p²)^{Σ_{k≤n} Σ_j ⌊k/pʲ⌋}. We prove this. The Hankel matrix is a Cauchy matrix, and a counting argument shows that every prime other than p cancels.

## Bala-type periodicity conjectures for e.g.f.s G(eˣ−1): 26 OEIS entries

Paper: [`paper/bala_egf_periodicity.pdf`](../paper/bala_egf_periodicity.pdf). Script: `scripts/bala_egf.py`.

Many OEIS entries (mostly by P. Bala) conjecture eventual periodicity mod k with period dividing φ(k). We check entry by entry that 26 of them have e.g.f. G(eˣ−1) with G integral (or with only powers of 2 in the denominators), so they follow from the general theorem, first proved by P. Danesh (2026):
- A004123, A002050, A080253, A006531, A167137, A305550, A052895, A064618, A354242, A354253, A320352, A355409, A301921, A306082, A316142, A316143, A316144, A215066, A259533, A162314;
- prime-modulus variants: A220181, A338040, A122399;
- odd primes only: A224899, A221077, A195415.

## Bala periodicity for A179929, A276371, A365777, A365782, A365794 (with a counterexample at k = 4)

Paper: [`paper/bala2_periodicity.pdf`](../paper/bala2_periodicity.pdf). Script: `scripts/bala2.py`.

Bala conjectured that each of these sequences, taken mod any positive integer k, is eventually periodic with period dividing φ(k). Their e.g.f.s G(e^{λx}−1) have non-integral G, so the integral theorem does not apply.
- **A179929:** proved for every k; the period even divides λ(k).
- **A276371, A365777, A365782, A365794:** proved for every k ≠ 4.
- **k = 4 is false for these four:** a(n+2) − a(n) ≡ 2 (mod 4), so the period mod 4 is 4, which does not divide φ(4) = 2. The modulus-4 counterexample for A365777 and A365794 was found earlier and formalized in Lean by AttaQ ([open-math-agents #27983](https://github.com/lefttosolve2/open-math-agents/pull/27983), [#27885](https://github.com/lefttosolve2/open-math-agents/pull/27885)); we make no priority claim for it.

## Plane-partition congruences (A049505, A005157; also A008793): independent proofs

Paper: [`paper/pp_congruences.pdf`](../paper/pp_congruences.pdf). Script: `scripts/plane_partitions.py`.

Independent, human-readable proofs of P. Bala's 2023 congruences:
- symmetric plane partitions ([A049505](https://oeis.org/A049505)): S(p) ≡ 2^((p+1)/2) (mod p³), and its two companions at p² and p³;
- totally symmetric plane partitions ([A005157](https://oeis.org/A005157)): T(p) ≡ 2^((p±…)/6) (mod p²);
- as a remark, the calisson-tiling congruence at [A008793](https://oeis.org/A008793).

**These are not new:** sorry-free Lean proofs already exist in the [lefttosolve2/open-math-agents](https://github.com/lefttosolve2/open-math-agents) repository (`proofs/oeis-a005157.lean`, `proofs/oeis-a049505.lean`, and PR #13260 for A008793). We make no priority claim.

## A262242 and A117547: Barker's conjectures, via exponential Diophantine equations

Write-up: [`notes/a262242_a117547.md`](../notes/a262242_a117547.md). Script: `scripts/a262242_a117547.py` (needs sympy).

- **[A262242](https://oeis.org/A262242)** (triangular numbers of the form 2^x + 2^y). Barker's closed form a(n) = 2^{n−5}(2^n+4), his recurrence and his g.f. follow from **Szalay's theorem (2002)** on 2^a + 2^b + 1 = z².
- **[A117547](https://oeis.org/A117547)** (k with 2k²+1 a perfect power). We show 2k² + 1 = yⁿ (n ≥ 3) has only k = 11, which the OEIS page calls the "only known" solution. The argument: unique factorization in ℤ[√−2], then the **Bilu–Hanrot–Voutier** primitive divisor theorem to get p ≤ 13, then a finite check. Barker's recurrence and g.f. follow.

The deep inputs are published theorems; the reductions and finite checks are ours. As of 29 Nov 2026, neither OEIS page cites a proof, and both are listed as open in [open-math-agents](https://github.com/lefttosolve2/open-math-agents).

## A286885 (Sun): 6n+1 = x²+3y²+54z². Proved, using the Lean proofs of Dirichlet GRH and of RH for elliptic curves

Paper: [`paper/a286885_ternary_grh.pdf`](../paper/a286885_ternary_grh.pdf). Code: `scripts/a286885/`.

- **Exact formula.** The genus of the form has two classes. Together with Siegel's formula for x²+3y²+6z², this gives, for squarefree N ≡ 1 (mod 6), r(N) = (2/3)(h(−8N) + c(N)).
- **The cusp part.** c(N) is the coefficient of a weight-3/2 Hecke eigenform whose Shimura lift is the elliptic curve **54b1**. By Waldspurger's theorem, c(N)² = κ√N·L(1, E⊗χ₋₈N), with κ = 1.551740553690…
- **Conditional theorem.** Combine Chandee's explicit GRH bound for L(1, E⊗χ) with the Lamzouri–Li–Soundararajan explicit GRH lower bound for L(1, χ), coupled through the shared χ(p). Then every squarefree N ≥ 1.25·10⁹ is represented, and the bound is in fact effective from about 4·10⁵. Together with the verification to 2.1·10¹², this proves the conjecture **assuming GRH** for L(s, χ₋₈N) and L(s, E⊗χ₋₈N).
- **The hypotheses are now theorems (29 Dec 2026).** GRH for Dirichlet L-functions, including RH, is Alpöge's Lean proof (Nov 2026). The twist of 54b1 by −8N is an elliptic curve over Q, so RH for L(s, E⊗χ₋₈N) is OpenAI's Lean theorem `OAI.NumberTheory.EllipticCurve.LSeries.riemann_hypothesis` (19 Dec 2026; Sutherland's checks pass). Neither has been refereed. The Waldspurger constant κ is now enclosed rigorously by ball arithmetic (`scripts/a286885/kappa_certify.py`).
- **Unconditional results.** The conjecture is verified for all 6n+1 ≤ 2.1·10¹² (3.5·10¹¹ values, z ≤ 68), and holds for all sufficiently large n by Duke–Schulze-Pillot.

Related work: as of 30 Nov 2026, [open-math-agents](https://github.com/lefttosolve2/open-math-agents) has unconditional Lean reductions for A286885 (credited to @dogaozden). They cover prime 6n+1, which equal x²+3y² with z=0, and composite 6n+1 with n ≤ 2000; the general case is marked open there.

The earlier status note (elementary approaches that fail) is [`notes/a286885_partial.md`](../notes/a286885_partial.md).

## A193236, A193237, A202210, A111984, A202438: Bala's mod 5 / mod 7 congruences (independent proof; Lean proofs already in open-math-agents)
For F = Σ (2n+1) cⁿ (±x)^{n(n+1)/2} with **any** integer c, the coefficients of F^{±1/3} satisfy a(5n+4) ≡ 0 (mod 5), and the coefficients of F^{−1/3} satisfy a(7n+5) ≡ 0 (mod 7). This proves P. Bala's 2021 conjectures for [A193236](https://oeis.org/A193236) and [A193237](https://oeis.org/A193237) (mod 5 and mod 7), [A202210](https://oeis.org/A202210) and [A111984](https://oeis.org/A111984) (mod 5), and [A202438](https://oeis.org/A202438) (mod 7). Proof: split off a p-th power (G^p ≡ G(x^p) mod p), which reduces the claim to F^k. Then 8T_n+1 = (2n+1)², and the squares mod 5 and mod 7 force some factor (2nᵢ+1) to be ≡ 0. The mod 25 conjecture for A202438 remains open. **Prior proofs:** sorry-free Lean proofs for all five entries were already in [open-math-agents](https://github.com/lefttosolve2/open-math-agents) (`proofs/oeis-a193236.lean` etc.) by 29 Nov 2026. Our proof is independent. Our statement for arbitrary integer c goes beyond those Lean statements, which fix c (e.g. c = −3 for A193236). Write-up: [`notes/theta_cube_root_congruences.md`](../notes/theta_cube_root_congruences.md). Script: `scripts/theta_cube_root.py`.

## A007820: m² divides S(2m, m) for odd m (Bala's conjecture; independent proof, first proved in Lean in open-math-agents)
More generally, for odd m and odd k: S(m+k, m) ≡ (mk/2)·h_{k−1}(R) (mod m²), where R = {−(m−1)/2,…,(m−1)/2}. So m² | S(m+k, m) whenever m | k. Proof: write S(m+k,m) = h_k(1,…,m) and shift each j into the symmetric residue set R. Odd-degree h_j(R) vanish, and the first-order term is computed exactly by the translation identity Σᵢ∂ᵢh_k = (n+k−1)h_{k−1}. For m = p prime the exponent is exact (v_p(S(2p,p)) = 2 for 3 ≤ p < 400). For composite m it can be larger, e.g. v₃(S(18,9)) = 5; an earlier version of this entry stated this wrongly. **Prior proof:** a sorry-free Lean proof of Bala's conjecture (credit @grp06) was already in [open-math-agents](https://github.com/lefttosolve2/open-math-agents) (`proofs/oeis-a007820.lean`) by 29 Nov 2026. Ours is independent; the general S(m+k, m) congruence is the extra content. Write-up: [`notes/a007820_central_stirling.md`](../notes/a007820_central_stirling.md). Script: `scripts/a007820_verify.py`.

## Bala's fractional-factorial integrality conjectures: 24 OEIS entries, plus A324478 (independent proofs; Lean proofs already in open-math-agents)
P. Bala conjectured that for many integral factorial ratios u(n), the values u(n/2), u(n/3) and u(n/4) are integers, with x! = Γ(x+1). We prove all 24 such conjectures: A061164, A295433/A347856, A295437 (n/2, n/3), A295445/A364175, A295454, A295456 (n/2, n/3), A295458 (n/2, n/3), A295460 (n/2, n/4), A295464, A295465, A295468, A295470, A295471, A295475, A295477 (n/2, n/4), A295479, A295481, A347855 and A347857.
- **Theorem A** extends Landau's criterion. If the non-integer fractional parts pair off between numerator and denominator, and L(v) = Σ±⌊c_i v⌋ ≥ 0, then v_p ≥ 0 for every p ∤ D.
- For the primes p | D we use Legendre's formula, which gives linear growth, plus a finite exact check.
- **Prior work:** [open-math-agents](https://github.com/lefttosolve2/open-math-agents) already had sorry-free Lean proofs for every entry listed here, including A324478, by 29 Nov 2026 (`proofs/oeis-a061164.lean`, `proofs/oeis-a2954xx.lean`, `proofs/oeis-a3478xx.lean`, `proofs/oeis-a324478.lean`, `proofs/oeis-a364175.lean`). We have not checked that each Lean statement covers every n/2, n/3, n/4 variant. Our proofs are independent; Theorem A, the general criterion, is the extra content. Also, A364175 (= A295445 at n/3) was proved earlier by D. Radcliffe (Jul 2026, linked on the OEIS page); ours is an independent proof of that case.
- **A324478:** we also prove Bala's conjecture that ((4r)!/(8·r!))·(4n)!/(n!(n+r)!³) is an integer. Odd p is a floor inequality; p = 2 is a minimum-weight path computation over binary carries.

Write-up: [`notes/bala_fractional_factorials.md`](../notes/bala_fractional_factorials.md). Scripts: `scripts/bala_fractional/`.

## A035378: Bala's mod 5 congruences for the strange series at q = −1 (independent proof; all three congruences already proved in Lean in open-math-agents)
a(n) = [xⁿ] Σ_k (x−1;x−1)_k. Bala's a(5n+3) ≡ a(5n+4) ≡ 0 (mod 5) **was already proved** by A. Goswami (arXiv:2006.09659, Remark 3.4, even mod 5^λ). All three mod 5 congruences, including a(5n+2) ≡ 2a(5n+1), were also already proved in Lean in [open-math-agents](https://github.com/lefttosolve2/open-math-agents) (`proofs/oeis-a035378.lean`, credit @sntntHb, present by 29 Nov 2026). We give an independent proof of a(5n+2) ≡ 2a(5n+1) (mod 5), its lift a(5^λm−4) ≡ 3a(5^λm−3) (mod 5^λ), and a (p+1)/2-dimensional family of mod-p linear relations for every prime p ≥ 5. Method: Zagier's strange identity at ζ = −1 gives an L-value formula with the character χ₁₂χ₈. The Guerzhoy–Kent–Rolen p-adic lemma then applies, followed by Lucas/Kummer digit arguments. Write-up: [`notes/a035378_strange_series.md`](../notes/a035378_strange_series.md). Scripts: `scripts/a035378/`.

## Bala's q-series "exponent" conjectures: A174114, A266883, A039825, A054925, A132411 (independent proofs; Lean proofs of most already in open-math-agents)
Each series, e.g. Σ qⁿ ∏_{k≥2n}(1−q^k), equals an explicit sum over triangular or square exponents. All five follow from Euler's Σxᵐ/(q;q)ₘ = 1/(x;q)_∞, split into even and odd parts with q = p², together with Gauss's ψ and φ products. A132411 holds in corrected form: the series is Σ_{m≥1} q^{m²−1}, so the term a(1) = 1 is not an exponent. **Prior proofs:** [open-math-agents](https://github.com/lefttosolve2/open-math-agents) already had sorry-free Lean proofs for A174114, A266883, A039825 and A132411 (as formalized there) by 29 Nov 2026. It also has proofs for A268539 and A165718, which an earlier version of this entry called still open. Its A054925 file concerns a different conjecture (a prime statement), so our A054925 identity is not covered by it. **Not proved here:** A268539 and A165718 (false theta series). Both are verified to q^599, and A165718 is reduced via Rogers–Fine to Σ q^{2n²+3n}/(−q;q)_{2n+2}. Write-up: [`notes/bala_qseries_exponents.md`](../notes/bala_qseries_exponents.md). Scripts: `scripts/bala_qseries/`.

## A058265: Bala's product formula for the tribonacci constant (classical in substance)
With the exponents read as exp(−π√11) and exp(−π/√11) (the OEIS formula has the sign and the parentheses wrong), A(e^{−π√11})·A(e^{−π/√11})/√2 = t, where A = ∏(1+x^{2n+1})/(1−x^{2n+1}). Proof: the left side equals 𝔣(√−11)³/2 (Weber). The value j((1+√−11)/2) = −2¹⁵ and two resultants then show that 𝔣(√−11) is the real root of x³−2x²+2x−2, and that x³/2 is the tribonacci constant. The underlying fact (Weber class polynomial for D = −44) is classical, so this is mainly a verification of the exact product form. Write-up: [`notes/a058265_tribonacci_weber.md`](../notes/a058265_tribonacci_weber.md). Scripts: `scripts/a058265/`.

## Bala's p^{3r+3} supercongruences: the full A357508 family (new); A352655, A357506, A357507 for all p ≥ 5, r ≥ 2 (new, not refereed)
**Theorem 1.** Let w(n) = Σ eᵢ C(aᵢn, bᵢn) satisfy Σ eᵢ aᵢbᵢ(aᵢ−bᵢ)C(aᵢ,bᵢ) = 0. Then w(p^r) ≡ w(p^{r−1}) (mod p^{3r+3}) for all p ≥ 5 and r ≥ 2.

This proves Bala's conjecture on the [A357508](https://oeis.org/A357508) page for the whole family u(n) = C((m+2)n,(k+1)n) − C(m,k)C((m+2)n,n). Only m = 2, k = 1 was previously settled, in Lean, by open-math-agents. The proof expands log Γ_p(1+pM): even terms vanish, the M³ term cancels by the balance condition, and higher terms are negligible for r ≥ 2.

**Apéry siblings.** [A352655](https://oeis.org/A352655), [A357506](https://oeis.org/A357506) and the r ≥ 2 part of [A357507](https://oeis.org/A357507) all follow from an explicit "Hypothesis Q". Q says that, mod p^{3r+3}, the Apéry numbers at p^r and p^r−1 move by fixed multiples of the Γ_p coefficient d₃.
- **Proved for A005258 and p ≥ 7.** This settles Bala's conjectures for **A352655 and A357506 (all r ≥ 2, p ≥ 7)**. The method has four parts:
  - a symmetry 𝔅(−1−n) = (−1)ⁿB(n), so both lines of Q become one statement;
  - a Γ_p block kernel;
  - creative-telescoping moment recursions;
  - Taylor coefficients in N.
- This extends Liu's mod p^{3m+1} theorem (arXiv:2404.16636) to p^{3m+3} on prime powers. It uses two cited harmonic-sum congruences and symbolic computation, and has not been refereed. Write-up: [`notes/bala_p3r3_hypothesisQ.md`](../notes/bala_p3r3_hypothesisQ.md).
- **A005259 half (A357507): also proved for p ≥ 7.** It uses a 3-dimensional moment basis with a polynomial telescoping certificate and needs no harmonic-sum congruences. Write-up: [`notes/bala_p3r3_hypothesisQ_part2.md`](../notes/bala_p3r3_hypothesisQ_part2.md). So **all three of A352655, A357506 and A357507 are proved for p ≥ 7, r ≥ 2.**
- **p = 5: proved (computer-assisted).** It uses exact 5-adic coefficients to precision 5^77, direct computation for ν = 1, 2, and certified bounds beyond. `scripts/bala_p3r3/p5/run_all.sh` reruns it in about 3 minutes. Write-up: [`notes/bala_p3r3_hypothesisQ_p5.md`](../notes/bala_p3r3_hypothesisQ_p5.md). **So A352655, A357506 and A357507 hold for every prime p ≥ 5 and all r ≥ 2** (not refereed).

Write-up: [`notes/bala_p3r3_supercongruences.md`](../notes/bala_p3r3_supercongruences.md). Scripts: `scripts/bala_p3r3/`.

## A228143 and Sun's companion conjecture for the ζ(2)-Apéry numbers: positivity of b(n) and the n²-asymptotics (new)
**New results:**
- **Positivity.** The ζ(2) Apéry numbers B_n = A005258 satisfy B_n = ∫ xⁿρ(x)dx, where ρ > 0 on [−φ⁻⁵, φ⁵]. The proof uses Stieltjes inversion of Beukers' weight-1 Γ₁(5) parametrization. Hence b(n) = det[B_{i+j}] > 0, which, combined with Zhu–Sun (2018) for 10ⁿ | b(n), completes Sun's conjecture that b(n)/10ⁿ is a positive integer.
- **Asymptotics.** Via Erdős–Turán and Stahl–Totik: b(n)^{1/n²} → 5√5/4, and a(n)^{1/n²} → (1+√2)⁴/4. The second is Kotesovec's conjecture; it uses Edgar's density (arXiv:2005.10733).
- **Counterexample.** det[B_{i+j+1}]_{0..10} < 0, so B_n is **not** a Stieltjes moment sequence. This refutes the B-part of Wang–Zhu Conjecture 5.2.

**Already known:** 24ⁿ | a(n) and 10ⁿ | b(n) (Zhu–Sun 2018); the integrality of A(x/3)^{1/8} (AlphaProof Nexus 2026).

**Still open:** p | b((p−1)/2) for the stated primes (verified for p < 400).

Write-up: [`notes/a228143_apery_hankel.md`](../notes/a228143_apery_hankel.md). Scripts: `scripts/a228143/`.

## A244973: Sun's (pn)³ supercongruence: proved for all n (new; the last step uses Coleman theory)
Z.-W. Sun conjectured (arXiv:1610.03384, Conj. 5.6) that (a(pn) − a(n))/(pn)³ ∈ Z_p for all n and all p > 5, where a(n) = Σ(−1)^k C(n,k)²C(2k,k). Sun proved the case p ∤ n. The proof has three steps:

1. **p² ∤ n (elementary).** Block telescoping reduces the conjecture to congruences KL_t for Φ(n) = p²H(pn) − H(n), where H(n) = Σ(−1)^k C(2k,k)/k². KL₁ follows from Sun's identity H(n) = (2/5)[W(n) − 2H_n^{(2)}] at n = 2p−1. Write-up: [`notes/a244973_sun_pn3.md`](../notes/a244973_sun_pn3.md).
2. **Λ-reduction (elementary).** Φ(N) ≡ Λ_p·Σ_{j<N}(−1)^j C(2j,j) (mod p³N) for a single constant Λ_p. So the full conjecture ⟺ Λ_p = 0. Finite computations already prove the cases v_p(n) ≤ 2 for 7 ≤ p < 100, and v_p(n) ≤ 6 for p = 7. Write-up: [`notes/a244973_lambda_reduction.md`](../notes/a244973_lambda_reduction.md).
3. **Λ_p = 0 (Coleman integration).**
   - Λ_p = (5/p)√5·D(−φ^{−2}), where D = p²𝔊 − 𝔊∘σ is a Frobenius-twisted dilogarithm with 𝔊 = −2Li₂(−c) − 2log²(1+c).
   - Since ζ_p(2) = 0, the p-adic Landen, duplication, inversion and reflection equations give Li₂,p(φ^{−2}) = −log_p²φ. This is the p-adic shadow of Li₂(φ^{−2}) = π²/15 − log²φ. Hence Λ_p = 0.
   - Checks: the weight-1 analogue reproduces the computed nonzero constant exactly, and Li₂,p(φ^{−2}) + log_p²φ ≡ 0 mod p⁸ (p = 11, 19, 29).
   - Write-up: [`notes/a244973_lambda_zero_coleman.md`](../notes/a244973_lambda_zero_coleman.md).

**Caveat:** step 3 cites standard facts of Coleman integration (functoriality under a rigid Frobenius lift, the identity principle, and Li₂(1) = 0). None of this is refereed. Consolidated summary: [`notes/a244973_full_proof.md`](../notes/a244973_full_proof.md). Scripts: `scripts/a244973/`.

## A049997: Fibonacci products that are perfect powers (known theorem; citation only)

Sun's 2025 conjecture is a direct corollary of **Bugeaud–Luca–Mignotte–Siksek**, Crelle 611 (2007), Theorem 3. Their theorem says the only solutions of F_mF_n = y^p with 2 ≤ m < n are F_2F_6, F_3F_6 and F_2F_12. Details: [`notes/a049997_fibonacci_products.md`](../notes/a049997_fibonacci_products.md).

## A030063: no Diophantine quintuple (known theorem; citation only)

The open statement for [A030063](https://oeis.org/A030063) says there are no five distinct positive integers with xy+1 a square for every pair. This is exactly the theorem of **He, Togbé and Ziegler**, Trans. AMS 371 (2019). We record the citation in [`notes/a030063_quintuples.md`](../notes/a030063_quintuples.md); there is no new mathematics here.

## A188475 and A002067: independent proofs (Lean proofs already exist)

**These are not new.** Sorry-free Lean proofs of both already exist in [lefttosolve2/open-math-agents](https://github.com/lefttosolve2/open-math-agents) (`proofs/oeis-a188475.lean`, `proofs/oeis-a002067.lean`), adapted from The Omega Institute's [trureturing](https://github.com/The-Omega-Institute/trureturing). We found them after finishing and make no priority claim.

- **[A188475](https://oeis.org/A188475)** (P. Barry): the Hankel transform of A137398(n+1) is (2n³+3n²+n+3)/3. We give an explicit J-fraction, prove its tail identity symbolically in k, and then telescope via Heilermann's formula. Write-up: [`notes/a188475_hankel.md`](../notes/a188475_hankel.md). Script: `scripts/a188475.py` (needs sympy).
- **[A002067](https://oeis.org/A002067)** (D. Callan, 2017): a(n) equals the Hafnian of u(i,j) = i, and also the total weight of Dyck paths with weight Π (position × height). The Hafnian counts increasing triangular cacti, whose e.g.f. satisfies B′ = exp(B²/2). Callan's own opener-set formula then gives the Dyck weight. Write-up: [`notes/a002067_callan.md`](../notes/a002067_callan.md). Script: `scripts/a002067.py`.

**Note on prior work (added 28 Nov 2026):** Dyck paths with nondecreasing peaks (A048285) were enumerated by J.-G. Penaud and O. Roques (2002). Their generating function may already be equivalent to Bala's form, so our proof may only be a reformulation of known results; we have not been able to check their paper.

See also the separate repositories:
- [isthmus-free-toroidal-maps](https://github.com/markprizmic1-source/isthmus-free-toroidal-maps) (proof of the conjectured g.f. for [A343093](https://oeis.org/A343093))
- [cyclic-latin-transversals](https://github.com/markprizmic1-source/cyclic-latin-transversals) (new terms of [A006717](https://oeis.org/A006717)/[A003111](https://oeis.org/A003111))
