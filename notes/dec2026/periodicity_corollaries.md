# Corollaries of the general shift-by-k theorem: a(n+k) ≡ a(n) (mod k)

**Theorem** (proved in `notes/dec2026/a278070.md`). Let F, G ∈ Z[[x]] with F(0) = G(0) = 1, and let P, Q be integer polynomials. Then b(n) = n!·[xⁿ]F(x)^{Q(n)}·exp(x·G(x)^{P(n)}) satisfies b(n+k) ≡ b(n) (mod k) for all n ≥ 0 and k ≥ 1.

The following OEIS conjectures, each of the form "a(n+k) − a(n) is divisible by k for all k" (with periodicity mod k as a consequence), are special cases with F = 1 and Q = 0:

| Entry | E.g.f. | G | P(n) |
|---|---|---|---|
| A000262 (sets of lists) | exp(x/(1−x)) | 1/(1−x) | 1 |
| A082579 | exp(x/(1−x)²) | (1−x)^{−2} | 1 |
| A255807 | exp(Σ k²x^k) | Σ k²x^{k−1} | 1 |
| A255819 | exp(Σ k³x^k) | Σ k³x^{k−1} | 1 |
| A294361 | exp(Σ σ(n)xⁿ) | Σ σ(n)x^{n−1} | 1 |
| A294362 | exp(Σ σ₂(n)xⁿ) | Σ σ₂(n)x^{n−1} | 1 |
| A294363 | exp(Σ d(n)xⁿ) | Σ d(n)x^{n−1} | 1 |
| A293013 | n![xⁿ]exp(x/(1−x)ⁿ) | 1/(1−x) | n |
| A361281 | n![xⁿ]exp(x(1+x)ⁿ), since a(n) = n!·Σ_k C(nk, n−k)/k! | 1+x | n |

In each case G has integer coefficients and G(0) = 1, because the first coefficient is 1, σ(1), σ₂(1) or d(1).

**A361281, further claims.** The entry also asks for a(n) ≡ 1 mod 4 and a(5n+2) ≡ 0 mod 5.
- By the theorem with k = 4, a(n) ≡ a(n mod 4) mod 4, and a(0), …, a(3) = 1, 1, 5, 37 are all ≡ 1 mod 4.
- With k = 5, a(5n+2) ≡ a(2) = 5 ≡ 0 mod 5.

**Mod-10 periodicity.** The entries that say "taken modulo 10 is periodic with period 5" follow in part: by the theorem with k = 10 the sequence mod 10 is periodic with period dividing 10. Period exactly 5 would also need a(n+5) ≡ a(n) mod 2, and that is not shown here.

**Prior art.** A000459 is proved by Kallat (2026). None of the entries above appear in the prior-art lists we checked.
