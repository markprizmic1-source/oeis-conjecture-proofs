# Six more Hanna congruence conjectures: A396102, A389536, A389537, A389542, A372527, A265942

**The pattern.** Reduce mod 2, where the Frobenius identity A(x)² = A(x²) holds. Then lift once to mod 4 by writing A = (solution mod 2) + 2B. The equation for B mod 2 ends up as an Artin–Schreier equation, B² + B = (something), whose solutions have a simple closed form. Uniqueness comes in each case from the defining recursion, so the solution mod 2 (or mod 3) is unique.

## A396102: a(n) ≡ 1 mod 3
**Equation.** A(A(A(x))) = (1 + x)·A(A(x)).

**Uniqueness.** [xⁿ]A^{∘3} = 3a(n) + (earlier terms), and \[xⁿ](1 + x)A^{∘2} = 2a(n) + (earlier terms). So a(n) is determined, over Z and over Z/3.

**Proof.** Take f = x/(1−x). Then f^{∘k} = x/(1 − kx), so f^{∘3} ≡ x mod 3. On the other side, (1 + x)·f^{∘2} = (1 + x)·x/(1 − 2x) ≡ (1 + x)·x/(1 + x) = x mod 3. So A ≡ x/(1−x) mod 3. ∎ (Checked against 23 terms.)

## A389536: for n > 1, a(n) ≡ 2 mod 4 iff n = 2^k + 1, and otherwise 4 | a(n)
**Equation.** x·A(x) = A(x² + 2x³).

**Proof.** The coefficient a(n) is determined by [x^{n+1}]A(x² + 2x³), which involves only a(k) with 2k ≤ n+1. Mod 2 the equation reads xA ≡ A(x²) = A², so A ≡ x.

Write A = x + 2B. The exact equation becomes x·B = x³ + B(x² + 2x³), so B is integral. Mod 2 this reads B² + x·B + x³ ≡ 0. Put B = x·D; then D² + D = x, so D = Σ_k x^{2^k} and B = Σ_k x^{2^k + 1}. ∎ (Checked against 34 terms.)

## A389542: for n > 1, a(n) ≡ 2 mod 4 iff n = 2^k + 1, and otherwise 4 | a(n)
**Equation.** A(A² − x²) = 4A³.

**Proof.** Write A = x + 2B and E = x·B + B², so that A² − x² = 4E. Dividing the equation by 4 gives the exact identity

  E + Σ_{k≥2} a(k)·4^{k−1}·E^k = A³.

At x^{n+1} this reads b(n) + (earlier terms), so B is integral and unique. Mod 2 the identity becomes x·B + B² ≡ x³, the same equation as for A389536. So B ≡ Σ_k x^{2^k + 1}. ∎ (Checked against 22 terms.)

## A372527: a(2^k + 1) ≡ 2 mod 4, and otherwise 4 | a(n) for n > 1
**Equation.** A(A²) = x·A/(1 − 2A).

**Uniqueness.** At x^{n+1}, the left side contributes 2a(n) and the right side contributes a(n). So a(n) is determined by earlier terms, and the solution is unique and integral.

**Proof.** Mod 2 the equation reads A(A(x²)) ≡ x·A, so A ≡ x. Write A = x + 2B. Mod 4:
- the left side is A(x² + 4(…)) ≡ A(x²) = x² + 2B(x²);
- the right side is x·A + 2x·A² ≡ x² + 2x·B + 2x³.

So B(x²) ≡ x·B + x³, i.e. B² + x·B + x³ ≡ 0 mod 2, giving B ≡ Σ_k x^{2^k + 1}. ∎ (Checked against 25 terms.)

## A389537: for n > 2, a(n) ≡ 2 mod 4 iff n = 3·2^k, and otherwise 4 | a(n)
**Equation.** A(A − x) = A².

**Uniqueness.** At x^{n+1}, a(n+1) = 2a(n) + (earlier terms). So the solution is unique and integral.

**Proof.** Mod 2 the equation reads A(A − x) ≡ A(x²). Since A is compositionally invertible, A − x ≡ x², so A ≡ x + x². Write A = x + x² + 2B. Expanding both sides mod 4 gives

  B + B(x² + 2B) ≡ x³ mod 2,

that is, B + B² ≡ x³. So B = Σ_k x^{3·2^k}. ∎ (Checked against 30 terms.)

## A265942: a(n) ≡ 2 mod 4 for n > 2
**Equation.** x = Σ_{n≥1} xⁿ·A(−n·x).

**Recursion.** Comparing coefficients gives

  a(m) = (−1)^{m+1} Σ_{k=0}^{m−1} a(k)·(−1)^k·(m+1−k)^k.

**Proof, by strong induction.** Suppose a(0) = a(1) = a(2) = 1 and a(k) ≡ 2 mod 4 for 3 ≤ k < m. Let S be the sum. The terms with k ≥ 3 contribute 2 for each k ≡ m mod 2 in [3, m−1], and 0 otherwise. So

  S ≡ (m−1)(m−2) + 2·#{k ∈ [3, m−1] : k ≡ m mod 2} mod 4.

Checking the four residues of m mod 4 gives S ≡ 2 in every case. Hence a(m) ≡ ±2 ≡ 2 mod 4. ∎ (Checked against 20 terms.)
