# A284365: the upper bound in Kimberling's conjecture fails (−2 < n·r − a(n) < 2, r = (9+√21)/6)

**Bonus item.** Rank 3620, outside the top 1000.

**Prior art.** Amiram Eldar (Apr 2025) already notes in the entry that the upper bound 2 is false, with a smaller witness: n = 8933313, a(n) = 20222898. This note adds the exact extremes of n·r − a(n): sup 2.1165151389…, inf −1.4110100926….

**Status (known; extremes added here, not counted as new):** Disproved (the upper bound). There is a certified counterexample at n = 16229874, where n·r − a(n) = 2.0207659531… > 2. The exact supremum is 2.1165151389898… The lower bound −2 is true: the infimum is −1.4110100926…

Script: `scripts/top1000/check_a284365.py`. The general recursion is in `scripts/top1000/morphic_discrepancy.py`.

## Set-up

a(n) is the position of the n-th 0 in A284364, the fixed point x of σ: 0 → 1, 1 → 101010. The incidence matrix has eigenvalues (3 ± √21)/2, so σ is Pisot with conjugate eigenvalue λ = −0.7913.

Put D(w) = |w|/r − |w|₀ with r = (9+√21)/6. Then:

- D(σ(w)) = λ·D(w);
- n·r − a(n) = −r·D(P), where P is the prefix of x ending at the n-th 0.

## The extremal values

The minimum Mn_k(1) of D over the prefixes of σ^k(1) that end in 0 obeys the exact recursion

Mn_k(c) = min_j [ λ^(k−1)·D(c₁⋯c_{j−1}) + Mn_{k−1}(c_j) ],  where σ(c) = c₁⋯c_m.

These are prefixes of x itself, because σ(1) begins with 1.

The resulting supremum of n·r − a(n) over the prefix σ^k(1) grows with k:

| k | 10 | 13 | 15 | 20 | 60 | 120 |
|---|---|---|---|---|---|---|
| sup | 1.9128 | 2.0208 | 2.0566 | 2.0969 | 2.1165134 | 2.1165151389898 |

It first exceeds 2 at k = 13, inside a prefix of length about 3·10⁷. That is well beyond the 2·10⁶ terms a direct search would reach.

## Certified counterexample

Following the minimizing choices back down the recursion gives

n = 16229874, a(n) = 36740580.

**Exact certificate.** n·r − a(n) > 2 is equivalent to n√21 > 6a(n) + 12 − 9n. The right-hand side is positive, and 21n² > (6a(n) + 12 − 9n)² holds in exact integer arithmetic.

**Independent check.** Descending through the exact lengths of the σ^k(c) confirms that position 36740580 of x holds a 0, and that it is the 16229874-th 0.

## The lower bound

The rigorous enclosure (exact recursion to level 300, plus a tail bound of order |λ|³⁰⁰) gives inf (n·r − a(n)) ≥ −1.41101 > −2. So the lower half of the conjecture is true.

## Suggested edit

Replace the conjecture by: "−1.4111 < n·r − a(n) < 2.1166 for n ≥ 1. The upper bound 2 fails, first at n = 16229874, where a(n) = 36740580."
