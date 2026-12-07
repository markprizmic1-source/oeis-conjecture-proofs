# Four more short results: A225294, A320917, A237604, A195040

## A225294: all terms after a(1) are even

**Claim.** A(x) = Σ_{n≥0} xⁿ / Π_{k=1}^{n} (1 − k·x·A(x)) = 1 + x + 2x² + 6x³ + 22x⁴ + …. P. D. Hanna: "It appears that all terms a(n) for n>1 are even."

**Status: PROVED:** A(x) ≡ 1 + x (mod 2).

*Proof.* Every occurrence of A on the right is multiplied by x, so the equation determines the coefficients one at a time, over ℤ and equally over GF(2). So A mod 2 is the unique solution in GF(2)[[x]] of the reduced equation. Modulo 2 the factor 1 − kxA is 1 for even k and 1 − xA for odd k, so the reduced equation is

  B = Σ_{n≥0} xⁿ (1 − xB)^(−⌈n/2⌉).

Try B = 1 + x, for which 1 − xB = 1 + x + x² over GF(2). Pairing n = 2j − 1 and n = 2j (j ≥ 1), the right side becomes

  1 + Σ_{j≥1} x^(2j−1)(1 + x)·(1 + x + x²)^(−j) = 1 + ((1 + x)/x)·u/(1 − u),  with u = x²/(1 + x + x²).

Over GF(2), u/(1 − u) = x²/(1 + x), so the right side is 1 + x = B. ∎

## A320917: σ₃(p^k) is divisible by p + 1 for odd k

**Claim.** In the proofs that σ₂(n)σ₃(n)/σ(n) is an integer, the entry adds: "It appears that a stronger result is also true: sigma_3(p^k) is divisible by (p+1) if k is odd."

**Status: PROVED.** Modulo p + 1 we have p ≡ −1, so σ₃(p^k) = Σ_{i=0}^{k} p^(3i) ≡ Σ_{i=0}^{k} (−1)^i. For odd k this has an even number of terms and is 0. (G. Resta's argument in the entry reaches the same conclusion, but it assumes gcd(p + 1, p³ − 1) = 1, which fails for odd p since both are even.)

## A237604: the terms are ≡ 5 (mod 8)

**Claim.** The numbers D² + 4d with D odd, d | D and 1 < d < D. "a(n) seems to be always congruent 5 (mod 8)."

**Status: PROVED.** D is odd, so D² ≡ 1 (mod 8). d divides D, so d is odd and 4d ≡ 4 (mod 8). Hence D² + 4d ≡ 5 (mod 8).

## A195040: first differences of the columns

**Claim.** T(n, k) = k·n²/4 + (k − 4)·((−1)ⁿ − 1)/8. "It appears that the first differences of column k are the numbers that are congruent to {1, k-1} mod k, if k >= 3."

**Status: PROVED.** T(n+1, k) − T(n, k) = k(2n+1)/4 − (k−4)(−1)ⁿ/4. For n = 2m this is km + 1, and for n = 2m − 1 it is km − 1. So the differences are 1, k−1, k+1, 2k−1, 2k+1, …, which for k ≥ 3 are exactly the numbers ≡ ±1 (mod k), in increasing order.

## Verification

`scripts/dec2026b/short_results_dec8b.py` computes A225294 to x³⁰ from its equation and checks the GF(2) identity to x⁶⁰. It also checks the A320917 divisibility for 12 primes and odd k < 40, the A237604 congruence for D < 400, and the A195040 differences for 3 ≤ k < 40.
