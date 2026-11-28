# Proofs of conjectures from the OEIS

Short, self-contained proofs of conjectured generating functions recorded in the [OEIS](https://oeis.org). Each comes with a script that checks it against the data.

Paper: [`paper/five_oeis_conjectures.pdf`](paper/five_oeis_conjectures.pdf)

| Sequence | Conjecture (by) | Proof idea | Script |
|---|---|---|---|
| [A048285](https://oeis.org/A048285) | Dyck paths with nondecreasing peaks: Σ (x(1−x))ⁿ / Π_{i=2..n+1} (1−2x+xⁱ) (P. Bala, 2017) | recursion on the height of each peak, plus 1−2x+xⁱ = (1−x)(1−x−…−x^{i−1}) | `scripts/a048285.py` |
| [A225114](https://oeis.org/A225114) | skew partitions without empty rows/columns: 1/(2 − S), where S is the continued fraction with numerators x,x,x²,x²,… (M. Kurkov, 2024) | split into connected components (parallelogram polyominoes); odd contraction of S gives the Bousquet-Mélou–Viennot J-fraction | `scripts/a225114.py` |
| [A167638](https://oeis.org/A167638) | 1 + x³·exp(Σ g(n,x) x^{2n}/n) (P. Bala, 2024) | logarithmic g.f. of Σ_k C(n,k)² y^k, then algebra | `scripts/a167638.py` |
| [A237757](https://oeis.org/A237757) | Σ q^{2(n+1)²} / (q;q)_{2n+1} (P. Bala, 2021) | partitions into exactly 2m parts ≥ m, minus those with all parts ≥ m+1 | `scripts/a237757.py` |
| [A118301](https://oeis.org/A118301), [A118302](https://oeis.org/A118302) | limits of alternating sums of 1/(x;x²)ₙ (P. Bala, 2021) | telescoping, then Fine's refinement of Euler's partition theorem | `scripts/a118301.py`, `scripts/fine_refinement.py` |

## Supercongruence: partial proof of Sun's conjecture for A208425

Paper: [`paper/a208425_supercongruence.pdf`](paper/a208425_supercongruence.pdf). Script: `scripts/a208425.py`.

For a(n) = Σ_k (n+k)!/((n−2k)! k!³) ([A208425](https://oeis.org/A208425)), Z.-W. Sun (2016) conjectured that (a(pn) − a(n))/(pn)³ is a p-adic integer for every prime p > 3. We prove a(pn) ≡ a(n) (mod p³) for all n. This settles the conjecture when p ∤ n, and gives a short proof of the case n = 1 via a Lucas-sequence identity. The case p | n (modulus p^{3+3v_p(n)}) is still open. The paper states a stronger blockwise conjecture that would imply it (verified numerically to level s = 3, with the exponent sharp), and explains why the Beukers–Vlasenko and Alinquant–Osburn methods don't apply directly.

Proof idea: split the sum into blocks of p consecutive k. The terms with p | k match a(n) by Jacobsthal's congruence. Modulo p³, each normalized block sum is a quadratic G₀Y + KY² in the single quantity Y = p(n − 2k/p). G₀ ≡ 0 by the Sun–Tauraso congruence for Σ C(2k,k)/k, and K ≡ 0 follows from the n = 1 case.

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

## A296056: the inverse "Catbert" determinants are integers (proof of T. Richardson's conjecture)

Paper: [`paper/a296056_catbert.pdf`](paper/a296056_catbert.pdf). Script: `scripts/a296056.py` (needs sympy).

Let A_n be the matrix with entries 1/C(i+j−2), where C(k) is the k-th Catalan number. T. Richardson (2017) conjectured that det(A_n⁻¹) is always an integer ([A296056](https://oeis.org/A296056)). We prove it:
- Since 1/C(k) = (2)_k / ((1/2)_k 4ᵏ), det A_n is a Hankel determinant of beta-type moments, which can be evaluated through the norms of the Jacobi polynomials.
- This gives a(n+1)/a(n) = 4 C(2n−1)² (4n−1)(2n−1)²(2n−3) / (3(n+1)).
- Kummer's carry theorem shows this ratio is a positive integer.

## A183069 / A003162 / A003161 / A333592: Bala's supercongruence, full proof (independent; first proved by Wentao Li)

Paper: [`paper/a183069_supercongruence.pdf`](paper/a183069_supercongruence.pdf). Script: `scripts/a183069.py` (standard library; 11,070 checks).

For a(n) = Σ_k ((n−k)/n)·C(n+k−1,k)² ([A183069](https://oeis.org/A183069)), P. Bala conjectured that a(np^k) ≡ a(np^{k−1}) (mod p^{3k}) for all primes p ≥ 5. The same conjecture is recorded at [A003162](https://oeis.org/A003162) and [A003161](https://oeis.org/A003161).

**This was first proved by Wentao Li (October 2026)** in Lean, recorded in [google-deepmind/formal-conjectures PR #7108](https://github.com/google-deepmind/formal-conjectures/pull/7108). We give an independent, short human-readable proof:
- Pfaff's transformation and a telescoping identity give a(N) = (3u(N) − C(2N,N)²)/2, where u(N) = C(2N,N)·Σ_j ((N−j)/(N+j))·C(N,j)².
- The terms with p | j match termwise by Jacobsthal's congruence.
- The terms with p ∤ j cancel by Jacobsthal again.
- The A003161/A003162 consequences use the cubic ballot identity of Miana–Ohtsuka–Romero.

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

See also the separate repositories:
- [isthmus-free-toroidal-maps](https://github.com/markprizmic1-source/isthmus-free-toroidal-maps) (proof of the conjectured g.f. for [A343093](https://oeis.org/A343093))
- [cyclic-latin-transversals](https://github.com/markprizmic1-source/cyclic-latin-transversals) (new terms of [A006717](https://oeis.org/A006717)/[A003111](https://oeis.org/A003111))

## Author
Mark Vladimir Prizmic (markvprizmic@alumni.ucla.edu). The proofs, computer checks and draft were produced with the assistance of Claude (Anthropic).

## License
Text: CC BY 4.0. Code: MIT.
