# Hanna bilateral-sum batch: A363104, A363184, A379202, A379204, A356508, A292180

Each proof below cancels or pairs terms of the doubly infinite sum and then reduces mod 4 or mod 8. Every formula was checked against the full OEIS data: 21 to 78 terms per entry, with no mismatches.

---
## A363104: 4 = Σ_{n∈Z} (−x)^n (4A + x^{n−1})^{n+1}
**Conjecture.** A ≡ θ₃(x) (mod 4).

**Proof.** Expand each term binomially in 4A. Terms of order (4A)^{≥2} lie in 16·Z[[x]].
- n = −1 and n = 0 together give −1/x + (4A + 1/x) = 4A.
- n ≥ 1 gives (−1)^n x^{n²+n−1} + 4(n+1)(−1)^n A x^{n²} + 16(…).
- n = −j with j ≥ 2: write 4A + x^{−j−1} = x^{−j−1}(1 + 4A x^{j+1}). The term is (−1)^j x^{j²−j−1}(1 + 4A x^{j+1})^{1−j} = (−1)^j x^{j²−j−1} + 4(1−j)(−1)^j A x^{j²} + 16(…).

The pure powers cancel: setting j = n + 1 gives the same exponent with the opposite sign. For m ≥ 2, the coefficient of 4A x^{m²} is (m+1)(−1)^m + (1−m)(−1)^m = 2(−1)^m. For m = 1 it is −2, which fits the same formula. So 4A + 4A·2Σ_{m≥1}(−1)^m x^{m²} + 16R = 4, that is,

  A θ₄(x) = 1 − 4R.

Here R ∈ Z[[x]], and its x^N coefficient involves only a(j) with j < N, so A is integral. By θ₃(x)θ₄(x) = θ₄(x²)² ≡ 1 (mod 4), we get A ≡ 1/θ₄ ≡ θ₃ (mod 4). ∎

## A363184: 4 = Σ_{n∈Z} (−1)^n x^n (4A + x^{2n−1})^{n+1}
**Conjecture.** A ≡ θ₃(x²) (mod 4).

**Proof.** The computation is identical with exponents 2n² ± …. The n = −1 and n = 0 terms give 4A, the pure powers (−1)^n x^{2n²+2n−1} cancel by j = n + 1, and the linear terms sum to 4A(θ₄(x²) − 1). Hence Aθ₄(x²) ≡ 1, so A ≡ θ₃(x²) (mod 4). ∎

---
## A379202: 1/x = Σ_{n∈Z} A^n (A^n + 2)^{n+1}, A = x + …
**Conjecture.** a(n) is even for n > 1, i.e. A ≡ x (mod 2).

**Proof.** Sort the terms:
- n = 0 gives 3.
- n ≥ 1 gives A^n(A^n + 2)^{n+1} ≡ A^{(n+1)²−1}.
- n = −k gives A^{k²−2k}(1 + 2A^k)^{1−k} ≡ A^{(k−1)²−1}. For k = 1 this is A^{−1}, and for k = 2 it is (1 + 2A²)^{−1} ≡ 1.

Modulo 2:

  1/x ≡ A^{−1} + 3 + 1 + Σ_{m≥2} A^{m²−1} + Σ_{m≥2} A^{m²−1} ≡ A^{−1}.

So A ≡ x (mod 2). ∎

## A379204: 1/x = Σ_{n∈Z} A^n (A^n + 4)^{n+1}
**Conjectures.** a(n) is even for n > 1, and a(n) ≡ 2 (mod 4) iff n = (k−1)² + 1 for some k > 1.

**Theorem.** A ≡ x + 2Σ_{m≥1} x^{m²+1} (mod 4).

**Proof.** The same sorting works mod 4, because (1 + 4u)^e ≡ 1 (mod 4). The n = 0 term is 5, and k = 2 gives 1. So

  1/x ≡ A^{−1} + 6 + 2Σ_{m≥2} A^{m²−1} = A^{−1} + 2Σ_{m≥1} A^{m²−1} (mod 4).

Mod 2 this gives A ≡ x. Write A = x(1 + 2C). Then A^{−1} ≡ x^{−1}(1 + 2C) and 2A^j ≡ 2x^j (mod 4). Hence 2C/x + 2Σ_{m≥1} x^{m²−1} ≡ 0, i.e. C ≡ Σ_{m≥1} x^{m²} (mod 2). ∎

---
## A356508: 2 = Π_{n≥1} (1 + x^n A)(1 + x^{n−1}/A)
**Conjecture.** a(n) ≡ 2 (mod 4) iff n = 2k with p(k) odd (k ≥ 1); otherwise a(n) ≡ 0 (mod 4) for n > 0.

**Theorem.** A ≡ 1 + 2(P(x²) − 1) (mod 4), where P = Σ p(n)xⁿ.

**Proof.** By the Jacobi triple product, the equation becomes Σ_{k∈Z} A^k x^{k(k+1)/2} = 2Π(1−xⁿ). The terms k and −1−k share the exponent T_k = k(k+1)/2, so

  Σ_{k≥0} x^{T_k}(A^k + A^{−k−1}) = 2Π(1 − xⁿ).

The coefficient of a(N) at x^N is −1 (from A^{−1}), a unit, so A is integral and unique.

*Step 1: A ≡ 1 (mod 2).* Suppose not, and let U = A mod 2 = 1 + V with V of order exactly r ≥ 1. The k = 0 term gives 1 + U^{−1} ≡ V + O(x^{2r}). For k ≥ 1, U^k + U^{−k−1} = U^{−k−1}(U^{2k+1} + 1) ≡ V·(unit), so x^{T_k}(…) has order greater than r. The left side therefore has nonzero x^r term mod 2, but the right side is ≡ 0 (mod 2). This is a contradiction.

*Step 2: mod 4.* Write A = 1 + 2B. For every integer j, (1 + 2B)^j ≡ 1 + 2jB (mod 4). So A^k + A^{−k−1} ≡ 2 − 2B ≡ 2(1 + B), and the equation gives (1 + B)ψ(x) ≡ Π(1 − xⁿ) (mod 2), where ψ = Σ_{k≥0} x^{T_k}. Mod 2 we have ψ = Π(1−x^{2n})²/Π(1−xⁿ) ≡ Π(1−xⁿ)³. Hence 1 + B ≡ Π(1−xⁿ)^{−2} ≡ Π(1−x^{2n})^{−1} = P(x²). ∎

---
## A292180: Σ_{n∈Z} (1+xⁿ)ⁿ/(1−xⁿ)ⁿ, constant term ignored
**Conjecture.** a((2n−1)²)/4 is odd.

**Theorem.** All a(n) ≡ 0 (mod 4). For n odd, a(n) ≡ 4·d(n) (mod 8), where d is the number of divisors. For n even, a(n) ≡ 0 (mod 8). In particular, a(n)/4 is odd iff n is an odd square. This gives the conjecture and its converse.

**Proof.**

*Step 1: pair the m and −m terms.* Let y = x^m, g = (1+y)/(1−y) = 1 + 2z with z = y/(1−y). Then the (−m)-th term equals (−1)^m g^{−m}, so the m and −m terms together give g^m + (−1)^m g^{−m}. Expand in (2z)^j. For j ≥ 3 every term is ≡ 0 (mod 8).

*Step 2: even m.* The j = 1 terms cancel, and j = 2 gives 4m²z² ≡ 0. So the pair is ≡ 0 (mod 8).

*Step 3: odd m.* j = 1 gives 4mz and j = 2 gives −4mz². So the pair is ≡ 4(z − z²) ≡ 4Σ_{i odd} y^i (mod 8).

*Step 4: sum.* Summing over odd m, the total is ≡ 4Σ_{m,i odd} x^{mi} (mod 8). The coefficient of x^N is 4·#{odd factorizations of N}. ∎
