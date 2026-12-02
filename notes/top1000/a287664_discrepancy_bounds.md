# A287664: −2 < n·r − a(n) < 1 with r = (7+√5)/6 (Kimberling's corrected conjecture)

**Bonus item.** Rank 4861, outside the top 1000.

**Prior art.** Dekking (Aug 2019) already proves this conjecture in the entry. This note is an independent re-derivation with the exact supremum and infimum.

**Status (independent re-derivation; not counted as new):** Proved. The upper bound 1 is sharp: it is the supremum and is never attained. The infimum is −1.0786893…, so the lower bound −2 has room to spare.

Script: `scripts/top1000/check_a287664.py`. It uses `scripts/top1000/morphic_discrepancy.py`.

## Set-up

a(n) is the position of the n-th 0 in A287663 = δ(F), where:
- F is the Fibonacci word, the fixed point of φ: 0 → 01, 1 → 0;
- δ is the decoration 0 → 1, 1 → 000.

Put D(w) = |w|/r − |w|₀, and E(c) = D(δ(c)) for each letter c. Then E(φ(u)) = λ·E(u) with λ = (1−√5)/2, which is checked exactly in the script.

If P is the prefix of δ(F) ending at the n-th 0, then n·r − a(n) = −r·D(P).

Let Mn_k(c) be the minimum of D over the prefixes of δ(φ^k(c)) that end in 0. It obeys the recursion

Mn_k(c) = min_j [ λ^(k−1)·E(c₁⋯c_{j−1}) + Mn_{k−1}(c_j) ].

## Upper bound (exact)

**Lemma.** For k ≥ 3:

- Mn_k(0) = −(1 − λ^(2⌊k/2⌋))/r;
- Mn_k(1) = −(1 − λ^(2⌊(k−1)/2⌋))/r.

*Proof.* The cases k = 3..8 are checked exactly. For the step, note first that Mn_{k+1}(1) = Mn_k(0), since φ(1) = 0. For Mn_{k+1}(0), compare the two options Mn_k(0) and λ^k·E(0) + Mn_k(1).

- **k even:** the second option exceeds the first by λ^k·(E(0) + (λ⁻² − 1)/r) > 0. So the minimum is Mn_k(0), which equals the claimed formula at k+1.
- **k odd:** the second option equals the claimed formula exactly, because λ² = λ + 1, and it is the smaller of the two. ∎

Hence n·r − a(n) ≤ 1 − λ^(2⌊k/2⌋) < 1 on every prefix of δ(φ^k(0)), and the supremum is exactly 1.

For n ≤ 2.5·10⁶ the observed maximum is 0.99999946.

## Lower bound

The rigorous enclosure (exact recursion to level 300, plus the tail bound) gives n·r − a(n) ≥ −1.07868932583 > −2. ∎
