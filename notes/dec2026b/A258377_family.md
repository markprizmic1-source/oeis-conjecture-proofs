# A258377–A258381: 2-adic periodicity of the "BINOMIAL(BINOMIAL)" family

**Sequences.** For k = 2, 3, 4, 5, 6 (A258377, A258378, A258379, A258380, A258381), the o.g.f. satisfies

  A(z)^k = (1/(1−z))·[BB(A)(z)]^{k−1},  BB(A)(z) = A(z/(1−2z))/(1−2z) (binomial transform applied twice).

**Claims (in each entry, checked to n = 1000).**
- A258377 (k = 2), A258381 (k = 6): a(n) is always odd; a(n) mod 2^K is purely periodic with period 2^{K−1}.
- A258378 (k = 3): a(n) ≡ 1 (mod 4); A258380 (k = 5): a(n) ≡ 1 (mod 8); A258379 (k = 4): a(n) odd.
- In all five: a(n) mod 2^K is purely periodic with period dividing 2^{K−1}, for every K.

**Status: all PROVED**, from one structural theorem.

## Theorem
Let B(z) = (2/(2+z))·A(z/(2+z)). Then B^k = (B(z/(1−z))/(1−z))^{k−1}, so B has integer coefficients b_j, and

  a(n) = Σ_j 2^j b_j C(n, j).

*Proof.* Put w = z/(2+z). Then 1/(1−w) = (2+z)/2, A(w) = (2+z)B(z)/2, w/(1−2w) = z/(2−z) = u/(2+u) with u = z/(1−z), and 2 + u = (2−z)/(1−z). Hence BB(A)(w) = A(z/(2−z))·(2+z)/(2−z) = (2+z)·B(u)/(2(1−z)). Substituting: the left side is ((2+z)/2)^k·B(z)^k and the right side is ((2+z)/2)·((2+z)B(u)/(2(1−z)))^{k−1} = ((2+z)/2)^k·(B(u)/(1−z))^{k−1}; cancelling gives B^k = (B(z/(1−z))/(1−z))^{k−1}. Comparing coefficients of z^n, b_n appears with coefficient k on the left and k − 1 on the right (since [z^n] B(z/(1−z))/(1−z) = Σ_j C(n,j) b_j), so b_n = (integer polynomial in b_0..b_{n−1}); with b_0 = 1, B ∈ Z[[z]]. Finally B(z) = (2/(2+z))A(z/(2+z)) is the inverse binomial transform of A evaluated at z/2, i.e. the Newton coefficients c_j = Σ_i (−1)^{j−i}C(j,i)a(i) equal 2^j b_j. ∎

## Consequences
1. **Periodicity.** a(n + 2^{K−1}) − a(n) = Σ_j 2^j b_j Σ_{i=1}^{j} C(2^{K−1}, i) C(n, j−i), and v_2(2^j C(2^{K−1}, i)) = j + K − 1 − v_2(i) ≥ K because v_2(i) ≤ i − 1 ≤ j − 1. So a(n) mod 2^K is purely periodic with period dividing 2^{K−1}, for every K and every member of the family.
2. **Residues.** a(n) ≡ b_0 = 1 (mod 2): all terms odd. Comparing z^1: k·b_1 = (k−1)(b_1 + 1), so b_1 = k − 1. Then a(n) ≡ 1 + 2(k−1)n (mod 4): for k = 3 and 5, a(n) ≡ 1 (mod 4). For k = 5 also a(n) ≡ 1 + 8n + 4b_2·C(n,2) ≡ 1 (mod 8) because b_2 = 26 is even.
3. **Exact period** (k = 2, 6). Expanding a(2^{K−2}) mod 2^K (K ≥ 3), only j = 1, 2 survive: a(2^{K−2}) ≡ 1 + 2^{K−1}(b_1 + b_2(2^{K−2} − 1)) (mod 2^K), so the period is exactly 2^{K−1} iff b_1 + b_2 is odd. For k = 2: b_1 + b_2 = 1 + 2 = 3; for k = 6: 5 + 40 = 45. Both odd, and for K = 2 b_1 is odd, so the minimal period is exactly 2^{K−1}, as claimed.

## Verification
`scripts/dec2026b/A258377_family.py` builds each sequence from the B-recursion, checks it against the original functional equation over Q (40 terms) and the data, and checks the periodicity mod 2^K (K ≤ 7, n < 140) and the residue claims.
