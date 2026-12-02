# A003185 (and A063164) — R. J. Mathar's conjecture a(n+1) − a(n) = A063164(n+2)

**Status:** proved. open-math-agents has a Lean statement for this conjecture (`statements/oeis-a003185.lean`), with partial sub-goal proofs (R1.H2, R1.H3, R2.H3) but no complete proof as of 2 Dec 2026. The conjecture is equivalent to C. Barker's formula A063164(m) = 8(4m − 3) for m ≥ 2. That formula follows from the standard dimension formula for cusp forms.

## Statement

A003185(n) = (4n+1)(4n+5), so A003185(n+1) − A003185(n) = 32n + 40. A063164(m) = dim S_{2m}(Γ₀(96)).

**Theorem.** dim S_{2m}(Γ₀(96)) = 32m − 24 for m ≥ 2, and = 9 for m = 1. Hence A003185(n+1) − A003185(n) = A063164(n+2) for all n ≥ 0, and Barker's g.f. x(9 + 22x + x²)/(1−x)² for A063164 is correct.

## Proof

For N = 96 = 2⁵·3:

* the index is μ = N Π_{p|N}(1 + 1/p) = 192;
* there are no elliptic points: ν₂ = 0 because 4 | N, and ν₃ = 0 because (−3/2) = −1;
* the number of cusps is ν_∞ = Σ_{d|N} φ(gcd(d, N/d)) = 8 · 2 = 16 (8 from the factor 2⁵, 2 from the factor 3).

For even weight k ≥ 4, dim S_k(Γ₀(N)) = (k−1)μ/12 + (⌊k/4⌋ − (k−1)/4)ν₂ + (⌊k/3⌋ − (k−1)/3)ν₃ − ν_∞/2 (Diamond–Shurman, Thm 3.5.1). With k = 2m this gives 16(2m−1) − 8 = 32m − 24.

For k = 2 the dimension is the genus, g = 1 + μ/12 − ν₂/4 − ν₃/3 − ν_∞/2 = 1 + 16 − 8 = 9. ∎

## Verification

`scripts/top1000/check_a003185.py` compares PARI's `mfdim([96,2m],1)` for m ≤ 40 with 32m − 24, and checks the conjecture for n < 39.

## Reference

F. Diamond and J. Shurman, *A First Course in Modular Forms*, Springer 2005, Theorems 3.1.1 and 3.5.1.
