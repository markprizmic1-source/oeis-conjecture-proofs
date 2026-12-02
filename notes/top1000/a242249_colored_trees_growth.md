# A242249: growth constants of rooted trees with k-colored non-root nodes satisfy d(k) ~ k·e

**Bonus item.** Rank 2712, outside the top 1000.

**Status:** Kotesovec's conjecture (2014) is proved, with explicit bounds:

k·e ≤ d(k) ≤ k·e·exp(1/(2(k·e − 1))).

Script: `scripts/top1000/check_a242249.py`.

## Setting

Column k of A242249 counts rooted trees with n nodes whose non-root nodes are colored with k colors. Its g.f. is

T(x) = x·exp(k·Σ_{j≥1} T(x^j)/j).

Kotesovec showed numerically that the column grows like c(k)·d(k)^n/n^{3/2}, and conjectured that d(k) ~ k·e.

## Proof

Let ρ = ρ_k be the radius of convergence of T, so d(k) = 1/ρ. Since T has nonnegative coefficients and T(x) ≥ x, we have ρ < 1. Put

B(x) = exp(k·Σ_{j≥2} T(x^j)/j).

B is analytic for |x| < √ρ, which is larger than ρ. For 0 < x < ρ, y = k·T(x) satisfies

φ(y) = k·x·B(x), where φ(y) = y·e^{−y}.

1. **y stays below 1.** y(x) is increasing on [0, ρ), and φ increases only up to its maximum 1/e at y = 1. If y reached 1 at some x₀ < ρ, then k·x·B(x) would exceed 1/e just beyond x₀. The equation would have no real solution there, contradicting analyticity of y on [0, ρ). So y < 1 on [0, ρ), and y(ρ⁻) ≤ 1 is finite.

2. **y equals 1 at ρ.** By Pringsheim's theorem, T is singular at ρ. If y(ρ) < 1, then the derivative of y − k·x·e^y·B(x) with respect to y is 1 − y ≠ 0. The implicit function theorem would then make y analytic at ρ, a contradiction. Hence k·T(ρ) = 1, that is,

   k·ρ·e·B(ρ) = 1, so d(k) = k·e·B(ρ).

3. **Bounds on B(ρ).** B(ρ) ≥ 1 gives d(k) ≥ k·e, and so ρ ≤ 1/(k·e). Since T(z)/z is increasing, T(ρ^j) ≤ ρ^{j−1}·T(ρ) = ρ^{j−1}/k. Therefore

   log B(ρ) ≤ Σ_{j≥2} ρ^{j−1}/j ≤ ρ/(2(1−ρ)) ≤ 1/(2(k·e − 1)).

This gives the stated bounds, so d(k)/(k·e) → 1. ∎

**Remark.** Using T(ρ²) ≈ ρ² gives a sharper estimate:

d(k) = k·e + 1/(2e) + O(1/k).

The numerics support this: d(k) − k·e equals 0.2375, 0.2100, …, 0.1904 for k = 1, 2, …, 8, decreasing toward 1/(2e) = 0.1839.

## Checks

- For k = 1, …, 8, solving k·ρ·e·B(ρ) = 1 with exact tree counts (160 terms) reproduces all 8 of Kotesovec's values of d(k) to at least 12 digits.
- Each d(k) lies between the two bounds above.
