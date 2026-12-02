# Parity batch 3: A392525, A374570, A380708, A380710, A380711, A382122

Notation: c̃ = Σ_{k≥0} x^{2^k}, the unique solution of c̃ + c̃² = x over F₂ with c̃(0) = 0. In every case the exact equation is a triangular recursion whose diagonal coefficient is a unit mod p, so the mod-p solution is unique and it suffices to exhibit it. All claims were checked against the full OEIS data.

### A392525: A³ = A(x³ + 15xA³), A = x + …
**Conjectures.** a(n) is odd iff n = 2^k; a(n) ≡ 5 (mod 10) iff n = 2^k with k ≥ 1.

**Proof.**
- *Mod 2.* 15 ≡ 1, so this is the A377106 equation (proved in batch 2). Hence A ≡ c̃.
- *Mod 5.* The equation becomes A³ ≡ A(x³). The coefficient of a(n) at x^{n+2} is 3, a unit mod 5, so the mod-5 solution is unique. A = x solves it, so a(n) ≡ 0 (mod 5) for n ≥ 2.
- Combining: a(n) ≡ 5 (mod 10) iff n ≥ 2 and a(n) is odd, i.e. n = 2^k with k ≥ 1. ∎

### A374570: A² = A(A·C), where C = x + C²
**Conjecture.** For n > 1, a(n) is odd iff n = 2^k + 1.

**Proof.** Mod 2 we have C ≡ c̃, and A² ≡ A(x²) by Frobenius. Take A = x(1 + c̃). Then A·c̃ = x(c̃ + c̃²) = x², so A(A·c̃) = A(x²) ≡ A², and the equation holds. The diagonal coefficient at x^{n+1} is 2 − 1 = 1, a unit. So A ≡ x + Σ_k x^{2^k+1}. ∎

### abs-family (A380708, A380710, A380711, A382122)
Here abs(F) denotes F with each coefficient replaced by its absolute value, so abs(F) ≡ F (mod 2).

**A380710: A = 1 + xA·abs(1/A²).** Mod 2, A = 1 + x/A. With A = 1 + u this gives u² + u = x, so u = c̃. Hence a(n) is odd iff n = 2^k. ∎

**A382122: Σ_{n≥0} xⁿ abs(1/Aⁿ) = C (the Catalan g.f.).** Mod 2, A/(A − x) ≡ C. Hence A ≡ xC/(C − 1) = 1/C = 1 − xC ≡ 1 + Σ_k x^{2^k}. So a(n) is odd iff n = 2^k. ∎

**A380708: A = 1 + x·abs(1/A)²**, and **A380711: A = 1 + xA·abs(1/A³).** Mod 2, both reduce to A = 1 + x/A². With A = 1 + u this becomes u + u³ = x.

*Claim.* u = x·Φ(x²), where Φ(t) = Σ_{m fibbinary} t^m.

*Proof.* The claim is equivalent to Φ = 1 + tΦ³ = 1 + tΦ(t)Φ(t²). Let D(t) = Φ(t) + 1 + tΦ(t)Φ(t²). The digit recursion Φ(t) = Φ(t²) + tΦ(t⁴) gives D(t) = D(t²) by direct expansion. Iterating, D(t) = D(t^{2^k}) for every k, so D is constant, and D(0) = 0. ∎

Hence a(n) is odd iff n = 2m + 1 with m fibbinary, which is the conjecture for both entries.

A380711's first conjecture also follows. By Lagrange inversion, the solution of A = 1 + x/A² over Q has coefficients ±C(3n−1, n)/(3n−1). Both sequences reduce to the same mod-2 equation, so a(n) ≡ C(3n−1, n)/(3n−1) (mod 2). ∎
