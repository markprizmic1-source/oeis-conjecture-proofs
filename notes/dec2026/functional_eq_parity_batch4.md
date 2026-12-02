# Parity batch 4: A380709, A383377, A240998, A378575

As in batches 2 and 3, each exact equation is a triangular recursion with a unit diagonal, so the mod-m solution is unique and it suffices to exhibit it. Here abs(F) denotes F with each coefficient replaced by its absolute value, so abs(F) ≡ F (mod 2). All claims were checked against the OEIS data.

### A380709: A = 1 + x·abs(1/A)³
**Conjecture.** a(n) ≡ C(4n−1, n) (mod 2).

**Proof.** Mod 2 the equation is the same as A = 1 + x/A³ over Q. By Lagrange inversion, that solution has coefficients ±(1/n)C(4n−2, n−1), and C(4n−1, n) = (4n−1)·(1/n)C(4n−2, n−1). The factor 4n − 1 is odd, so the two have the same parity. ∎

### A383377: A = Σ_{n≥0} xⁿ abs(1/Aⁿ)
**Conjecture.** a(n) is even for n > 1.

**Proof.** Mod 2 the equation reads A = 1/(1 − x/A) = A/(A − x), so A − x ≡ 1 and A ≡ 1 + x. ∎

### A240998: A² = x + A(x + 2x²)
**Conjecture.** For n > 0, a(n) is odd iff n = 2^k.

**Proof.** Mod 2 the equation reads A² ≡ x + A, so A ≡ Σ_k x^{2^k}. ∎

### A378575: A = x + x·A^{∘5} (prior art: a general proof is given in a comment on A196523; this is an independent short proof)
**Conjecture.** a(n) ≡ 1 (mod 4) for n ≥ 1.

**Proof.** Take A = x/(1−x). Its k-th iterate is x/(1−kx), so x + x·A^{∘5} = x(1 − 4x)/(1 − 5x) ≡ x/(1−x) (mod 4), since 5 ≡ 1 and 4 ≡ 0 (mod 4). So x/(1−x) solves the equation mod 4. The diagonal coefficient is 1: a(n) enters A^{∘5} at x^n with coefficient 5, and the right side then multiplies by x. So the mod-4 solution is unique, and A ≡ x/(1−x) (mod 4). ∎

The same argument shows A ≡ x/(1−x) (mod m) whenever k ≡ 1 (mod m), for the "shifts left under k-th self-composition" family.

### A378576: A = x + x·A^{∘6} (prior art: see the comment on A196523)
**Conjecture.** a(n) ≡ 1 (mod 5).

**Proof.** This is the k ≡ 1 (mod m) case above with k = 6 and m = 5. The iterate formula gives x + x·A^{∘6} = x(1 − 5x)/(1 − 6x) ≡ x/(1−x) (mod 5). ∎

### A378578: A = 1 + x·A³ with all factors of 3 removed from each coefficient
**Conjecture.** a(n) ≡ C(3n, n)/(2n+1) (mod 2).

**Proof.** Removing factors of 3 does not change parity, so mod 2 the recursion is A = 1 + xA³. Its solution is the ternary-tree series, whose coefficients are C(3n, n)/(2n+1). ∎
