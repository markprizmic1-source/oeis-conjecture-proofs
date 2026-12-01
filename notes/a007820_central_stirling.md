# A007820: for odd m, m² divides S(2m, m)

**Status:** proved for all odd m (conjecture of Peter Bala, Mar 30 2025). The proof is elementary.
**Priority check (1 Dec 2026):** OEIS A007820 has no proof link. Its %H link (Chan–Manna) and the cited references (Adelberg–Lengyel 2025, Lengyel) are 2-adic only. Searches of arXiv and Google found no result on S(2n,n) mod n². Also checked arXiv:2608.07293 (mixed Stirling, mod p and p²; different objects) and arXiv:2102.07561 (realizability).

## Theorem
Let m be odd and k odd. Put R = {−(m−1)/2, …, (m−1)/2} and n = m.

1. h_k(1,…,m) ≡ (m(m+k)/2) · h_{k−1}(R) (mod m²).
2. Since S(m+k, m) = h_k(1,…,m), it follows that S(m+k, m) ≡ (mk/2) · h_{k−1}(R) (mod m²).
3. In particular, m² | S(m+k, m) whenever m | k. Taking k = m gives **m² | S(2m, m)**, which is A007820's conjecture.

Here h_k is the complete homogeneous symmetric polynomial. (m+k)/2 is an integer because m and k are odd.

## Proof
**(a) The setup.**
- Recall S(m+k, m) = h_k(1,…,m), from Σ_n S(n,m)xⁿ = x^m / ∏_{j≤m}(1−jx).
- Map each j ∈ {1,…,m} to r_j ∈ R with j = r_j + m·ε_j. Then ε_j = 0 for j ≤ (m−1)/2, and ε_j = 1 otherwise. The j with ε_j = 1 have r_j ∈ I := {0, −1, …, −(m−1)/2}, with |I| = (m+1)/2.

**(b) Taylor expansion.**
- h_k has integer coefficients, so each ∂^α h_k / α! does too. Hence
  h_k(1,…,m) = h_k(R + mε) ≡ h_k(R) + m · Σ_{i∈I} ∂_i h_k(R) (mod m²).

**(c) Odd degrees vanish.**
- R = −R, so H(t) := ∏_{r∈R} (1−rt)^{−1} is even in t. Therefore h_j(R) = 0 for every odd j. In particular h_k(R) = 0.

**(d) The first-order term.**
- ∂_i H = t·H / (1 − x_i t), so ∂_i h_k = Σ_{a≥0} x_i^a · h_{k−1−a}.
- Summing over i ∈ I gives Σ_{i∈I} ∂_i h_k(R) = Σ_a P_a(I) · h_{k−1−a}(R), where P_a is the power sum.
- For odd a the factor h_{k−1−a}(R) has odd degree, so it vanishes by (c).
- For even a ≥ 2: P_a(I) = Σ_{r=1}^{(m−1)/2} r^a = P_a(R)/2.
- For a = 0: P_0(I) = (m+1)/2 = P_0(R)/2 + 1/2.
- Hence Σ_{i∈I} ∂_i h_k(R) = ½ · Σ_{i∈R} ∂_i h_k(R) + ½ · h_{k−1}(R).

**(e) Euler translation identity.**
- With n variables, h_k(X + s) = Σ_j C(n+k−1, j) s^j h_{k−j}(X). So Σ_i ∂_i h_k = (n+k−1) h_{k−1}.
- For R we have n = m, so Σ_{i∈R} ∂_i h_k(R) = (m+k−1) h_{k−1}(R).
- Therefore Σ_{i∈I} ∂_i h_k(R) = ((m+k)/2) · h_{k−1}(R), which is an exact identity of integers.

**(f) Conclusion.**
- Substituting into (b): h_k(1,…,m) ≡ m · ((m+k)/2) · h_{k−1}(R) (mod m²).
- Since m is odd, 2 is invertible mod m². So m(m+k)/2 ≡ (m² + mk)·2⁻¹ ≡ mk·2⁻¹ (mod m²). This gives the second form: S(m+k, m) ≡ mk·2⁻¹ · h_{k−1}(R) (mod m²).
- If m | k, then mk/2 · h_{k−1}(R) is divisible by m², so S(m+k, m) ≡ 0. ∎

## Remarks
- **Sharpness.** For every odd prime p < 400 tested, v_p(S(2m,m)) = 2v_p(m) exactly, for all odd m < 402 with p | m. So m² cannot be improved to m³ in general.
- **Odd m is necessary.** For even m, R is not symmetric, and the statement fails (e.g. m = 2: S(4,2) = 7).
- **Corollary.** m² | S(m+k, m) for every odd multiple k of m, e.g. m² | S(4m, m) for odd m.

## Verification
- verify.py checks the congruence in the Theorem for all odd m ≤ 151 and odd k ≤ 4m+3: 11,704 cases, 0 failures.
- num.py gives the valuation data.
