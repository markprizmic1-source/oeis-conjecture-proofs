# A019952: Valianatos's product equals tan(π/5), not tan(3π/10)

**Sequence.** A019952 is the decimal expansion of tan(54°) = tan(3π/10) = √(25 + 10√5)/5 = 1.37638… (rank 247 in the December 2026 ranking).

**Conjecture (D. Valianatos, 2020, in the entry).** (2/3)·(8/7)·(12/13)·(18/17)·(22/23)·(32/33)·⋯ = tan(3π/10). Here a_n/b_n has a_n even, |a_n − b_n| = 1 and a_n + b_n = 5, 15, 25, 35, …

**Status.** **False as stated**, and corrected below. With a_n + b_n = 10n + 5 (n ≥ 0) the product equals **tan(π/5) = 1/A019952 ≈ 0.72654**. Equivalently, Π b_n/a_n = tan(3π/10). The displayed list also omits the factor 28/27 (a_n + b_n = 55), which looks like a typo. Even with that factor left out the product stays below 1, so it cannot equal tan(3π/10) > 1.

## Proof

**The factors.** For s = 10n + 5 the two halves are 5n + 2 and 5n + 3. The even one is 5n + 2 when n is even and 5n + 3 when n is odd.

**Pairing.** Group the terms n = 2m and n = 2m + 1:

  (10m+2)/(10m+3) · (10m+8)/(10m+7) = (m + 1/5)(m + 4/5) / ((m + 3/10)(m + 7/10)).

Each paired factor is less than 1, since (10m+2)(10m+8) = 100m² + 100m + 16 < 100m² + 100m + 21. The unpaired factors tend to 1. So the ordered product converges to the paired product.

**Evaluation.** The numerator parameters sum to 1, and so do the denominator parameters. Hence the standard evaluation Π_{m≥0} (m+a)(m+b)/((m+c)(m+d)) = Γ(c)Γ(d)/(Γ(a)Γ(b)) applies. With the reflection formula, the product is

  Γ(3/10)Γ(7/10)/(Γ(1/5)Γ(4/5)) = sin(π/5)/sin(3π/10) = tan(π/5) = √(5 − 2√5). ∎

## Check

`scripts/top1000/check_a019952.py` checks the following:
- The paired product equals the Γ expression and tan(π/5) to 35 digits.
- Every paired factor is below 1.

The partial products of the ordered product are 0.6667, 0.7619, 0.7033, 0.7447, 0.7123, 0.7387, 0.7163, …, reaching 0.7265426 after 2·10⁶ factors.

## Suggested OEIS edit

Replace Valianatos's conjecture with: "Product_{n>=0} b_n/a_n = A019952, where a_n + b_n = 10n+5, |a_n - b_n| = 1 and a_n is even; i.e., (3/2)*(7/8)*(13/12)*(17/18)*(23/22)*(27/28)*... = tan(3*Pi/10). The product of the reciprocals, (2/3)*(8/7)*(12/13)*(18/17)*(22/23)*(28/27)*..., equals tan(Pi/5) = 1/A019952, by Gamma(3/10)Gamma(7/10)/(Gamma(1/5)Gamma(4/5))."
