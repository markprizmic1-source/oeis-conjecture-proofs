# Functional-equation parity batch: A374571, A397588, A389472, A375439, A389540, A377106, A374568

Each proof reduces the defining equation mod 2 (or mod 3). The exact equation always determines A by a triangular recursion whose diagonal coefficient is a unit mod p. So the mod-p equation also has a unique solution with the given initial terms, and it suffices to exhibit that solution. Notation: c̃ = Σ_{k≥0} x^{2^k}, which is the unique solution of c̃ + c̃² = x over F₂ with c̃(0) = 0. All claims were checked against the full OEIS data.

### A374571: A(x) = A(x²) − x·A(x²)², a(0) = 1
**Conjecture.** For n > 0, a(n) is odd iff n is fibbinary.

**Proof.** Mod 2, A(x²)² ≡ A(x⁴), so A ≡ A(x²) + xA(x⁴). This gives three rules:
- a(2m) ≡ a(m);
- a(4j+1) ≡ a(j);
- a(4j+3) ≡ 0.

These are exactly the recursions for the indicator of fibbinary numbers (A003714 contains 0, and a(0) = 1). ∎

### A397588: A = x + (xA²)′
**Conjecture.** a(n) is odd iff n is a power of 2.

**Proof.** a(n) = [n = 1] + (n+1)[xⁿ]A².
- For odd n > 1, the factor n + 1 is even, so a(n) is even.
- For even n, a(n) ≡ [xⁿ]A(x²) = a(n/2). ∎

### A389472: x²(A + 1) = A(x²(1+x))
**Conjectures.** a(2n−1) ≡ 0 (mod 2) and a(3n−1) ≡ 0 (mod 3), for n > 1.

**Proof.** Put y = x²(1+x).
- *Mod 2.* For even k, (1+x)^k ≡ (1+x²)^{k/2}, so even k contribute only even powers of x. Taking odd parts gives x²·O(x) ≡ x·Σ_{k odd} a(k) x^{2k}(1+x²)^{(k−1)/2}, where O is the odd part of A. With O = xÔ(x²), this becomes Ô(t) ≡ Ô(t²(1+t)). Since t²(1+t) has order 2, iterating forces Ô ≡ Ô(0) = a(1) = 1. So O ≡ x.
- *Mod 3.* (1+x)^{3j+r} ≡ (1+x³)^j(1+x)^r. Look at the exponents ≡ 1 (mod 3). On the left they come from x²·A₂, where A₂ is the part of A in exponents ≡ 2. On the right they come only from k ≡ 2 (mod 3), through the term x^{2k}(1+x³)^{(k−2)/3}. With A₂ = x²Â(x³) this gives Â(t) ≡ Â(t²(1+t)) ≡ a(2) = 1. So A₂ ≡ x². ∎

### A375439: 3A = 3x + 3x² + 2A³ + A(x³)
**Conjecture.** a(n) is odd iff n = 3^k or 2·3^k.

**Proof.** Mod 2 the equation reads A ≡ x + x² + A(x³). ∎

### A389540: A² = A(2x − 2A)/2
**Conjecture.** a(n) is odd iff n = 2^k.

**Proof.** The right side equals Σ a(k)2^{k−1}(x − A)^k ≡ x − A (mod 2), using a(1) = 1. So A + A² ≡ x, and A ≡ c̃. ∎

### A377106: A³ = A(x³ + 9xA³), A = x + …
**Conjecture.** a(n) is odd iff n = 2^k.

**Proof.** Check that c̃ satisfies the equation mod 2.
- From c̃² = c̃ + x: c̃³ = c̃ + x + xc̃.
- Put w = x³ + xc̃³ = x³ + x² + xc̃ + x²c̃, and z = c̃ + x + xc̃.
- Then z² + z = w, so c̃(w) = z = c̃³. Here c̃(w) is the unique root of z² + z = w with no constant term.

The coefficient of a(n) at x^{n+2} is 3 (from A³) on the left and 0 on the right, so the mod-2 recursion is triangular with unit diagonal. ∎

### A374568: x = A(x − x²) − A(x + x²)²
**Conjecture.** a(n) is odd iff n = 4^k.

**Proof.** Mod 2, put z = A(x + x²). Then z + z² ≡ x, so z ≡ c̃(x). The map y ↦ y + y² is the compositional inverse of c̃, so A ≡ c̃∘c̃ = Σ_k c̃(x^{2^k}) = Σ_m (m+1)x^{2^m}. This coefficient is odd iff m is even, i.e. n = 4^k. The diagonal coefficient of the exact recursion is 1 − 2 = −1, a unit. ∎
