# A284366: the upper bound in Kimberling's conjecture fails (−1 < n·s − a(n) < 2, s = (−1+√21)/2)

**Bonus item.** Rank 3621, outside the top 1000. This is the companion of A284365.

**Prior art.** Amiram Eldar (Apr 2025) already notes in the entry that the upper bound 2 is false, with a smaller witness: n = 2977771, a(n) = 5334043. This note adds the exact extremes: sup 2.1165151389…, inf −0.8834848610….

**Status (known; extremes added here, not counted as new):** Disproved (the upper bound). There is a certified counterexample at n = 5409958, where n·s − a(n) = 2.0207659531… > 2. The exact supremum is 2.1165151389911…; the infimum is −0.8834848610…, so the lower bound −1 is true.

Script: `scripts/top1000/check_a284366.py`. The rigorous enclosure uses `scripts/top1000/morphic_discrepancy.py`.

## Argument

a(n) is the position of the n-th 1 in A284364, the fixed point of σ: 0 → 1, 1 → 101010, which is Pisot with λ = −0.7913.

The method is the same as for A284365. Put D(w) = |w|/s − |w|₁; then D(σ(w)) = λ·D(w), and n·s − a(n) = −s·D(P). The exact prefix-extremum recursion shows that the supremum over prefixes of σ^k(1) passes 2 at k = 12.

**Witness.** Following the extremal choices back down the recursion gives n = 5409958, a(n) = 9690790.

**Exact certificate.** n·s − a(n) > 2 is equivalent to n√21 > 2a(n) + 4 + n, and 21n² > (2a(n) + 4 + n)² holds in integer arithmetic. A descent through the exact lengths of the σ^k(c) confirms that position 9690790 holds the 5409958-th 1.

**Lower bound.** The rigorous enclosure (recursion to level 300 plus the tail bound) gives n·s − a(n) ≥ −0.88348 > −1.

Direct search up to 1.9·10⁶ terms only reaches 1.98898, which is why the conjecture looked plausible.
