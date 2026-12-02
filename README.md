# Proofs of conjectures from the OEIS

**Top-1000 run (2–3 Dec 2026):** see [notes/top1000/INDEX.md](notes/top1000/INDEX.md).

Short, self-contained proofs of conjectured generating functions recorded in the [OEIS](https://oeis.org). Each comes with a script that checks it against the data.

Paper: [`paper/five_oeis_conjectures.pdf`](paper/five_oeis_conjectures.pdf)

| Sequence | Conjecture (by) | Proof idea | Script |
|---|---|---|---|
| [A048285](https://oeis.org/A048285) | Dyck paths with nondecreasing peaks: Σ (x(1−x))ⁿ / Π_{i=2..n+1} (1−2x+xⁱ) (P. Bala, 2017) | recursion on the height of each peak, plus 1−2x+xⁱ = (1−x)(1−x−…−x^{i−1}) | `scripts/a048285.py` |
| [A225114](https://oeis.org/A225114) | skew partitions without empty rows/columns: 1/(2 − S), where S is the continued fraction with numerators x,x,x²,x²,… (M. Kurkov, 2024) | split into connected components (parallelogram polyominoes); odd contraction of S gives the Bousquet-Mélou–Viennot J-fraction | `scripts/a225114.py` |
| [A167638](https://oeis.org/A167638) | 1 + x³·exp(Σ g(n,x) x^{2n}/n) (P. Bala, 2024) | logarithmic g.f. of Σ_k C(n,k)² y^k, then algebra | `scripts/a167638.py` |
| [A237757](https://oeis.org/A237757) | Σ q^{2(n+1)²} / (q;q)_{2n+1} (P. Bala, 2021) | partitions into exactly 2m parts ≥ m, minus those with all parts ≥ m+1 | `scripts/a237757.py` |
| [A118301](https://oeis.org/A118301), [A118302](https://oeis.org/A118302) | limits of alternating sums of 1/(x;x²)ₙ (P. Bala, 2021) | telescoping, then Fine's refinement of Euler's partition theorem | `scripts/a118301.py`, `scripts/fine_refinement.py` |

## A208425: Sun's supercongruence (already proved by Pan and Sun, 2020)

Paper: [`paper/a208425_supercongruence.pdf`](paper/a208425_supercongruence.pdf). Script: `scripts/a208425.py`.

**Correction:** Z.-W. Sun's conjecture that (a(pn) − a(n))/(pn)³ is a p-adic integer ([A208425](https://oeis.org/A208425)) was **proved in full by H. Pan and Z.-W. Sun** ([arXiv:2012.05121](https://arxiv.org/abs/2012.05121), Theorem 1.2; Frontiers in Combinatorics and Number Theory 2 (2026)). We missed this at first because the OEIS page and DeepMind's formal-conjectures still list the conjecture as open.

Their proof uses MacMahon's identity to write a(n) = Σ_k C(n,k)³(−ω)^{2k−n}, where ω is a cube root of unity. The paper now presents:
- their argument, credited;
- our weaker independent result a(pn) ≡ a(n) (mod p³) for all n, via block sums;
- a stronger blockwise statement that, as far as we know, is still open.

## Periodicity of A370092 modulo k (independent proof of Bala's conjecture)

Paper: [`paper/a370092_periodicity.pdf`](paper/a370092_periodicity.pdf). Script: `scripts/a370092.py`.

For a(n) with e.g.f. 2eˣ/(1 + eˣ + e²ˣ − e³ˣ) ([A370092](https://oeis.org/A370092)), P. Bala (2024) conjectured that a(n) mod k is eventually periodic with period dividing φ(k), for every k > 2. **This was first proved by P. Danesh** ([Cambridge Open Engage preprint, 26 Aug 2026](https://doi.org/10.33774/coe-2026-4d6jr)), together with the A000670 general case; we found that preprint after our work. A second independent proof, with Lean 4, is by [Mishra and Senthilkumar](https://github.com/anshM123/OEIS-A370092). Our proof is independent and uses a different method. The paper also gives an independent proof of Bala's more general conjecture at [A000670](https://oeis.org/A000670) (e.g.f. G(eˣ−1) with G integral; there the period even divides the Carmichael function λ(k)).

Proof idea:
- The e.g.f. identity says L[(1+S+S²−S³)P] = 2P(1) for the umbral functional L[xⁿ] = a(n), where S is the shift operator.
- Inverting the operator gives a(n) = Σ_k ψ_k Δᵏ[xⁿ](1), where Σ ψ_k wᵏ = 1/(1 − w² − w³/2).
- Odd prime powers then follow from Euler's theorem.
- For powers of 2, a sharp estimate v₂(Δᵏ[xⁿ(x^{2^{e−1}} − 1)](1)) ≥ e + ⌊k/3⌋ beats the denominators v₂(ψ_k) ≥ −⌊k/3⌋. The estimate uses Mahler coefficients and Waring's formula, with a finite range k ≤ 15 checked by computer.

## A277060: a short alternative proof (already proved by Epstein)

Paper: [`paper/a277060_short_proof.pdf`](paper/a277060_short_proof.pdf). Script: `scripts/a277060.py`.

P. Bala's congruences a(p−1) ≡ 1 (mod p⁴) and a(p²−1) ≡ 1 (mod p⁵) for [A277060](https://oeis.org/A277060) were **first proved by A. R. Epstein (2026)**, linked from the OEIS entry. Here we give an independent short proof. It uses a product formula for the summands, splits the sum by residue classes mod p, and needs only the classical facts Σ k⁻ʲ ≡ 0 (mod p).

## A296056: a product formula for the "Catbert" determinants

Paper: [`paper/a296056_catbert.pdf`](paper/a296056_catbert.pdf). Script: `scripts/a296056.py` (needs sympy).

Let A_n be the matrix with entries 1/C(i+j−2), where C(k) is the k-th Catalan number. The OEIS comment at [A296056](https://oeis.org/A296056) still calls the integrality of det(A_n⁻¹) a conjecture, but it **follows from T. M. Richardson's 2020 theorem** that A_n⁻¹ has integer entries ([arXiv:2005.08939](https://arxiv.org/abs/2005.08939)). We give a different proof that also yields an explicit product formula:
- det A_n is a Hankel determinant of beta-type moments, which evaluates through the norms of the Jacobi polynomials.
- This gives a(n+1)/a(n) = 4 C(2n−1)² (4n−1)(2n−1)²(2n−3) / (3(n+1)).
- Kummer's theorem shows this ratio is an integer.

## A183069 / A003162 / A003161 / A333592: Bala's supercongruence, full proof (independent; first proved by Wentao Li)

Paper: [`paper/a183069_supercongruence.pdf`](paper/a183069_supercongruence.pdf). Script: `scripts/a183069.py` (standard library; 11,070 checks).

For a(n) = Σ_k ((n−k)/n)·C(n+k−1,k)² ([A183069](https://oeis.org/A183069)), P. Bala conjectured that a(np^k) ≡ a(np^{k−1}) (mod p^{3k}) for all primes p ≥ 5. The same conjecture is recorded at [A003162](https://oeis.org/A003162) and [A003161](https://oeis.org/A003161).

**This was first proved by Wentao Li (October 2026)** in Lean, recorded in [google-deepmind/formal-conjectures PR #7108](https://github.com/google-deepmind/formal-conjectures/pull/7108). We give an independent, short human-readable proof:
- Pfaff's transformation and a telescoping identity give a(N) = (3u(N) − C(2N,N)²)/2, where u(N) = C(2N,N)·Σ_j ((N−j)/(N+j))·C(N,j)².
- The terms with p | j match termwise by Jacobsthal's congruence.
- The terms with p ∤ j cancel by Jacobsthal again.
- The A003161/A003162 consequences use the cubic ballot identity of Miana–Ohtsuka–Romero.

## A333593: Bala's supercongruence, full proof (new); also the family a_{A,B}

Paper: [`paper/a333593_supercongruence.pdf`](paper/a333593_supercongruence.pdf). Script: `scripts/a333593.py` (standard library).

For a(n) = Σ_{k=0..n} (−1)^{n+k} C(n+k−1,k)² ([A333593](https://oeis.org/A333593)), P. Bala conjectured (2020) that a(mp^r) ≡ a(mp^{r−1}) (mod p^{3r}) for all primes p ≥ 5. He proved only the case a(p) ≡ 0 (mod p³). **We prove the full conjecture.** The proof also covers Bala's two-parameter family a_{A,B}(n) = Σ_{k=0..An} (−1)^{n+k} C(Bn+k−1,k)² for all A, B ≥ 1. The B ≤ −1 case is checked numerically only.
- Terms with p | k: these match a(n/p) termwise, by Jacobsthal's congruence.
- Terms with p ∤ k: these reduce to Σ_{K<N} (−1)^K C(N+K,K)² ψ(K), where ψ is an alternating sum of inverse squares.
  - ψ expands in odd powers of p(2K+1).
  - A new odd-symmetry lemma finishes the proof: Σ_{K<L} (−1)^K C(M+K,K)² φ(K) ≡ 0 (mod p^{min(v(L),v(M))}) for every φ with φ(−1−x) = −φ(x). The lemma is proved by induction on the valuation, using Jacobsthal.
- Prior work: we found no proof in the OEIS entry, in open-math-agents, or by web search (29 Nov 2026).

## A122251 / A122250: numerators of the Hankel transform of 1/(pn+1)

Paper: [`paper/a122251_hankel.pdf`](paper/a122251_hankel.pdf). Script: `scripts/a122251.py`.

The comments at [A122251](https://oeis.org/A122251) conjecture that for every prime p the numerators of the Hankel transform of 1/(pn+1) are (p²)^{Σ_{k≤n} Σ_j ⌊k/pʲ⌋}. We prove this. The Hankel matrix is a Cauchy matrix, and a counting argument shows that every prime other than p cancels.

## Bala-type periodicity conjectures for e.g.f.s G(eˣ−1): 26 OEIS entries

Paper: [`paper/bala_egf_periodicity.pdf`](paper/bala_egf_periodicity.pdf). Script: `scripts/bala_egf.py`.

Many OEIS entries (mostly by P. Bala) conjecture eventual periodicity mod k with period dividing φ(k). We check entry by entry that 26 of them have e.g.f. G(eˣ−1) with G integral (or with only powers of 2 in the denominators), so they follow from the general theorem, first proved by P. Danesh (2026):
- A004123, A002050, A080253, A006531, A167137, A305550, A052895, A064618, A354242, A354253, A320352, A355409, A301921, A306082, A316142, A316143, A316144, A215066, A259533, A162314;
- prime-modulus variants: A220181, A338040, A122399;
- odd primes only: A224899, A221077, A195415.

## Bala periodicity for A179929, A276371, A365777, A365782, A365794 (with a counterexample at k = 4)

Paper: [`paper/bala2_periodicity.pdf`](paper/bala2_periodicity.pdf). Script: `scripts/bala2.py`.

Bala conjectured that each of these sequences, taken mod any positive integer k, is eventually periodic with period dividing φ(k). Their e.g.f.s G(e^{λx}−1) have non-integral G, so the integral theorem does not apply.
- **A179929:** proved for every k; the period even divides λ(k).
- **A276371, A365777, A365782, A365794:** proved for every k ≠ 4.
- **k = 4 is false for these four:** a(n+2) − a(n) ≡ 2 (mod 4), so the period mod 4 is 4, which does not divide φ(4) = 2. The modulus-4 counterexample for A365777 and A365794 was found earlier and formalized in Lean by AttaQ ([open-math-agents #27983](https://github.com/lefttosolve2/open-math-agents/pull/27983), [#27885](https://github.com/lefttosolve2/open-math-agents/pull/27885)); we make no priority claim for it.

## Plane-partition congruences (A049505, A005157; also A008793): independent proofs

Paper: [`paper/pp_congruences.pdf`](paper/pp_congruences.pdf). Script: `scripts/plane_partitions.py`.

Independent, human-readable proofs of P. Bala's 2023 congruences:
- symmetric plane partitions ([A049505](https://oeis.org/A049505)): S(p) ≡ 2^((p+1)/2) (mod p³), and its two companions at p² and p³;
- totally symmetric plane partitions ([A005157](https://oeis.org/A005157)): T(p) ≡ 2^((p±…)/6) (mod p²);
- as a remark, the calisson-tiling congruence at [A008793](https://oeis.org/A008793).

**These are not new:** sorry-free Lean proofs already exist in the [lefttosolve2/open-math-agents](https://github.com/lefttosolve2/open-math-agents) repository (`proofs/oeis-a005157.lean`, `proofs/oeis-a049505.lean`, and PR #13260 for A008793). We make no priority claim.

## A262242 and A117547: Barker's conjectures, via exponential Diophantine equations

Write-up: [`notes/a262242_a117547.md`](notes/a262242_a117547.md). Script: `scripts/a262242_a117547.py` (needs sympy).

- **[A262242](https://oeis.org/A262242)** (triangular numbers of the form 2^x + 2^y). Barker's closed form a(n) = 2^{n−5}(2^n+4), his recurrence and his g.f. follow from **Szalay's theorem (2002)** on 2^a + 2^b + 1 = z².
- **[A117547](https://oeis.org/A117547)** (k with 2k²+1 a perfect power). We show 2k² + 1 = yⁿ (n ≥ 3) has only k = 11, which the OEIS page calls the "only known" solution. The argument: unique factorization in ℤ[√−2], then the **Bilu–Hanrot–Voutier** primitive divisor theorem to get p ≤ 13, then a finite check. Barker's recurrence and g.f. follow.

The deep inputs are published theorems; the reductions and finite checks are ours. As of 29 Nov 2026, neither OEIS page cites a proof, and both are listed as open in [open-math-agents](https://github.com/lefttosolve2/open-math-agents).

## A286885 (Sun): 6n+1 = x²+3y²+54z². Proved under GRH; verified unconditionally to 2.1·10¹²

Paper: [`paper/a286885_ternary_grh.pdf`](paper/a286885_ternary_grh.pdf). Code: `scripts/a286885/`.

- **Exact formula.** The genus of the form has two classes. Together with Siegel's formula for x²+3y²+6z², this gives, for squarefree N ≡ 1 (mod 6), r(N) = (2/3)(h(−8N) + c(N)).
- **The cusp part.** c(N) is the coefficient of a weight-3/2 Hecke eigenform whose Shimura lift is the elliptic curve **54b1**. By Waldspurger's theorem, c(N)² = κ√N·L(1, E⊗χ₋₈N), with κ = 1.551740553690…
- **Conditional theorem.** Combine Chandee's explicit GRH bound for L(1, E⊗χ) with the Lamzouri–Li–Soundararajan explicit GRH lower bound for L(1, χ), coupled through the shared χ(p). Then every squarefree N ≥ 1.25·10⁹ is represented, and the bound is in fact effective from about 4·10⁵. Together with the verification to 2.1·10¹², this proves the conjecture **assuming GRH** for L(s, χ₋₈N) and L(s, E⊗χ₋₈N).
- **Unconditional results.** The conjecture is verified for all 6n+1 ≤ 2.1·10¹² (3.5·10¹¹ values, z ≤ 68), and holds for all sufficiently large n by Duke–Schulze-Pillot.

Related work: as of 30 Nov 2026, [open-math-agents](https://github.com/lefttosolve2/open-math-agents) has unconditional Lean reductions for A286885 (credited to @dogaozden). They cover prime 6n+1, which equal x²+3y² with z=0, and composite 6n+1 with n ≤ 2000; the general case is marked open there.

The earlier status note (elementary approaches that fail) is [`notes/a286885_partial.md`](notes/a286885_partial.md).

## A193236, A193237, A202210, A111984, A202438: Bala's mod 5 / mod 7 congruences (independent proof; Lean proofs already in open-math-agents)
For F = Σ (2n+1) cⁿ (±x)^{n(n+1)/2} with **any** integer c, the coefficients of F^{±1/3} satisfy a(5n+4) ≡ 0 (mod 5), and the coefficients of F^{−1/3} satisfy a(7n+5) ≡ 0 (mod 7). This proves P. Bala's 2021 conjectures for [A193236](https://oeis.org/A193236) and [A193237](https://oeis.org/A193237) (mod 5 and mod 7), [A202210](https://oeis.org/A202210) and [A111984](https://oeis.org/A111984) (mod 5), and [A202438](https://oeis.org/A202438) (mod 7). Proof: split off a p-th power (G^p ≡ G(x^p) mod p), which reduces the claim to F^k. Then 8T_n+1 = (2n+1)², and the squares mod 5 and mod 7 force some factor (2nᵢ+1) to be ≡ 0. The mod 25 conjecture for A202438 remains open. **Prior proofs:** sorry-free Lean proofs for all five entries were already in [open-math-agents](https://github.com/lefttosolve2/open-math-agents) (`proofs/oeis-a193236.lean` etc.) by 29 Nov 2026. Our proof is independent. Our statement for arbitrary integer c goes beyond those Lean statements, which fix c (e.g. c = −3 for A193236). Write-up: [`notes/theta_cube_root_congruences.md`](notes/theta_cube_root_congruences.md). Script: `scripts/theta_cube_root.py`.

## A007820: m² divides S(2m, m) for odd m (Bala's conjecture; independent proof, first proved in Lean in open-math-agents)
More generally, for odd m and odd k: S(m+k, m) ≡ (mk/2)·h_{k−1}(R) (mod m²), where R = {−(m−1)/2,…,(m−1)/2}. So m² | S(m+k, m) whenever m | k. Proof: write S(m+k,m) = h_k(1,…,m) and shift each j into the symmetric residue set R. Odd-degree h_j(R) vanish, and the first-order term is computed exactly by the translation identity Σᵢ∂ᵢh_k = (n+k−1)h_{k−1}. For m = p prime the exponent is exact (v_p(S(2p,p)) = 2 for 3 ≤ p < 400). For composite m it can be larger, e.g. v₃(S(18,9)) = 5; an earlier version of this entry stated this wrongly. **Prior proof:** a sorry-free Lean proof of Bala's conjecture (credit @grp06) was already in [open-math-agents](https://github.com/lefttosolve2/open-math-agents) (`proofs/oeis-a007820.lean`) by 29 Nov 2026. Ours is independent; the general S(m+k, m) congruence is the extra content. Write-up: [`notes/a007820_central_stirling.md`](notes/a007820_central_stirling.md). Script: `scripts/a007820_verify.py`.

## Bala's fractional-factorial integrality conjectures: 24 OEIS entries, plus A324478 (independent proofs; Lean proofs already in open-math-agents)
P. Bala conjectured that for many integral factorial ratios u(n), the values u(n/2), u(n/3) and u(n/4) are integers, with x! = Γ(x+1). We prove all 24 such conjectures: A061164, A295433/A347856, A295437 (n/2, n/3), A295445/A364175, A295454, A295456 (n/2, n/3), A295458 (n/2, n/3), A295460 (n/2, n/4), A295464, A295465, A295468, A295470, A295471, A295475, A295477 (n/2, n/4), A295479, A295481, A347855 and A347857.
- **Theorem A** extends Landau's criterion. If the non-integer fractional parts pair off between numerator and denominator, and L(v) = Σ±⌊c_i v⌋ ≥ 0, then v_p ≥ 0 for every p ∤ D.
- For the primes p | D we use Legendre's formula, which gives linear growth, plus a finite exact check.
- **Prior work:** [open-math-agents](https://github.com/lefttosolve2/open-math-agents) already had sorry-free Lean proofs for every entry listed here, including A324478, by 29 Nov 2026 (`proofs/oeis-a061164.lean`, `proofs/oeis-a2954xx.lean`, `proofs/oeis-a3478xx.lean`, `proofs/oeis-a324478.lean`, `proofs/oeis-a364175.lean`). We have not checked that each Lean statement covers every n/2, n/3, n/4 variant. Our proofs are independent; Theorem A, the general criterion, is the extra content. Also, A364175 (= A295445 at n/3) was proved earlier by D. Radcliffe (Jul 2026, linked on the OEIS page); ours is an independent proof of that case.
- **A324478:** we also prove Bala's conjecture that ((4r)!/(8·r!))·(4n)!/(n!(n+r)!³) is an integer. Odd p is a floor inequality; p = 2 is a minimum-weight path computation over binary carries.

Write-up: [`notes/bala_fractional_factorials.md`](notes/bala_fractional_factorials.md). Scripts: `scripts/bala_fractional/`.

## A035378: Bala's mod 5 congruences for the strange series at q = −1 (independent proof; all three congruences already proved in Lean in open-math-agents)
a(n) = [xⁿ] Σ_k (x−1;x−1)_k. Bala's a(5n+3) ≡ a(5n+4) ≡ 0 (mod 5) **was already proved** by A. Goswami (arXiv:2006.09659, Remark 3.4, even mod 5^λ). All three mod 5 congruences, including a(5n+2) ≡ 2a(5n+1), were also already proved in Lean in [open-math-agents](https://github.com/lefttosolve2/open-math-agents) (`proofs/oeis-a035378.lean`, credit @sntntHb, present by 29 Nov 2026). We give an independent proof of a(5n+2) ≡ 2a(5n+1) (mod 5), its lift a(5^λm−4) ≡ 3a(5^λm−3) (mod 5^λ), and a (p+1)/2-dimensional family of mod-p linear relations for every prime p ≥ 5. Method: Zagier's strange identity at ζ = −1 gives an L-value formula with the character χ₁₂χ₈. The Guerzhoy–Kent–Rolen p-adic lemma then applies, followed by Lucas/Kummer digit arguments. Write-up: [`notes/a035378_strange_series.md`](notes/a035378_strange_series.md). Scripts: `scripts/a035378/`.

## Bala's q-series "exponent" conjectures: A174114, A266883, A039825, A054925, A132411 (independent proofs; Lean proofs of most already in open-math-agents)
Each series, e.g. Σ qⁿ ∏_{k≥2n}(1−q^k), equals an explicit sum over triangular or square exponents. All five follow from Euler's Σxᵐ/(q;q)ₘ = 1/(x;q)_∞, split into even and odd parts with q = p², together with Gauss's ψ and φ products. A132411 holds in corrected form: the series is Σ_{m≥1} q^{m²−1}, so the term a(1) = 1 is not an exponent. **Prior proofs:** [open-math-agents](https://github.com/lefttosolve2/open-math-agents) already had sorry-free Lean proofs for A174114, A266883, A039825 and A132411 (as formalized there) by 29 Nov 2026. It also has proofs for A268539 and A165718, which an earlier version of this entry called still open. Its A054925 file concerns a different conjecture (a prime statement), so our A054925 identity is not covered by it. **Not proved here:** A268539 and A165718 (false theta series). Both are verified to q^599, and A165718 is reduced via Rogers–Fine to Σ q^{2n²+3n}/(−q;q)_{2n+2}. Write-up: [`notes/bala_qseries_exponents.md`](notes/bala_qseries_exponents.md). Scripts: `scripts/bala_qseries/`.

## A058265: Bala's product formula for the tribonacci constant (classical in substance)
With the exponents read as exp(−π√11) and exp(−π/√11) (the OEIS formula has the sign and the parentheses wrong), A(e^{−π√11})·A(e^{−π/√11})/√2 = t, where A = ∏(1+x^{2n+1})/(1−x^{2n+1}). Proof: the left side equals 𝔣(√−11)³/2 (Weber). The value j((1+√−11)/2) = −2¹⁵ and two resultants then show that 𝔣(√−11) is the real root of x³−2x²+2x−2, and that x³/2 is the tribonacci constant. The underlying fact (Weber class polynomial for D = −44) is classical, so this is mainly a verification of the exact product form. Write-up: [`notes/a058265_tribonacci_weber.md`](notes/a058265_tribonacci_weber.md). Scripts: `scripts/a058265/`.

## Bala's p^{3r+3} supercongruences: the full A357508 family (new); A352655, A357506, A357507 reduced to one hypothesis
**Theorem 1.** Let w(n) = Σ eᵢ C(aᵢn, bᵢn) satisfy Σ eᵢ aᵢbᵢ(aᵢ−bᵢ)C(aᵢ,bᵢ) = 0. Then w(p^r) ≡ w(p^{r−1}) (mod p^{3r+3}) for all p ≥ 5 and r ≥ 2.

This proves Bala's conjecture on the [A357508](https://oeis.org/A357508) page for the whole family u(n) = C((m+2)n,(k+1)n) − C(m,k)C((m+2)n,n). Only m = 2, k = 1 was previously settled, in Lean, by open-math-agents. The proof expands log Γ_p(1+pM): even terms vanish, the M³ term cancels by the balance condition, and higher terms are negligible for r ≥ 2.

**Apéry siblings.** [A352655](https://oeis.org/A352655), [A357506](https://oeis.org/A357506) and the r ≥ 2 part of [A357507](https://oeis.org/A357507) all follow from an explicit "Hypothesis Q". Q says that, mod p^{3r+3}, the Apéry numbers at p^r and p^r−1 move by fixed multiples of the Γ_p coefficient d₃.
- **Proved for A005258 and p ≥ 7.** This settles Bala's conjectures for **A352655 and A357506 (all r ≥ 2, p ≥ 7)**. The method has four parts:
  - a symmetry 𝔅(−1−n) = (−1)ⁿB(n), so both lines of Q become one statement;
  - a Γ_p block kernel;
  - creative-telescoping moment recursions;
  - Taylor coefficients in N.
- This extends Liu's mod p^{3m+1} theorem (arXiv:2404.16636) to p^{3m+3} on prime powers. It uses two cited harmonic-sum congruences and symbolic computation, and has not been refereed. Write-up: [`notes/bala_p3r3_hypothesisQ.md`](notes/bala_p3r3_hypothesisQ.md).
- **A005259 half (A357507): also proved for p ≥ 7.** It uses a 3-dimensional moment basis with a polynomial telescoping certificate and needs no harmonic-sum congruences. Write-up: [`notes/bala_p3r3_hypothesisQ_part2.md`](notes/bala_p3r3_hypothesisQ_part2.md). So **all three of A352655, A357506 and A357507 are proved for p ≥ 7, r ≥ 2.**
- **p = 5: proved (computer-assisted).** It uses exact 5-adic coefficients to precision 5^77, direct computation for ν = 1, 2, and certified bounds beyond. `scripts/bala_p3r3/p5/run_all.sh` reruns it in about 3 minutes. Write-up: [`notes/bala_p3r3_hypothesisQ_p5.md`](notes/bala_p3r3_hypothesisQ_p5.md). **So A352655, A357506 and A357507 hold for every prime p ≥ 5 and all r ≥ 2** (not refereed).

Write-up: [`notes/bala_p3r3_supercongruences.md`](notes/bala_p3r3_supercongruences.md). Scripts: `scripts/bala_p3r3/`.

## A228143 and Sun's companion conjecture for the ζ(2)-Apéry numbers: positivity of b(n) and the n²-asymptotics (new)
**New results:**
- **Positivity.** The ζ(2) Apéry numbers B_n = A005258 satisfy B_n = ∫ xⁿρ(x)dx, where ρ > 0 on [−φ⁻⁵, φ⁵]. The proof uses Stieltjes inversion of Beukers' weight-1 Γ₁(5) parametrization. Hence b(n) = det[B_{i+j}] > 0, which, combined with Zhu–Sun (2018) for 10ⁿ | b(n), completes Sun's conjecture that b(n)/10ⁿ is a positive integer.
- **Asymptotics.** Via Erdős–Turán and Stahl–Totik: b(n)^{1/n²} → 5√5/4, and a(n)^{1/n²} → (1+√2)⁴/4. The second is Kotesovec's conjecture; it uses Edgar's density (arXiv:2005.10733).
- **Counterexample.** det[B_{i+j+1}]_{0..10} < 0, so B_n is **not** a Stieltjes moment sequence. This refutes the B-part of Wang–Zhu Conjecture 5.2.

**Already known:** 24ⁿ | a(n) and 10ⁿ | b(n) (Zhu–Sun 2018); the integrality of A(x/3)^{1/8} (AlphaProof Nexus 2026).

**Still open:** p | b((p−1)/2) for the stated primes (verified for p < 400).

Write-up: [`notes/a228143_apery_hankel.md`](notes/a228143_apery_hankel.md). Scripts: `scripts/a228143/`.

## A244973: Sun's (pn)³ supercongruence: proved for all n (new; the last step uses Coleman theory)
Z.-W. Sun conjectured (arXiv:1610.03384, Conj. 5.6) that (a(pn) − a(n))/(pn)³ ∈ Z_p for all n and all p > 5, where a(n) = Σ(−1)^k C(n,k)²C(2k,k). Sun proved the case p ∤ n. The proof has three steps:

1. **p² ∤ n (elementary).** Block telescoping reduces the conjecture to congruences KL_t for Φ(n) = p²H(pn) − H(n), where H(n) = Σ(−1)^k C(2k,k)/k². KL₁ follows from Sun's identity H(n) = (2/5)[W(n) − 2H_n^{(2)}] at n = 2p−1. Write-up: [`notes/a244973_sun_pn3.md`](notes/a244973_sun_pn3.md).
2. **Λ-reduction (elementary).** Φ(N) ≡ Λ_p·Σ_{j<N}(−1)^j C(2j,j) (mod p³N) for a single constant Λ_p. So the full conjecture ⟺ Λ_p = 0. Finite computations already prove the cases v_p(n) ≤ 2 for 7 ≤ p < 100, and v_p(n) ≤ 6 for p = 7. Write-up: [`notes/a244973_lambda_reduction.md`](notes/a244973_lambda_reduction.md).
3. **Λ_p = 0 (Coleman integration).**
   - Λ_p = (5/p)√5·D(−φ^{−2}), where D = p²𝔊 − 𝔊∘σ is a Frobenius-twisted dilogarithm with 𝔊 = −2Li₂(−c) − 2log²(1+c).
   - Since ζ_p(2) = 0, the p-adic Landen, duplication, inversion and reflection equations give Li₂,p(φ^{−2}) = −log_p²φ. This is the p-adic shadow of Li₂(φ^{−2}) = π²/15 − log²φ. Hence Λ_p = 0.
   - Checks: the weight-1 analogue reproduces the computed nonzero constant exactly, and Li₂,p(φ^{−2}) + log_p²φ ≡ 0 mod p⁸ (p = 11, 19, 29).
   - Write-up: [`notes/a244973_lambda_zero_coleman.md`](notes/a244973_lambda_zero_coleman.md).

**Caveat:** step 3 cites standard facts of Coleman integration (functoriality under a rigid Frobenius lift, the identity principle, and Li₂(1) = 0). None of this is refereed. Consolidated summary: [`notes/a244973_full_proof.md`](notes/a244973_full_proof.md). Scripts: `scripts/a244973/`.

## A049997: Fibonacci products that are perfect powers (known theorem; citation only)

Sun's 2025 conjecture is a direct corollary of **Bugeaud–Luca–Mignotte–Siksek**, Crelle 611 (2007), Theorem 3. Their theorem says the only solutions of F_mF_n = y^p with 2 ≤ m < n are F_2F_6, F_3F_6 and F_2F_12. Details: [`notes/a049997_fibonacci_products.md`](notes/a049997_fibonacci_products.md).

## A030063: no Diophantine quintuple (known theorem; citation only)

The open statement for [A030063](https://oeis.org/A030063) says there are no five distinct positive integers with xy+1 a square for every pair. This is exactly the theorem of **He, Togbé and Ziegler**, Trans. AMS 371 (2019). We record the citation in [`notes/a030063_quintuples.md`](notes/a030063_quintuples.md); there is no new mathematics here.

## A188475 and A002067: independent proofs (Lean proofs already exist)

**These are not new.** Sorry-free Lean proofs of both already exist in [lefttosolve2/open-math-agents](https://github.com/lefttosolve2/open-math-agents) (`proofs/oeis-a188475.lean`, `proofs/oeis-a002067.lean`), adapted from The Omega Institute's [trureturing](https://github.com/The-Omega-Institute/trureturing). We found them after finishing and make no priority claim.

- **[A188475](https://oeis.org/A188475)** (P. Barry): the Hankel transform of A137398(n+1) is (2n³+3n²+n+3)/3. We give an explicit J-fraction, prove its tail identity symbolically in k, and then telescope via Heilermann's formula. Write-up: [`notes/a188475_hankel.md`](notes/a188475_hankel.md). Script: `scripts/a188475.py` (needs sympy).
- **[A002067](https://oeis.org/A002067)** (D. Callan, 2017): a(n) equals the Hafnian of u(i,j) = i, and also the total weight of Dyck paths with weight Π (position × height). The Hafnian counts increasing triangular cacti, whose e.g.f. satisfies B′ = exp(B²/2). Callan's own opener-set formula then gives the Dyck weight. Write-up: [`notes/a002067_callan.md`](notes/a002067_callan.md). Script: `scripts/a002067.py`.

**Note on prior work (added 28 Nov 2026):** Dyck paths with nondecreasing peaks (A048285) were enumerated by J.-G. Penaud and O. Roques (2002). Their generating function may already be equivalent to Bala's form, so our proof may only be a reformulation of known results; we have not been able to check their paper.

See also the separate repositories:
- [isthmus-free-toroidal-maps](https://github.com/markprizmic1-source/isthmus-free-toroidal-maps) (proof of the conjectured g.f. for [A343093](https://oeis.org/A343093))
- [cyclic-latin-transversals](https://github.com/markprizmic1-source/cyclic-latin-transversals) (new terms of [A006717](https://oeis.org/A006717)/[A003111](https://oeis.org/A003111))

## Author
Mark Vladimir Prizmic (markvprizmic@alumni.ucla.edu). The proofs, computer checks and draft were produced with the assistance of Claude (Anthropic).

## License
Text: CC BY 4.0. Code: MIT.

## December 2026 batch (100-target sweep)

Notes in [`notes/dec2026/`](notes/dec2026/), scripts in [`scripts/dec2026/`](scripts/dec2026/). Each script checks the result it accompanies against the OEIS data.

| Sequence(s) | Result | Note |
|---|---|---|
| 18 entries: A295433/A347856, A061164, A295437, A295456, A295458, A295460, A295470, A295471, A295475, A295477, A295479, A295481, A295454, A295464, A295465, A295468, A276100, A364173 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); Bala: half-integer factorial ratios a(n/2) are integers | Proved (parity split + Legendre automaton, uniform over all primes via residue classes) | [note](notes/dec2026/bala_halfinteger_factorial_ratios.md) |
| 22 entries: A000670, A004123, A002050, A080253, A162314, A259533, A167137, A305550, A306082, A316142, A316143, A316144, A006531, A064618, A052895, A354242, A354253, A320352, A355409, A301921, A215066, A179929 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); Bala: a(n) mod k eventually periodic, period \ | φ(k) | Proved (Stirling-transform lemma; period \| λ(k)) | [note](notes/dec2026/stirling_transform_periodicity.md) |
| A248456 | empirical recurrence proved (window automaton, rigorous degree bound) | notes/dec2026/hardin_window_family.md |
| A248457 | empirical recurrence proved (window automaton, rigorous degree bound) | notes/dec2026/hardin_window_family.md |
| A248458 | empirical recurrence proved (window automaton, rigorous degree bound) | notes/dec2026/hardin_window_family.md |
| A248459 | empirical recurrence proved (window automaton, rigorous degree bound) | notes/dec2026/hardin_window_family.md |
| A248460 | empirical recurrence proved (window automaton, rigorous degree bound) | notes/dec2026/hardin_window_family.md |
| A248533 | empirical recurrence proved (window automaton, rigorous degree bound) | notes/dec2026/hardin_window_family.md |
| A248534 | empirical recurrence proved (window automaton, rigorous degree bound) | notes/dec2026/hardin_window_family.md |
| A248535 | empirical recurrence proved (window automaton, rigorous degree bound) | notes/dec2026/hardin_window_family.md |
| A248536 | empirical recurrence proved (window automaton, rigorous degree bound) | notes/dec2026/hardin_window_family.md |
| A249284 | empirical recurrence proved (window automaton, rigorous degree bound) | notes/dec2026/hardin_window_family.md |
| A249285 | empirical recurrence proved (window automaton, rigorous degree bound) | notes/dec2026/hardin_window_family.md |
| A249286 | empirical recurrence proved (window automaton, rigorous degree bound) | notes/dec2026/hardin_window_family.md |
| A249701 | empirical recurrence proved (window automaton, rigorous degree bound) | notes/dec2026/hardin_window_family.md |
| A249702 | empirical recurrence proved (window automaton, rigorous degree bound) | notes/dec2026/hardin_window_family.md |
| A249703 | empirical recurrence proved (window automaton, rigorous degree bound) | notes/dec2026/hardin_window_family.md |
| A249704 | empirical recurrence proved (window automaton, rigorous degree bound) | notes/dec2026/hardin_window_family.md |
| A249705 | empirical recurrence proved (window automaton, rigorous degree bound) | notes/dec2026/hardin_window_family.md |
| A249706 | empirical recurrence proved (window automaton, rigorous degree bound) | notes/dec2026/hardin_window_family.md |
| A250382 | empirical recurrence proved (window automaton, rigorous degree bound) | notes/dec2026/hardin_window_family.md |
| A250383 | empirical recurrence proved (window automaton, rigorous degree bound) | notes/dec2026/hardin_window_family.md |
| A250384 | empirical recurrence proved (window automaton, rigorous degree bound) | notes/dec2026/hardin_window_family.md |
| A250385 | empirical recurrence proved (window automaton, rigorous degree bound) | notes/dec2026/hardin_window_family.md |
| A250386 | empirical recurrence proved (window automaton, rigorous degree bound) | notes/dec2026/hardin_window_family.md |
| A250497 | empirical recurrence proved (2D row-transfer automaton) | notes/dec2026/hardin_window_family.md |
| A250820 | empirical recurrence proved (2D row-transfer automaton) | notes/dec2026/hardin_window_family.md |
| A251187 | empirical recurrence proved (2D row-transfer automaton) | notes/dec2026/hardin_window_family.md |
| A248428 | empirical recurrence proved (window automaton, rigorous degree bound) | notes/dec2026/hardin_window_family.md |
| A248429 | empirical recurrence proved (window automaton, rigorous degree bound) | notes/dec2026/hardin_window_family.md |
| A248430 | empirical recurrence proved (window automaton, rigorous degree bound) | notes/dec2026/hardin_window_family.md |
| A248431 | empirical recurrence proved (window automaton, rigorous degree bound) | notes/dec2026/hardin_window_family.md |
| A248432 | empirical recurrence proved (window automaton, rigorous degree bound) | notes/dec2026/hardin_window_family.md |
| A250134 | empirical recurrence proved (window automaton, rigorous degree bound) | notes/dec2026/hardin_window_family.md |
| A250135 | empirical recurrence proved (window automaton, rigorous degree bound) | notes/dec2026/hardin_window_family.md |
| A250136 | empirical recurrence proved (window automaton, rigorous degree bound) | notes/dec2026/hardin_window_family.md |
| A250137 | empirical recurrence proved (window automaton, rigorous degree bound) | notes/dec2026/hardin_window_family.md |
| A250138 | empirical recurrence proved (window automaton, rigorous degree bound) | notes/dec2026/hardin_window_family.md |
| A250139 | empirical recurrence proved (window automaton, rigorous degree bound) | notes/dec2026/hardin_window_family.md |
| A180752 | empirical recurrence proved (row transfer matrix, rigorous degree bound) | notes/dec2026/hardin_neighbor_family_transfer.md |
| A180753 | empirical recurrence proved (row transfer matrix, rigorous degree bound) | notes/dec2026/hardin_neighbor_family_transfer.md |
| A180754 | empirical recurrence proved (row transfer matrix, rigorous degree bound) | notes/dec2026/hardin_neighbor_family_transfer.md |
| A180762 | empirical recurrence proved (row transfer matrix, rigorous degree bound) | notes/dec2026/hardin_neighbor_family_transfer.md |
| A180763 | empirical recurrence proved (row transfer matrix, rigorous degree bound) | notes/dec2026/hardin_neighbor_family_transfer.md |
| A180764 | empirical recurrence proved (row transfer matrix, rigorous degree bound) | notes/dec2026/hardin_neighbor_family_transfer.md |
| A180765 | empirical recurrence proved (row transfer matrix, rigorous degree bound) | notes/dec2026/hardin_neighbor_family_transfer.md |
| A221455 | empirical recurrence proved (finite automaton, rigorous degree bound) | notes/dec2026/hardin_neighbor_family_transfer.md |
| A221456 | empirical recurrence proved (finite automaton, rigorous degree bound) | notes/dec2026/hardin_neighbor_family_transfer.md |
| A221457 | empirical recurrence proved (finite automaton, rigorous degree bound) | notes/dec2026/hardin_neighbor_family_transfer.md |
| A221458 | empirical recurrence proved (finite automaton, rigorous degree bound) | notes/dec2026/hardin_neighbor_family_transfer.md |
| A221461 | empirical recurrence proved (finite automaton, rigorous degree bound) | notes/dec2026/hardin_neighbor_family_transfer.md |
| A221462 | empirical recurrence proved (finite automaton, rigorous degree bound) | notes/dec2026/hardin_neighbor_family_transfer.md |
| A221520 | empirical recurrence proved (finite automaton, rigorous degree bound) | notes/dec2026/hardin_neighbor_family_transfer.md |
| A221521 | empirical recurrence proved (finite automaton, rigorous degree bound) | notes/dec2026/hardin_neighbor_family_transfer.md |
| A221522 | empirical recurrence proved (finite automaton, rigorous degree bound) | notes/dec2026/hardin_neighbor_family_transfer.md |
| A221523 | empirical recurrence proved (finite automaton, rigorous degree bound) | notes/dec2026/hardin_neighbor_family_transfer.md |
| A221569 | empirical recurrence proved (finite automaton, rigorous degree bound) | notes/dec2026/hardin_neighbor_family_transfer.md |
| A221570 | empirical recurrence proved (finite automaton, rigorous degree bound) | notes/dec2026/hardin_neighbor_family_transfer.md |
| A221571 | empirical recurrence proved (finite automaton, rigorous degree bound) | notes/dec2026/hardin_neighbor_family_transfer.md |
| A221572 | empirical recurrence proved (finite automaton, rigorous degree bound) | notes/dec2026/hardin_neighbor_family_transfer.md |
| A221593 | empirical recurrence proved (finite automaton, rigorous degree bound) | notes/dec2026/hardin_neighbor_family_transfer.md |
| A221594 | empirical recurrence proved (finite automaton, rigorous degree bound) | notes/dec2026/hardin_neighbor_family_transfer.md |
| A221595 | empirical recurrence proved (finite automaton, rigorous degree bound) | notes/dec2026/hardin_neighbor_family_transfer.md |
| A221510 | empirical g.f./recurrence proved (finite automaton, rigorous degree bound) | notes/dec2026/hardin_neighbor_family_transfer.md |
| A221511 | empirical g.f./recurrence proved (finite automaton, rigorous degree bound) | notes/dec2026/hardin_neighbor_family_transfer.md |
| A221512 | empirical g.f./recurrence proved (finite automaton, rigorous degree bound) | notes/dec2026/hardin_neighbor_family_transfer.md |
| A221513 | empirical g.f./recurrence proved (finite automaton, rigorous degree bound) | notes/dec2026/hardin_neighbor_family_transfer.md |
| A221514 | empirical g.f./recurrence proved (finite automaton, rigorous degree bound) | notes/dec2026/hardin_neighbor_family_transfer.md |
| A221519 | empirical g.f./recurrence proved (finite automaton, rigorous degree bound) | notes/dec2026/hardin_neighbor_family_transfer.md |
| A221536 | empirical g.f./recurrence proved (finite automaton, rigorous degree bound) | notes/dec2026/hardin_neighbor_family_transfer.md |
| A221537 | empirical g.f./recurrence proved (finite automaton, rigorous degree bound) | notes/dec2026/hardin_neighbor_family_transfer.md |
| A221538 | empirical g.f./recurrence proved (finite automaton, rigorous degree bound) | notes/dec2026/hardin_neighbor_family_transfer.md |
| A221539 | empirical g.f./recurrence proved (finite automaton, rigorous degree bound) | notes/dec2026/hardin_neighbor_family_transfer.md |
| A221540 | empirical g.f./recurrence proved (finite automaton, rigorous degree bound) | notes/dec2026/hardin_neighbor_family_transfer.md |
| A221541 | empirical g.f./recurrence proved (finite automaton, rigorous degree bound) | notes/dec2026/hardin_neighbor_family_transfer.md |
| A221567 | empirical g.f./recurrence proved (finite automaton, rigorous degree bound) | notes/dec2026/hardin_neighbor_family_transfer.md |
| A221677 | empirical g.f./recurrence proved (finite automaton, rigorous degree bound) | notes/dec2026/hardin_neighbor_family_transfer.md |
| A221454 | empirical g.f./recurrence proved (finite automaton, rigorous degree bound) | notes/dec2026/hardin_neighbor_family_transfer.md |
| A221678 | empirical recurrence/g.f. proved (exact transfer matrix) | notes/dec2026/A221678_A221682_transfer.md |
| A221679 | empirical recurrence/g.f. proved (exact transfer matrix) | notes/dec2026/A221678_A221682_transfer.md |
| A221680 | empirical recurrence/g.f. proved (exact transfer matrix) | notes/dec2026/A221678_A221682_transfer.md |
| A221681 | empirical recurrence/g.f. proved (exact transfer matrix) | notes/dec2026/A221678_A221682_transfer.md |
| A221682 | empirical recurrence/g.f. proved (exact transfer matrix) | notes/dec2026/A221678_A221682_transfer.md |
| A221684 | empirical 33n-32 (n>3) proved (cluster decomposition) | notes/dec2026/quick_it_appears_batch.md |
| A194932 | Hardin empirical linear formula proved (shape-translation lemma + exact DP) | notes/dec2026/hardin_linear_triangles.md |
| A194933 | Hardin empirical linear formula proved (shape-translation lemma + exact DP) | notes/dec2026/hardin_linear_triangles.md |
| A194934 | Hardin empirical linear formula proved (shape-translation lemma + exact DP) | notes/dec2026/hardin_linear_triangles.md |
| A194999 | Hardin empirical linear formula proved (shape-translation lemma + exact DP) | notes/dec2026/hardin_linear_triangles.md |
| A195001 | Hardin empirical linear formula proved (shape-translation lemma + exact DP) | notes/dec2026/hardin_linear_triangles.md |
| A195250 | Hardin empirical linear formula proved (shape-translation lemma + exact DP) | notes/dec2026/hardin_linear_triangles.md |
| A195251 | Hardin empirical linear formula proved (shape-translation lemma + exact DP) | notes/dec2026/hardin_linear_triangles.md |
| A194935 | Hardin empirical linear formula proved (shape-translation lemma + exact DP) | notes/dec2026/hardin_linear_triangles.md |
| A194936 | linearity proved; formula proved given OEIS data at two points | notes/dec2026/hardin_linear_triangles.md |
| A195002 | Hardin empirical linear formula proved (shape-translation lemma + exact DP) | notes/dec2026/hardin_linear_triangles.md |
| A195003 | linearity proved; formula proved given OEIS data at two points | notes/dec2026/hardin_linear_triangles.md |
| A195252 | linearity proved; formula proved given OEIS data at two points | notes/dec2026/hardin_linear_triangles.md |
| A195253 | linearity proved; formula proved given OEIS data at two points | notes/dec2026/hardin_linear_triangles.md |
| A068744 | empirical degree-8 polynomial / g.f. proved (Ehrhart + total unimodularity) | notes/dec2026/A068744_ehrhart.md |
| A182713 | p(n)=a(n+1)+a(n+2)+a(n+3), general k version (proved) | notes/dec2026/quick_it_appears_batch.md |
| A062544 | counts subsets with gaps <= 3 (proved) | notes/dec2026/quick_it_appears_batch.md |
| A087034 | min of sum p(i)p(n+1-i) = C(n+2,3) (proved) | notes/dec2026/quick_it_appears_batch.md |
| A095718 | a(p-1) = (2^p-2)/p for prime p (proved) | notes/dec2026/quick_it_appears_batch.md |
| A078152 | zeros exactly at divisors of 24 (proved) | notes/dec2026/divisors_of_24_family.md |
| A053866 | parity of sigma = parity of #middle divisors (proved) | notes/dec2026/quick_it_appears_batch.md |
| A168017 | rows = partition numbers of divisors (proved) | notes/dec2026/quick_it_appears_batch.md |
| A168018 | rows = partition numbers of divisors (proved) | notes/dec2026/quick_it_appears_batch.md |
| A228813 | zero-free rows exactly at divisors of 24 (proved) | notes/dec2026/divisors_of_24_family.md |
| A212119 | zero-free rows exactly at divisors of 24 (proved) | notes/dec2026/divisors_of_24_family.md |
| A228814 | zero-free rows exactly at divisors of 24 (proved) | notes/dec2026/divisors_of_24_family.md |
| A307531 | a(n^2)=2n (n even), 2n-1 (n odd) (proved; Gauss three odd squares) | notes/dec2026/A307531.md |
| A251569 | n(n-1) | a(n)-1 (Bala; proved via general exp(xH) lemma) | notes/dec2026/exp_xH_lemma_A251569.md |
| A057682 | |a(n)| = |A000748(n)|/3 exactly (proved) | notes/dec2026/quick_it_appears_batch.md |
| A056182 | counts permutations with max ascent jump 2 (proved; general k!(k+1)^(m-k) lemma) | notes/dec2026/quick_it_appears_batch.md |
| A377535 | counts partial functions whose domain ∪ image = [n] (proved) | notes/dec2026/quick_it_appears_batch.md |
| A236627 | zeros exactly at divisors of 24 (proved) | notes/dec2026/divisors_of_24_family.md |
| A228812 | zero-free rows exactly at divisors of 24 (proved) | notes/dec2026/divisors_of_24_family.md |
| A143621 | (-1)^C(n,2^r) block periodicity (proved) | notes/dec2026/quick_it_appears_batch.md |
| A098441 | = [x^n](x^2+x+16)^n (proved) | notes/dec2026/quick_it_appears_batch.md |
| A002378 | x*floor(x)=n unsolvable iff n pronic (proved) | notes/dec2026/quick_it_appears_batch.md |
| A328881 | odd terms never divisible by 5 (proved) | notes/dec2026/quick_it_appears_batch.md |
| A178894 | OEIS formula '+3' impossible; correct '+1' characterization proved | notes/dec2026/A178894_A239446.md |
| A239446 | row all zeros iff n is a power of 2 (proved) | notes/dec2026/A178894_A239446.md |
| A210256 | a(n)=1 iff n>1 and n+1 prime; exact divisor formula (proved) | notes/dec2026/A210256.md |
| A160812 | zeros / zero-free rows exactly at divisors of 24 (proved) | notes/dec2026/divisors_of_24_family.md |
| A237273 | zeros / zero-free rows exactly at divisors of 24 (proved) | notes/dec2026/divisors_of_24_family.md |
| A238288 | zeros / zero-free rows exactly at divisors of 24 (proved) | notes/dec2026/divisors_of_24_family.md |
| A362293 | eventually periodic mod every k (proved); 'period multiple of k' false for k=2 | notes/dec2026/bala_eventual_periodicity_A362293_A362300.md |
| A362300 | eventually periodic mod every k (proved); 'period multiple of k' false for k=2 | notes/dec2026/bala_eventual_periodicity_A362293_A362300.md |
| A277614 | eventually periodic mod every k (Bala; proved; odd n ≡ 0 mod 2^e eventually) | notes/dec2026/A277614.md |
| A251568 | n(n-1) | a(n)-1 (Bala; proved) | notes/dec2026/A251568_A273845.md |
| A273845 | g.f. = F(x)^3 identity (Bala; proved) | notes/dec2026/A251568_A273845.md |
| A361529 | periodic mod 2 (period 4) and mod 3 (period 18), via Kreweras' formula (proved) | notes/dec2026/A361529.md |
| A392203 | A ≡ x²(1+3x)/(1−x²) mod 8 (proved; exact rational check) | notes/dec2026/A392203_A115066.md |
| A115066 | Bala: m²|T_m(m) (m odd); 2T_m(m) ≡ ±2 mod m⁴ (proved) | notes/dec2026/A392203_A115066.md |
| A273958 | odd iff n=2*4^k-1 (proved) | notes/dec2026/A273958_A376230_A373310_A027876.md |
| A376230 | OEIS parity rule wrong (4 should be 8); corrected rule proved via (1+A)^3=1+x over F2 | notes/dec2026/A273958_A376230_A373310_A027876.md |
| A373310 | parity rule FALSE at n=2048; correct rule (j=0 or binary(j) starts 10) proved | notes/dec2026/A273958_A376230_A373310_A027876.md |
| A027876 | v7(a(n)) = v7((7n)!) exactly (proved) | notes/dec2026/A273958_A376230_A373310_A027876.md |
| A208682 | a(n)=0 iff p≡7 mod 8 (proved) | notes/dec2026/empirical_residue_batch.md |
| A364811 | closed form and recurrence for #x^4 mod 2^n (proved) | notes/dec2026/empirical_residue_batch.md |
| A365104 | #x^p mod p^n recurrence for all odd p (proved) | notes/dec2026/empirical_residue_batch.md |
| A065126 | Hasler claim false (m=121); exact formula proved | notes/dec2026/empirical_residue_batch.md |
| A385912 | closed form −D₂ = t(1+2tG²)²G′/G²; parity C.1 proved; mod-3 C.2/C.3 have residues 1 and 2 swapped (corrected version proved; not in OMA) | notes/dec2026/A385912_A396843.md |
| A396843 | all terms odd (proved; not in OMA) | notes/dec2026/A385912_A396843.md |
| A372536 | a(n)≡0 mod 3 (n>1); a(4^m+1)≡6, a(2·4^m+1)≡3 mod 9; all other a(n)≡0 mod 9 (proved; not in OMA) | notes/dec2026/A372536.md |
| A382124 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); integrality (Dold) + a(n)≡A382125(3n) mod 3 (proved) | notes/dec2026/A382124_A382125_A222014.md |
| A382125 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); a(3n)≡A382124(n), a(3n+1)≡a(3n+2)≡0 mod 3 (proved) | notes/dec2026/A382124_A382125_A222014.md |
| A222014 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); odd iff 2^k-1 (proved; same argument as the A222013 comment) | notes/dec2026/A382124_A382125_A222014.md |
| A380678 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); odd iff n in A027383 (proved) | notes/dec2026/A380678_A389476_A380558.md |
| A389476 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); odd iff n in A027383 (proved) | notes/dec2026/A380678_A389476_A380558.md |
| A380558 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); odd iff n=2*A004760(k), k>1 (proved) | notes/dec2026/A380678_A389476_A380558.md |
| A378576 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); a(n)≡1 mod 5 (independent proof; already covered by general proof in a comment on A196523) | notes/dec2026/functional_eq_parity_batch4.md |
| A378578 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); a(n)≡C(3n,n)/(2n+1) mod 2 (proved) | notes/dec2026/functional_eq_parity_batch4.md |
| A361033 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); odd iff n=2^k-1 (proved) | notes/dec2026/legendre_parity_batch_dec2.md |
| A361034 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); odd iff n=2^k-2 (proved) | notes/dec2026/legendre_parity_batch_dec2.md |
| A361035 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); odd iff n=2^k-3 (proved) | notes/dec2026/legendre_parity_batch_dec2.md |
| A000139 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); odd iff n in A022341 (Bala) (proved) | notes/dec2026/legendre_parity_batch_dec2.md |
| A007228 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); odd iff n=4*A263133+3 (Bala) (proved) | notes/dec2026/legendre_parity_batch_dec2.md |
| A380709 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); a(n)≡C(4n-1,n) mod 2 (proved) | notes/dec2026/functional_eq_parity_batch4.md |
| A383377 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); even for n>1 (proved) | notes/dec2026/functional_eq_parity_batch4.md |
| A240998 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); odd iff 2^k (proved) | notes/dec2026/functional_eq_parity_batch4.md |
| A378575 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); a(n)≡1 mod 4 (independent proof; already covered by general proof in a comment on A196523) | notes/dec2026/functional_eq_parity_batch4.md |
| A392525 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); odd iff 2^k; ≡5 mod 10 iff 2^k, k≥1 (proved) | notes/dec2026/functional_eq_parity_batch3.md |
| A374570 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); odd iff 2^k+1 (proved) | notes/dec2026/functional_eq_parity_batch3.md |
| A380708 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); odd iff 2*fibbinary+1 (proved) | notes/dec2026/functional_eq_parity_batch3.md |
| A380710 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); odd iff 2^k (proved) | notes/dec2026/functional_eq_parity_batch3.md |
| A380711 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); both parity conjectures (proved) | notes/dec2026/functional_eq_parity_batch3.md |
| A382122 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); odd iff 2^k (proved) | notes/dec2026/functional_eq_parity_batch3.md |
| A374571 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); odd iff fibbinary (proved) | notes/dec2026/functional_eq_parity_batch2.md |
| A397588 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); odd iff 2^k (proved) | notes/dec2026/functional_eq_parity_batch2.md |
| A389472 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); a(2n-1)≡0 mod 2, a(3n-1)≡0 mod 3 (proved) | notes/dec2026/functional_eq_parity_batch2.md |
| A375439 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); odd iff 3^k or 2*3^k (proved) | notes/dec2026/functional_eq_parity_batch2.md |
| A389540 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); odd iff 2^k (proved) | notes/dec2026/functional_eq_parity_batch2.md |
| A377106 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); odd iff 2^k (proved) | notes/dec2026/functional_eq_parity_batch2.md |
| A374568 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); odd iff 4^k (proved) | notes/dec2026/functional_eq_parity_batch2.md |
| A338184 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); a(n)≡2 mod 4 iff gen. pentagonal (proved) | notes/dec2026/batch_A338184_A219431_A395839_A363308.md |
| A219431 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); a(odd)≡2, a(even)≡0 mod 4 (proved) | notes/dec2026/batch_A338184_A219431_A395839_A363308.md |
| A395839 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); parity + mod 3 via C³≡C(x³) (proved) | notes/dec2026/batch_A338184_A219431_A395839_A363308.md |
| A363308 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); odd iff n=0 or 2^k (proved) | notes/dec2026/batch_A338184_A219431_A395839_A363308.md |
| A355350 | columns 1,2 = A000716, A023005 (proved) | notes/dec2026/A355350_A355360_A355870.md |
| A355360 | columns 1,2 = A000716, 2*A023005 (proved) | notes/dec2026/A355350_A355360_A355870.md |
| A355870 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); T(n,1)=A000716(n) (proved) | notes/dec2026/A355350_A355360_A355870.md |
| A380681 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); F integral iff p prime (general conjecture; proved) | notes/dec2026/A380681_A380686_prime_integrality.md |
| A380682 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); F integral iff p prime (general conjecture; proved) | notes/dec2026/A380681_A380686_prime_integrality.md |
| A380683 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); F integral iff p prime (general conjecture; proved) | notes/dec2026/A380681_A380686_prime_integrality.md |
| A380684 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); F integral iff p prime (general conjecture; proved) | notes/dec2026/A380681_A380686_prime_integrality.md |
| A380685 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); F integral iff p prime (general conjecture; proved) | notes/dec2026/A380681_A380686_prime_integrality.md |
| A380686 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); F integral iff p prime (general conjecture; proved) | notes/dec2026/A380681_A380686_prime_integrality.md |
| A359914 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); a(n)/2≡p(n) mod 2; cross-congruence with A361552 (n≥1; n=0 fails) (proved) | notes/dec2026/A359914_A361552.md |
| A361552 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); a(n)/2≡p(n-1) mod 2; ≡A359914(n-1) mod 4 (proved) | notes/dec2026/A359914_A361552.md |
| A380066 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); a(n)≡2 mod 4 (proved) | notes/dec2026/A380066_A381362_A381365.md |
| A381362 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); a(n)≡2 mod 4 (proved) | notes/dec2026/A380066_A381362_A381365.md |
| A381363 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); a(n)≡2 mod 4 (proved) | notes/dec2026/A380066_A381362_A381365.md |
| A381364 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); a(n)≡6 mod 9 (proved) | notes/dec2026/A380066_A381362_A381365.md |
| A381365 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); a(n)≡6 mod 9 (proved) | notes/dec2026/A380066_A381362_A381365.md |
| A363104 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); A ≡ θ₃(x) mod 4 (proved) | notes/dec2026/hanna_bilateral_mod4_batch.md |
| A363184 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); A ≡ θ₃(x²) mod 4 (proved) | notes/dec2026/hanna_bilateral_mod4_batch.md |
| A379202 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); a(n) even for n>1 (proved) | notes/dec2026/hanna_bilateral_mod4_batch.md |
| A379204 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); even; ≡2 mod 4 iff n=m²+1 (proved) | notes/dec2026/hanna_bilateral_mod4_batch.md |
| A356508 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); a(n)≡2 mod 4 iff n=2k, p(k) odd (proved) | notes/dec2026/hanna_bilateral_mod4_batch.md |
| A292180 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); a((2n-1)²)/4 odd; a(n)≡4d(n) mod 8 (proved) | notes/dec2026/hanna_bilateral_mod4_batch.md |
| A380060 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); a(n)≡2 mod 4 iff n square (proved) | notes/dec2026/A380060_A379764.md |
| A379764 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); odd iff square; ≡(-1)^(n-1) mod 4 (proved) | notes/dec2026/A380060_A379764.md |
| A380680 | **Prior art: open-math-agents already has a Lean proof or disproof** (independent result here); mod 4: a(n)≡2 iff n=2m² (OEIS wording 'n square' is false; corrected + proved) | notes/dec2026/A380680.md |
| A397347 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); a(n) ≡ [1,3,3,3] mod 4 | Proved (2-adic log expansion) | [note](notes/dec2026/A397347_mod4.md) |
| A337949, A337951, A337950, A337948 (with index-typo note) | **Prior art: open-math-agents already has a Lean proof** (independent proof here); mod-3/mod-5 patterns | Proved (b ≡ −1 parity; Jacobi triple product + divisor sums) | [note](notes/dec2026/A337949_A337950_A337951.md) |
| A396793, A396794, A396795 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); a(n) ≡ 0 mod 3/4/5 for n > 1 | Proved (rescale A = x + cB; divided recursion has unit leading coefficient) | [note](notes/dec2026/A396793_A396794_A396795.md) |
| A246538 | a(n) ≡ 1 mod 3 iff n ∈ 4·A005836, else 0 | Proved (Lucas + Frobenius digit-product factorization) | [note](notes/dec2026/A246538.md) |
| A000364 | **Prior art: open-math-agents already has a Lean proof or disproof** (independent result here); secant numbers: a(2n) ≡ 5, a(2n+1) ≡ 1 (mod 60) | Proved (recurrence + periodic closed-form check mod 60) | [note](notes/dec2026/A000364_mod60.md) |
| A364822, A355407, A355414, A355257, A345652, A350759 (1.5 of 2), A372239, A372420, A372611 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); prime-index congruences (Tebni) | Proved (Fermat/Wilson; cyclic-group action on set partitions; Lucas for C(2k,k)) | [note](notes/dec2026/tebni_prime_congruences.md) |
| A000262, A082579, A255807, A255819, A294361, A294362, A294363, A293013, A361281 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); a(n+k) ≡ a(n) (mod k) (Bala et al.); A361281 also ≡1 mod 4 and a(5n+2)≡0 mod 5 | Proved (corollaries of the general shift-by-k theorem, a278070.md) | [note](notes/dec2026/periodicity_corollaries.md) |
| A008705 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); a(p) ≡ −1−p, a(2p) ≡ p−1 (mod p²) (Bala) | Proved (Frobenius expansion of E(x)^p mod p²) | [note](notes/dec2026/A008705.md) |
| A281817 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); a(2p) ≡ 1 mod p | Proved (Fermat on the Stirling sum) | [note](notes/dec2026/A281817.md) |
| A111984, A193236, A193237, A202210, A202438 (mod 7) | **Prior art: open-math-agents already has a Lean proof** (independent proof here); Bala's a(5n+4)≡0 mod 5 / a(7n+5)≡0 mod 7 for theta cube roots | Proved (support of theta series mod p + Frobenius splitting of the exponent) | [note](notes/dec2026/bala_theta_cuberoots.md) |
| A000712 | a(n) ≡ 0 mod 5 for n ≡ 2,3,4 mod 5 | Proved (Jacobi triple product, classical-type) | [note](notes/dec2026/A000712_mod5.md) |
| A364174–A364184 (11 entries, "only conjecturally integral") | **Prior art: open-math-agents already has a Lean proof** (independent proof here); integrality | Proved (same automaton; A364174 new run, others = A2954xx ratios) | [note](notes/dec2026/bala_halfinteger_factorial_ratios.md) |
| A295437 (n/3) = A364172, A295445, A276101, A295477 (n/4) | **Prior art: open-math-agents already has a Lean proof** (independent proof here); Bala: thirds-factorial ratios integral | Proved (q-fraction Legendre automaton, uniform over primes) | [note](notes/dec2026/bala_fractional_factorial_ratios_q3.md) |
| A324478 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); (11!/12)·a(n) divisible by ((n+1)(n+2)(n+3))² (Bala); optimal constant 11!/24 | Proved (Landau digit automaton for p ≤ 13, direct for p ≥ 13) | [note](notes/dec2026/A324478.md) |
| A211417 (all 4), A295431 (all 4), A211420 (all 3), A211419 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); Bala: C·a(n)/(αn+β) integral for factorial ratios (constants optimal) | Proved (exact Landau digit automaton) | [note](notes/dec2026/bala_factorial_ratio_divisibility.md) |
| A211419 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); 5a(n)/(n+1), a(n)/(4n+1) integral; (6n−1) \ | a(n) (Bala) | Proved (Landau floor-function brackets) | [note](notes/dec2026/A211419.md) |
| A193437, A193438 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); p^⌊n/p⌋ \ | a(n) for p ≡ 1 mod 3 / mod 4 (in fact p^{v_p(n!)}) | Proved (roots-of-unity factorization into p-integral binomial series; Dieudonné–Dwork) | [note](notes/dec2026/A193437_A193438.md) |
| A226838, A226890, A138738, A380056 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); a(n) ≡ 1 mod 6 / 30 / 6 / 4 ("why?") | Proved (Hurwitz: exponent = x + M·h ⇒ exp ≡ e^x mod M) | [note](notes/dec2026/egf_exp_batch.md) |
| A338328 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); parity iff power of 2 | Proved (F₂: S²+S=x makes 1+nx−S a monomial times a unit) | [note](notes/dec2026/A338328_parity.md) |
| A393170, A393173 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); parity iff power of 2 (mod-4 conj open; verified to 300) | Proved (F₂ analysis → A ≡ 1/Catalan) | [note](notes/dec2026/A393170_A393173_parity.md) |
| A395833 (mod 3), A303563 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); a(n)≡0 mod 3 (n≥2); parity iff n=2^k−1 | Proved (unique mod-p solution; candidate 1+x resp. Catalan; C(3j,j)≡0 mod 3, C(k²,k) even) | [note](notes/dec2026/A395833_A303563.md) |
| A246056, A246423 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); mod-3 pattern (2·A005836); mod-4 pattern (powers of 2) | Proved (Legendre g.f. of Σ C(n,k)²t^k under x/(1+x)² substitution; 3-adic/2-adic binomials) | [note](notes/dec2026/A246056_A246423.md) |
| A226839, A382318, A382319, A217280 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); ≡1 mod 3 ("why?"); mod-3 transfer between the pair; mod 5 digit pattern | Proved (Hurwitz exp; Frobenius + uniqueness; Lucas) | [note](notes/dec2026/batch_A226839_A382318_A217280.md) |
| A396846 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); a(n) ≡ [1,7,5,7] mod 8 | Proved (2-adic expansion of the log; induction) | [note](notes/dec2026/A396846_mod8.md) |
| A363560 + A396099, A396807, A107099, A373308, A202943 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); mod-3/4/10/parity patterns | Proved (exact rational checks mod 4; Möbius iterates; Frobenius half-iterate; 2-adic Lucas) | [note](notes/dec2026/batch_iterates_frobenius.md) |
| A363560 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); a(n) ≡ 0 mod 3 unless n ≡ 1 mod 7 | Proved (derived integral form A=1+xΦ(A); Φ(1+y)≡1+y^7 mod 3; Fuss–Catalan residues) | [note](notes/dec2026/A363560.md) |
| A372577, A377100, A397349 (mod 3), A245658, A369083, A261594 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); mod-4/mod-3/parity patterns | Proved (rational-candidate exact check; 3-adic log; Artin–Schreier; Cartier split) | [note](notes/dec2026/batch_rational_frobenius.md) |
| A396102, A389536, A389537, A389542, A372527, A265942 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); mod-3 / mod-4 residue patterns | Proved (Frobenius + one 2-adic lift + Artin–Schreier; induction for A265942) | [note](notes/dec2026/mod4_functional_batch.md) |
| A338632 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); a(n)≡2 mod 4; mod-3 classes = A191107 / Stanley S(0,2) | Proved (CF tail uniqueness mod m, Schröder g.f. mod 4, 3-adic Lucas for (1+x)^{-1/2}) | [note](notes/dec2026/A338632.md) |
| A373312, A393172 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); parity iff n=2^k−1; a(n)≡2 mod 4 iff n power of 2 | Proved (Frobenius over F₂, telescoping) | [note](notes/dec2026/A373312_A393172.md) |
| A393856, A393857, A393858, A393859, A274479, A157308 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); a(n)≡1 mod (k+1); parity iff power of 2; a(n)≡1 mod 3; parity iff power of 2 | Proved (mod-m candidate x/(1−x); Artin–Schreier) | [note](notes/dec2026/A393856_family_A274479_A157308.md) |
| A158119, A361047 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); parity / mod-3 'powers of p' patterns | Proved (Artin–Schreier / Frobenius-additive reversion); A361047 conjecture has an off-by-one index | [note](notes/dec2026/A158119_A361047.md) |
| A184894 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); a(m) ≡ 0 mod 3 except at m = (3^n+1)/2 | Proved (Frobenius-additive iteration; exact residue C(n,j)); converse false at m=365 | [note](notes/dec2026/A184894.md) |
| A233319 | infinite family a(n) ≡ 0 mod 3^k for n ≥ 3k−2 (all k) | Proved (rescaling by π³=3 + invariant set) | [note](notes/dec2026/A233319_3adic.md) |
| A232686 | ALL conjectures incl. the infinite family 2^k for n≥2k−1 and a(2n) ≡ 2^n mod 2^{n+1} | Proved (ramified rescaling A(x/√2) + invariant set under Picard map) | [note](notes/dec2026/A232686.md) |
| A276231 | a(n) ≡ 0 mod 3 iff n ≡ 5 mod 6, else ≡ 1 | Proved (explicit Lagrange/Abel sum + Lucas) | [note](notes/dec2026/A276231.md) |
| A231866 | a(n) ≡ 1 mod 4 | Proved (corollary, Hurwitz e^x fixed point) | [note](notes/dec2026/hanna_hurwitz_family.md) |
| A368630, A368631 | **Prior art: open-math-agents already has a Lean proof** (independent proof here); mod 3 and mod 2 conjectures | Independent proof (prior: L.-H. Su 2026) via divided-power algebra over F₂ | [note](notes/dec2026/A368630_A368631.md) |
| A231899, A232694, A232695, A232686, A233319, A233860 | Hanna's e.g.f. congruences: every finite-modulus conjecture; all-k families verified for small k | Proved (Hurwitz fixed point) | [note](notes/dec2026/hanna_hurwitz_family.md) |
| A231619 | All 4 congruence conjectures (mod 2, 3, 27, 4) + mod 8 (n≥18), mod 16 (n≥26) | Proved (Hurwitz-series fixed point, finite exact check) | [note](notes/dec2026/A231619.md) |
| A346982–A346985, A365555–A365557 | Bala's S-fraction conjectures (production matrix) | `bala_sfraction.md` |
| A274052, A274244, A274256–A274259 | factor-free Dyck word g.f.s (Duchon + Bizley + Lagrange) | `factor_free_dyck.md` |
| A143007 | ζ(3) diagonal identity (new contiguous relation + WZ certificate) | `a143007_zeta3_diagonals.md` |
| A000275, A180048, A230059 | small identities | `small_identities.md` |
| A113411, A033686, A045831 | q-series identities (A045831: theta of the sodalite net, up to the factor 24) | `qseries_notes.md` |
| A376226, A384830; A355151, A354651 (C1, C2) | Hanna-type congruences via Frobenius over F_p | `hanna_congruences.md` |
| A001006, A248802 (conj 2–3) | p ∣ M_{p−2} via M_{p−2} ≡ ((−3/p)−1)/2; periodicity of 2^(2^n) mod q | `nt_notes.md` |
| A185095 | conj 2, 3 proved; conj 1 false as stated (limit should be q) | `a185095.md` |
| A117414 | row sums = Euler numbers (under Critzer's e.g.f.) | `a185095.md` |
| A364116, A364117, A364301, A364302 | **independent proof** (not new): all of Bala's conjectures for p ≥ 5. Already proved by Dabish (A364116/7 diagonals) and by L. Rognerud ([bala-apery-supercongruences](https://github.com/laurits-rognerud/bala-apery-supercongruences), Nov 2026, all four entries, general rows); we found this after writing ours. Our y-form/harmonic-sum argument is different and self-contained | `legendre_family.md` |
| A003440 | Stephan's g.f. follows from Hanna's sum formula | `a003440.md` |
| A320410 | the explicit pattern (Cam's conjecture) satisfies CF(4t) = 6·CF(t), and identities (2)–(9) follow; uniqueness checked numerically only | `a320410.md` |
| A006415 | Irvine's binomial formula proved: core decomposition makes a(n) = 2N·Σ α_k C(N+2,k+2), 4 constants fixed by data (α_3 checked by direct enumeration) | `a006415.md` |
| A328825; A344409 | class number 3: negative list proved complete; A344409 conj 1 proved, conj 2 **false** (k = 1332), corrected version proved | `class_number_3.md` |
| A278847 | Sun's Conj 1: composite 2n+1 divides perm(i²+j²) (rank-2 permanent expansion + squares mod p) | `a278847.md` |
| A263010 | all terms composite: every prime p ≡ 7 (mod 8) represents +2 by x² − py² (classical, Legendre) | `a263010.md` |
| A014068 | Bala's a(2p) ≡ p(2p+1) mod p⁴ (p ≥ 5): Jacobsthal ratio form, since C(2p+1,2) has valuation 1 | `a014068.md` |
| A260667 | Bala's a(p−1) ≡ 1 mod p³ (p ≥ 5), given van Hoeij's closed form in terms of Apéry numbers A005258 | `a260667.md` |
| A143413, A143415 | Bala's congruences for Apéry-like numbers for e, in the stronger form a(n+m) ≡ (−1)^m a(n), b(n+m) ≡ b(n) (mod m) for every m | `a143413.md` |
| A278070 (general), A361036 (general) | **Prior art: open-math-agents already has a Lean proof** (independent proof here); Bala's conjectures b(n+k) ≡ b(n) mod k for b(n) = n![xⁿ] F^{Q(n)} exp(x G^{P(n)}) with integer F, G (F(0)=G(0)=1) and integer polynomials P, Q; special cases were proved by AI agents in Lean | `a278070.md` |
| A300326 | Hasler's conjecture: a(n) mod p is p(p−1)-periodic for p ≥ 5 (closed form of L(b), CRT, harmonic sums) | `a300326.md` |
| A326584 | Luschny's three conjectures (Bernoulli gcd = n iff prime/Carmichael; odd a(n)=1 iff A121707; Korselt fixed points) via von Staudt–Clausen and Faulhaber | `a326584.md` |
| A363574, A363568 | Hanna's two conjectures: n[xⁿ]log A ≡ 2σ(n) mod 4 (mod-4 reduction + Jacobi's (q;q)³ + theta identities) | `a363574.md` |
| A268298 (partial) | a(3^k) = 1 proved via a pairing cancellation; converse proved for N = 3^k·p and verified to 6000 | `a268298.md` |
| A248107 = A352561 | affine Mendelsohn triple systems ↔ ℤ[ω]-modules (Sloane's conjecture): f²−f+1=0 and isomorphisms are module isomorphisms | `a248107.md` |
| A357509, A357568, A357569 | Bala's level-r conjectures mod p^(3r+3) (incl. general-k Conjecture 2 of A357568/A357569) via a scaled Jacobsthal lemma for balanced binomial products; p ≥ 7 (r ≥ 2), p = 5 (r ≥ 3). A357569 Conj 1 was already proved in OEIS Open | `balanced_binomials.md` |
| A357565, A357566, A357671, A357672, A357673, A357674 | Bala's level-1 conjectures a(p) ≡ a(1) mod p⁵ (Conj 1, and Conj 3 for all m at level 1), p ≥ 7, via weights −2m², m(m+2) for sums of squares/cubes of C(n+k−1,k) and the harmonic identity 2pH(1,2) ≡ 3H⁽²⁾ mod p³. (A357565 Conj 2, A357674 Conj 1 were already proved in OEIS Open) | `bala_sums_r1.md` |

Partial: A195055 (ζ(2) part), A143062, A002895 (reduced to one 2-adic congruence). These are marked as partial in the notes.
