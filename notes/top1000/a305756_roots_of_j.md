# A305756: integrality of (q·(j(q) + b))^{1/f(b)}

**Sequence.** The coefficients of (q·(j(q) − 720))^{1/24}: 1, 1, 8192, 707073, −754075135, …

**Conjecture (in the entry).** Write |b| = 2^p·3^q·5^r⋯ and set

  f(0) = 24,  f(b) = 2^{max(0, min(3, p−1))}·3^{max(0, min(1, q−1))} for b ≠ 0.

Then (q·(j(q) + b))^{1/f(b)} has integer coefficients. Special cases: b = 144k gives exponent 1/24, and b = −744 gives 1/4.

**Status.** Proved below.

## Proof

Since j = E₄³/Δ and Δ = q·Π(1 − qⁿ)^{24},

  q·(j + b) = F / Π_{n≥1}(1 − qⁿ)^{24},  F = E₄³ + b·Δ ∈ 1 + qZ[[q]].

Let N = f(b) = 2^a·3^c with a ≤ 3 and c ≤ 1, so N | 24 and Π(1 − qⁿ)^{−24/N} ∈ Z[[q]]. It remains to show F^{1/N} ∈ Z[[q]]. For a prime ℓ ∤ 6 this is automatic, since 1/N ∈ Z_ℓ and binomial series with ℓ-adic exponents are ℓ-integral.

**Two congruences.**
- E₄ = 1 + 240·S with S ∈ Z[[q]], and E₄³ − 1 = 720S + 172800S² + 13824000S³. All three coefficients are divisible by 144 = 2⁴·3², so E₄³ ≡ 1 (mod 144).
- Δ has integer coefficients with τ(1) = 1.

**2-adic part.** If a ≥ 1, then a + 1 ≤ min(4, v₂(b)), so F ≡ 1 + bΔ ≡ 1 (mod 2^{a+1}). For F = 1 + 2^{a+1}X, the series F^{1/2^a} = Σ C(1/2^a, k)·2^{(a+1)k}X^k is 2-integral. Indeed C(1/2^a, k) = Π_{i<k}(1 − 2^a i)/(2^{ak} k!), so the k-th coefficient has 2-adic valuation k − v₂(k!) = s₂(k) ≥ 0. For b = 0, E₄³ ≡ 1 (mod 16) covers a = 3.

**3-adic part.** If c = 1, then 9 | b (or b = 0), so F ≡ 1 (mod 9). Then C(1/3, k)·9^k X^k has 3-adic valuation 2k − k − v₃(k!) ≥ 0, so F^{1/3} is 3-integral.

**Combining.** F^{1/N} = (F^{1/2^a})^{1/3^c} is 2-integral because 1/3^c ∈ Z₂. Likewise F^{1/N} = (F^{1/3^c})^{1/2^a} is 3-integral. Hence F^{1/N} ∈ Z[[q]]. ∎

The sequence itself is the case b = −720 = −2⁴·3²·5, where f = 24.

## Verification

`scripts/top1000/check_a305756.py` reproduces the DATA. It checks integrality of (q(j+b))^{1/f(b)} to q¹⁵ for every −800 ≤ b ≤ 800, and that E₄³ ≡ 1 (mod 144).
