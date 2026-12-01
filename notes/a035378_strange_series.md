# A035378: Bala's mod-5 congruences, with a 5^λ lift and all mod-p relations

**Sequence.** a(n) = [xⁿ] F(x−1), where F(q) = Σ_{k≥0} (q;q)_k is the Kontsevich–Zagier "strange" series. So A035378 is the expansion of F about q = −1. The data begins 3, 11, 72, 635, 7085, …

**Conjecture (P. Bala, 19 Jun 2023).** For all n ≥ 0:
- a(5n+3) ≡ 0 (mod 5),
- a(5n+4) ≡ 0 (mod 5),
- a(5n+2) ≡ 2·a(5n+1) (mod 5).

## Results

**Theorem A.** Bala's conjecture is true.

**Theorem B (5-power lift).** For all λ, m ≥ 1:
- a(5^λ m − 1) ≡ 0 (mod 5^λ),
- a(5^λ m − 2) ≡ 0 (mod 5^λ),
- **a(5^λ m − 4) ≡ 3·a(5^λ m − 3) (mod 5^λ).**

The first two lines are already known (Goswami 2020, see Priority below). The third is new. For λ = 1 it is the third of Bala's congruences, since 3a(5n+2) ≡ a(5n+1) ⇔ a(5n+2) ≡ 2a(5n+1) (mod 5).

**Theorem C (every prime p ≥ 5).** Let Y_p = {(n²−1)/24 mod p : 1 ≤ n ≤ p−1, gcd(n, 6) = 1}, so |Y_p| = (p−1)/2. Suppose α_0, …, α_{p−1} ∈ ℤ satisfy

  Σ_{j=0}^{p−1} α_j (−1)^j C(y, j) ≡ 0 (mod p) for every y ∈ Y_p.

Then Σ_j α_j a(pm + j) ≡ 0 (mod p) for all m ≥ 0. These relations form an F_p-space of dimension (p+1)/2.

Examples:
- p = 5: Y = {0, 2}. The space is spanned by a(5m+1) + 2a(5m+2), a(5m+3) and a(5m+4); this is Theorem A.
- p = 7: Y = {0, 1, 5}. Relations: a(7m+6) ≡ 0, a(7m+2) + a(7m+3) ≡ 0, a(7m+3) + 2a(7m+4) ≡ 0, a(7m+4) + 5a(7m+5) ≡ 0 (mod 7).

Empirically (data rank, m < 60, p = 5, 7, 11, 13) these are *all* the relations mod p. That is the q = −1 analogue of Garvan's Conjecture 1.10 for Fishburn numbers. It is not proved here.

## Proof

**Step 1: the strange identity at q = −1.** Zagier (Topology 40 (2001)) proved the following for every root of unity ζ. As t → 0⁺, F(ζe^{−t}) and −½ Σ_{n≥1} n χ₁₂(n) (ζe^{−t})^{(n²−1)/24} have the same asymptotic expansion.

Take ζ = −1. For gcd(n, 6) = 1 we have (−1)^{(n²−1)/24} = χ₈(n), where χ₈ = (2/·). So χ₁₂(n)(−1)^{(n²−1)/24} = ψ(n), where ψ = χ₁₂χ₈ has period 24, with:
- ψ = +1 on n ≡ ±1, ±5 (mod 24),
- ψ = −1 on n ≡ ±7, ±11 (mod 24),
- ψ = 0 otherwise.

With 1 − x = e^{−t} we get F(x−1) = F(−e^{−t}) = Σ a(n)(1−e^{−t})ⁿ. So a(n) = −½·H_{1,24,ψ}(n), in the notation of Guerzhoy–Kent–Rolen (GKR, arXiv:1411.1047). Here P_{1,24,ψ}(q) = Σ nψ(n) q^{(n²−1)/24} ∈ ℤ[[q]].

**Step 2: ψ is good in the GKR sense.**
- ψ = ψ_{1,7} + ψ_{5,11} + ψ_{19,13} + ψ_{23,17}.
- Each pair satisfies v ≡ 7u (mod 24), with C = 7 coprime to 24.

GKR Theorem 2.2 then gives

  a(j) = −½ (−1)^j 𝕃_ψ( x·C((x²−1)/24, j) ),  where 𝕃_ψ(x^k) = L(−k, ψ).

*Check:* evaluating the right side exactly with Bernoulli polynomials reproduces a(0..12) exactly (lcheck.py).

**Step 3: the GKR p-adic lemma.** GKR Theorem 2.1: let χ be good with period M, p a prime with p ∤ M, and f ∈ ℚ[x] integer-valued on supp χ. If f(n) ≡ 0 (mod p^A) for all n ∈ supp χ, then 𝕃_χ(f) ≡ 0 (mod p^A). Here M = 24, p ≥ 5, and supp ψ = {n : gcd(n, 6) = 1}.

Throughout, for such n write y = y(n) = (n²−1)/24 ∈ ℤ_{≥0}.

**Step 4: residues of y.**
- If p ∤ n, then y mod p ∈ Y_p.
- If p | n, then y ≡ −1/24 (mod p), the exceptional residue. In that case the factor x = n in f already supplies one factor of p.

**Proof of Theorem C.** Let f(x) = x·Σ_j α_j (−1)^j C(y, pm + j). Then Σ_j α_j a(pm+j) = −½(−1)^{pm} 𝕃_ψ(f).

Write y = y₀ + p·ŷ with 0 ≤ y₀ < p. Lucas's theorem gives C(y, pm+j) ≡ C(y₀, j)·C(ŷ, m) (mod p). Hence

  f(n) ≡ n·C(ŷ, m)·Σ_j α_j(−1)^j C(y₀, j) (mod p).
- If p | n, this is 0 because of the factor n.
- Otherwise y₀ ∈ Y_p, and the hypothesis makes the sum vanish.

Step 3 then gives the result.

For the dimension: the vectors ((−1)^j C(y, j))_{j<p}, y ∈ Y_p, are linearly independent. They are p-adic falling-factorial evaluations at distinct points, so a triangular change of basis turns them into a Vandermonde system. So the annihilator has dimension p − (p−1)/2 = (p+1)/2.

**Proof of Theorem A.** Apply Theorem C with p = 5. Then Y_5 = {0, 2}, and:
- α = e₃ and α = e₄ work, since C(0, j) = C(2, j) = 0 for j ≥ 3.
- α = (0, 1, 2, 0, 0) works: −C(y,1) + 2C(y,2) equals 0 at y = 0, and −2 + 2 = 0 at y = 2.

**Proof of Theorem B (third congruence).** Let K = 5^λ m and k = K − 4. From C(y, k+1) = C(y, k)(y − k)/(k+1),

  a(k) − 3a(k+1) = −½(−1)^k 𝕃_ψ(f),  with f = x·C(y, k)·(3y + 9 − 2K)/(K − 3).

K − 3 is a 5-adic unit, so it suffices to show v₅(n·C(y, k)·(3y + 9 − 2K)) ≥ λ for gcd(n, 6) = 1.

In base 5, k = K − 4 has digit 1 in position 0 and digit 4 in positions 1, …, λ−1. By Kummer, v₅ C(y, k) is the number of borrows in y − k (and C(y, k) = 0 if y < k).
- **5 ∤ n:** then y ≡ 0 or 2 (mod 5).
  - If y₀ = 0, position 0 borrows, and the borrow propagates through all λ positions, so v₅ ≥ λ.
  - If y₀ = 2, let t ≤ λ−1 be the number of 4-digits of y in positions 1..t. Then there are at least λ−1−t borrows. Also y = 5^{t+1}(1+w) − 3, so 3y + 9 − 2K = 3(y+3) − 2K has v₅ ≥ min(t+1, λ). The total is ≥ λ.
- **5 | n:** then 24y + 1 = n² ≡ 0 (mod 25), so y ≡ −1/24 = 1 + 25 + 625 + … (5-adically). So y₁ = 0, which forces borrows in positions 1..λ−1, giving λ−1 borrows. The factor n supplies the last one, so v₅ ≥ λ.

The first two lines of Theorem B follow the same way:
- Position 0 of K−1 (digit 4) and of K−2 (digit 3) exceeds y₀ ∈ {0, 1, 2}, so position 0 borrows and the borrow chain gives λ borrows. ∎

## Verification (exact data, scripts in this folder)

| Script | What it checks |
|---|---|
| fast.py | a(n) mod 5⁶ for n < 2500, and mod 1001 for n < 1500 (matches the OEIS terms) |
| verify_B.py | Theorem B for λ ≤ 4 on all available m |
| relspace.py | Theorem C relation spaces for p = 5, 7, 11, 13, all of which hold; data rank shows there are no further relations |
| lift.py | the pointwise 5-adic inequality, for n < 3000 and λ ≤ 3 |
| lcheck.py | the L-value formula against the published terms |
| dissect.py | the 5-dissection orders at q = −1 (heuristic) |

## Priority and value

- **Goswami,** "Congruences for generalized Fishburn numbers at roots of unity", arXiv:2006.09659, Remark 3.4 (N = 2, r = 1, s = 0). This proves ξ(5^λ m − 1) ≡ ξ(5^λ m − 2) ≡ 0 (mod 5^λ) for the coefficients of F(−1−q), and ξ(n) = (−1)ⁿ a(n). **So Bala's first two congruences were already proved, and the OEIS entry doesn't say so.** Goswami's refined part (S*) needs N | rp, which fails here, and he gives no linear relations.
- **Analogues at q = 1:** Garthwaite–Rhoades proved ξ(5n+2) ≡ 2ξ(5n+1) for the Fishburn numbers (A022493). Garvan (arXiv:1406.5611) gives general relation families at q = 1 only.
- **New here, as far as found:**
  - the third congruence at q = −1,
  - its 5^λ lift,
  - the complete (p+1)/2-dimensional mod-p relation family at q = −1 (Theorem C).
- **Method:** this is the GKR framework applied at ζ = −1 via Zagier's identity. The new ingredient is the twisted character ψ = χ₁₂χ₈ and the Lucas / Kummer bookkeeping.
- **Value:** about 2.5/10. It is a clean, complete answer to an OEIS conjecture, plus a natural generalization, but it uses standard technology.
- **Suggested OEIS edit for A035378:**
  - Cite Goswami for the first two congruences.
  - Note the third is proved, and add the link.
  - Optionally add the a(5^λ m − 4) ≡ 3a(5^λ m − 3) (mod 5^λ) formula.

## References
- D. Zagier, Vassiliev invariants and a strange identity related to the Dedekind eta-function, Topology 40 (2001) 945–960.
- P. Guerzhoy, Z. Kent, L. Rolen, Congruences for Taylor expansions of quantum modular forms, arXiv:1411.1047 (Thms 2.1, 2.2).
- A. Goswami, Congruences for generalized Fishburn numbers at roots of unity, arXiv:2006.09659.
- F. Garvan, Congruences and relations for r-Fishburn numbers, arXiv:1406.5611.
- S. Ahlgren, B. Kim, Dissections of a "strange" function, arXiv:1408.1334.
- G. Andrews, J. Sellers, Congruences for the Fishburn numbers, arXiv:1401.5345.
