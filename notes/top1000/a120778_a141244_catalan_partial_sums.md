# A120778 and A141244 — numerators of Σ C(k)/4^k

**Status:** proved. The conjectural formula a(n) = A141244(2n+2) = A141244(2n+3) (G. Martin 2014, corrected by M. F. Hasler) is true. So is A. Hernandez's observation that a(n−1) is the difference between the numerator and the denominator of (2n)!!/(2n−1)!!.

## Statement

Let C(k) be the Catalan numbers and r(n) = Σ_{k=0..n} C(k)/4^k. A120778(n) is the numerator of r(n) in lowest terms. A141244(m) is the numerator, in lowest terms, of the coefficient of x^m in (1 − √(1−x²))/(1−x).

**Theorem.**
1. r(n) = 2 − C(2n+2, n+1)/2^{2n+1}, and the numerator of r(n) is odd.
2. A141244(2n) = A141244(2n+1) = A120778(n−1) for n ≥ 1, and A141244(0) = A141244(1) = 0.
3. For n ≥ 1, (2n)!!/(2n−1)!! = 4ⁿ/C(2n,n) has numerator minus denominator equal to A120778(n−1).

## Proof

Let b_k = C(2k,k)/4^k. Since C(2k+2,k+1) = C(2k,k)·2(2k+1)/(k+1),

  b_k − b_{k+1} = b_k (1 − (2k+1)/(2k+2)) = C(k)/(2·4^k).

Summing over k = 0..n gives r(n) = 2(b_0 − b_{n+1}) = 2 − C(2n+2,n+1)/2^{2n+1}.

Write C(2n+2, n+1) = 2^v u with u odd. Here v = s₂(n+1), the binary digit sum, so 1 ≤ v ≤ 2n+1. Then

  r(n) = (2^{2n+2−v} − u)/2^{2n+1−v}.

The numerator is odd and the denominator is a power of 2, so the fraction is in lowest terms. This proves 1.

For 2, use 1 − √(1−4z) = 2Σ_k C(k) z^{k+1} with 4z = x². Then

  1 − √(1−x²) = Σ_k C(k) x^{2k+2}/(2·4^k),

and dividing by 1 − x gives the coefficient of x^m as (1/2) Σ_{2k+2 ≤ m} C(k)/4^k. So the coefficients of x^{2n} and x^{2n+1} both equal r(n−1)/2. The numerator of r(n−1) is odd, so halving changes only the denominator. Hence the numerator of r(n−1)/2 is A120778(n−1).

For 3, (2n)!! = 2ⁿn! and (2n−1)!! = (2n)!/(2ⁿn!), so the ratio is 4ⁿ/C(2n,n). With C(2n,n) = 2^v u (u odd, v = s₂(n)), its lowest form is 2^{2n−v}/u. By 1, r(n−1) = (2^{2n−v} − u)/2^{2n−1−v}, so numerator − denominator = 2^{2n−v} − u = A120778(n−1). ∎

## Verification

`scripts/top1000/check_a120778.py` checks all three statements exactly for n < 300, and the listed data of both entries.
