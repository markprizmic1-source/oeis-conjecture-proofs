# A396099, A396807, A107099, A373308, A202943

## A396099: all four conjectures
**Equation.** A = x + A^{∘2}·A^{∘3}, where A^{∘k} is the k-th compositional iterate.

**Uniqueness.** The product A^{∘2}·A^{∘3} starts at x². Its xⁿ coefficient involves only a(k) with k < n, so the solution is unique over any ring.

**Proof.** The candidate is A* = x + x² + (x³ + 3x⁴ + 3x⁵ + x⁶)/(1 − x⁴). The script `scripts/dec2026/check_A396099_A396807.py` checks the following exactly, as identities of rational functions mod 4:
- A* ≡ x + A*^{∘2}·A*^{∘3} (mod 4), so A ≡ A*. This gives the pattern [1, 3, 3, 1] mod 4 for n > 2, and all terms odd.
- A*^{∘2} ≡ x + 2x² (mod 4). This gives [xⁿ]A(A(x)) ≡ 0 mod 4 for n > 2.
- A* − x·A*^{∘3} ≡ x + 2x³/(1 − x) (mod 4). This gives \[xⁿ](A − x·A^{∘3}) ≡ 2 mod 4 for n > 2. ∎

## A396807: a(n) ≡ 1 mod 10, and [xⁿ]A^{∘k} ≡ k^{n−1} mod 10
**Equation.** A = x + A^{∘5}·A^{∘6}.

**Proof.** Take f = x/(1−x). Its iterates are f^{∘k} = x/(1 − kx) for every integer k. Then x + f^{∘5}·f^{∘6} = x + x²/((1 − 5x)(1 − 6x)). Mod 10, (1 − 5x)(1 − 6x) = 1 − 11x + 30x² ≡ 1 − x, so the right side is ≡ f. By uniqueness, A ≡ f mod 10. Hence [xⁿ]A^{∘k} ≡ [xⁿ]x/(1 − kx) = k^{n−1}. ∎ (This is also checked by the script.)

The sibling A396797 (mod 6) was proved by S. P. Shanmuga Sundaram (2026), presumably by a similar argument.

## A107099: [xⁿ]A ≡ 0 mod 3 unless n = 3^k
**Equation.** A(A(x)) = x + 4x³.

**Uniqueness.** The coefficient of xⁿ in A∘A is 2a(n) plus earlier terms, and 2 is invertible mod 3. So the solution mod 3 is unique.

**Proof.** Over F₃, the map x + 4x³ ≡ x + x³ acts as the operator 1 + F on additive series Σ c_j x^{3^j}, where F is Frobenius. Let S = Σ_j C(1/2, j)·x^{3^j}; the coefficients C(1/2, j) are 3-integral. As an operator, S = (1 + F)^{1/2}, so S∘S = 1 + F, i.e. S(S(x)) ≡ x + x³. Hence A ≡ S mod 3. ∎ (Checked against 22 terms.)

## A373308: a(3n) ≡ Thue–Morse(n) mod 3, and 3 | a(3n+1), a(3n+2)
**Definition.** The g.f. is Π_{n≥0}(1 − x^{2^n})³.

**Proof.** We have Π_n(1 − x^{2^n}) = Σ_m t_m x^m with t_m = (−1)^{s₂(m)}, where s₂ is the binary digit sum. Its coefficients lie in {±1}, so Frobenius gives (Σ t_m x^m)³ ≡ Σ t_m x^{3m} mod 3. Since t_m = −1 ≡ 2, this matches A001285 = [1, 2, 2, 1, …]. ∎ (The third conjecture, about the exact zeros, is not addressed.)

## A202943: parity
**Definition.** A = S^{1/3}, where S = Σ (n+1)(n+2)/2·2^{n(n−1)}·xⁿ.

**Proof.** S ≡ 1 + 3x ≡ 1 + x mod 2, since n(n−1) ≥ 2 for n ≥ 2. Write S = (1 + x)(1 + 2W). Then S^{1/3} = (1 + x)^{1/3}(1 + 2W)^{1/3}, and the second factor is ≡ 1 mod 2 because C(1/3, k) is 2-integral.

The 2-adic expansion of 1/3 is 1 + 2 + 8 + 32 + …, so its binary digits are 1 exactly at positions 0, 1, 3, 5, 7, …. By Lucas' theorem with a 2-adic exponent,

  A ≡ (1 + x)·Π_{k≥0}(1 + x^{2^{2k+1}}) = (1 + x)(1 + x²)(1 + x⁸)·Π_{k≥0}(1 + x^{32·4^k}) mod 2.

The last product is Σ_{m ∈ A000695} x^{32m}. This is the conjecture, provided the sum over A000695 includes its first term 0 (otherwise a(0) = 1 would not be accounted for). ∎ (Checked against 13 terms.)
