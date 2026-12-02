# Six more: A372577, A377100, A397349 (mod 3), A245658 (parity), A369083, A261594

## A372577: a(6n−3) ≡ 3 mod 4, and a(n) ≡ 1 mod 4 otherwise
**Equation.** A(x)² = A(A(x·A + x·A²)), with A = x + …

**Uniqueness over any ring.** At x^{n+1}, the left side contributes 2a(n) and the right side contributes a(n), through x·A inside g. So a(n) is determined by earlier terms.

**Proof.** The candidate is A* = x/(1−x) + 2x³/(1 − x⁶). It is rational, so both sides of the equation are rational functions, and their difference has an explicit numerator. That numerator (degree 1037) is ≡ 0 mod 4, and every denominator has constant term 1. This is an exact check: `scripts/dec2026/check_A372577_A377100.py`. As a negative control, dropping the 2x³/(1 − x⁶) term makes the check fail. Hence A ≡ A* mod 4, which is the stated pattern. ∎ (Checked against 27 terms.)

## A377100: a(n) ≡ 1 mod 3 for n ≥ 1 (previously verified for 2305 terms)
**Equation.** A = A(x³)/A(x²) + A².

**Uniqueness.** On the right, a(n) can only enter through A(x³)/A(x²), which involves a(k) with 2k − 1 ≤ n, or through A², which involves a(k) with k ≤ n−1. So a(n) is determined by earlier terms.

**Proof.** Take f = x/(1−x). Then f(x³)/f(x²) = x(1 − x²)/(1 − x³). Mod 3, 1 − x³ = (1 − x)³, so this is x(1 + x)/(1 − x)². Adding f² = x²/(1 − x)² gives (x + 2x²)/(1 − x)² ≡ x(1 − x)/(1 − x)² = f. The same identity is checked exactly by the script. ∎

## A397349: a(n) ≡ [1, 2] repeating mod 3 (the parity conjecture is not covered)
**Equation.** Σ a(n)xⁿ/n = log T, where T = 1 + x + 3G and G = Σ_{k≥2} k·a(k)/(3k² − 1)·x^k.

**Proof, by induction on n, working 3-adically.** We have

  a(n) = n[xⁿ]log(1 + x) + n[xⁿ] Σ_j (−1)^{j+1} (3G/(1 + x))^j / j.

- The first term is (−1)^{n+1}.
- For j ≥ 2, the factor 3^j/j lies in 3Z₍₃₎, and these terms involve only a(k) with k < n.
- The j = 1 term contains 3n·G_n = 3n²·a(n)/(3n² − 1), plus earlier terms that lie in 3Z₍₃₎.

Solving for a(n) gives a(n)·(−1/(3n² − 1)) ≡ (−1)^{n+1} mod 3, so a(n) ≡ (−1)^{n+1} mod 3. The same calculation shows that each a(n) is 3-adically integral. ∎ (Checked against 16 terms.)

## A245658: a(n) is odd iff n = (4^k − 1)/3
**Definition.** A245658 is the cube root of the g.f. F of A247031, where 1 = Σ c(n)xⁿ·[Σ_k C(n+1, k)³(−x)^k]³.

**Proof.** Mod 2, C(n+1, k)³ ≡ C(n+1, k), so the inner sum is (1 + x)^{n+1}. Hence F(x(1 + x)³) ≡ (1 + x)^{−3}. Taking cube roots (3 is a 2-adic unit) gives G(y) ≡ 1/(1 + x), where y = x(1 + x)³.

The candidate s = Σ_k y^{(4^k−1)/3} is the unique solution of s = 1 + y·s⁴ over F₂, since y·s(y⁴) = y·s⁴. The series 1/(1 + x) satisfies the same equation: 1 + x(1 + x)³/(1 + x)⁴ = 1 + x/(1 + x) = 1/(1 + x) in characteristic 2. So G ≡ s mod 2. ∎ (Checked against 15 terms.)

## A369083: a(n) ≡ C(4n+3, n) mod 2
**Equation.** A = 1 + x(5A² − A(−x)²)/4.

**Proof.** Write A = E + xO, with E and O even. Then A² − A(−x)² = 4x·E·O, so the equation becomes the exact identity A = 1 + x·A² + x²·E·O. Over F₂, write A = U² + x·V². The identity then splits into U = 1 + x·U·V and V = U² + x·V². These two equations determine U and V uniquely.

Let B = 1 + x·B⁴. Then B³ = B² + x·B⁶, so (U, V) = (B, B³) satisfies both equations. Therefore A ≡ B³ mod 2.

The exact identity Σ C(4n+3, n)xⁿ = B⁴/(4 − 3B) (Lagrange inversion; also checked numerically) gives Σ C(4n+3, n)xⁿ ≡ B⁴/B = B³ mod 2. ∎ (Checked against 28 terms.)

## A261594: a(k) ≡ 1 mod 3 iff k ∈ 9·A005836 + {0, 1, 3, 4}, and otherwise ≡ 0
**Definition.** A = √(Σ_k 2^{k(k−1)}·x^k/(1 − x)^{k+1}).

**Proof.** Since k(k−1) is even, 2^{k(k−1)} ≡ 1 mod 3. So the series under the root is ≡ Σ_k x^k/(1 − x)^{k+1} = 1/(1 − 2x) ≡ 1/(1 + x) mod 3. Square roots of series with constant term 1 respect congruences mod 3, because C(1/2, k) is 3-integral. So A ≡ (1 + x)^{−1/2} mod 3.

As in the A338632 note, −1/2 has every 3-adic digit equal to 1, so (1 + x)^{−1/2} ≡ Σ_{m∈T} x^m mod 3, where T is the set of numbers with base-3 digits in {0, 1}. That set is exactly 9·T + {0, 1, 3, 4}. ∎ (Checked against 15 terms.)
