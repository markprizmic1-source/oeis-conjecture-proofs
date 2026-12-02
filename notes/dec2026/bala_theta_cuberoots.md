# Bala's cube-root theta-series congruences (Feb 2021): A111984, A193236, A193237, A202210, and A202438 (mod 7 part)

**Setup.** Each entry is A = S^α with α = ±1/3, where

  S = Σ_{n≥0} (2n+1)·cⁿ·(±x)^{n(n+1)/2}

for an integer c, and S(0) = 1.

## Two lemmas
**Lemma 1 (support of S mod p).** Let T_n = n(n+1)/2.
- For p = 5: T_n mod 5 is 0, 1, 3, 1, 0 for n ≡ 0, …, 4. When T_n ≡ 3 we have n ≡ 2, so 2n+1 ≡ 0. Hence S mod 5 is supported on exponents ≡ 0 or 1 mod 5.
- For p = 7: T_n mod 7 is 0, 1, 3, 6, 3, 1, 0. When T_n ≡ 6 we have n ≡ 3, so 2n+1 ≡ 0. Hence S mod 7 is supported on exponents ≡ 0, 1 or 3 mod 7.

This uses neither cⁿ nor the sign, so it covers every entry.

**Lemma 2 (Frobenius splitting).** Suppose α = c₀ + p·d with c₀ a nonnegative integer and d ∈ Z₍ₚ₎. Then

  S^α = S^{c₀}·(S^p)^d ≡ S^{c₀}·S(x^p)^d  (mod p).

Here S^p ≡ S(x^p) mod p, the power d is p-integral, and S(x^p)^d is a series in x^p. So the residues of exponents mod p in S^α mod p are those of S^{c₀}.

The decompositions used are:
- p = 5: 1/3 = 2 + 5·(−1/3), and −1/3 = 3 + 5·(−2/3);
- p = 7: −1/3 = 2 + 7·(−1/3).

## Results
- **A111984 and A202210** (α = 1/3, p = 5). S² is supported on exponents ≡ 0, 1, 2 mod 5, so **a(5n+3) ≡ a(5n+4) ≡ 0 mod 5**. This is stronger than the conjecture.
- **A193236 and A193237** (α = −1/3).
  - p = 5: S³ is supported on residues {0, 1, 2, 3}, so **a(5n+4) ≡ 0 mod 5**.
  - p = 7: S² is supported on residues {0, 1, 2, 3, 4, 6}, so **a(7n+5) ≡ 0 mod 7**.
- **A202438** (α = −1/3, p = 7): **a(7n+5) ≡ 0 mod 7**. Its mod-25 conjecture, a(25n+24) ≡ 0, is not addressed.

All of these are consistent with the listed data (18–22 terms).
