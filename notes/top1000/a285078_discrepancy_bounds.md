# A285078: −1 + √2 < n·r − a(n) < √2 with r = 1 + √2 — true for n ≥ 2, equality at n = 1

**Bonus item.** Rank 4548, outside the top 1000.

**Prior art.** Dekking (Sep 2017) already notes in the entry that the conjecture can be proved for n ≥ 2, via A285073 and A285075. This note independently confirms that, including the equality at n = 1.

**Status (independent re-derivation; not counted as new):** Corrected and proved.

- The conjecture as stated ("for n ≥ 1") fails at n = 1 by equality: a(1) = 1, so 1·r − a(1) = √2.
- For every n ≥ 2 both strict inequalities hold.
- Both bounds are sharp. The supremum √2 is attained only at n = 1. The infimum √2 − 1 is never attained.

Script: `scripts/top1000/check_a285078.py`.

## Set-up

A285076 is the "1-limiting word" of ψ: 0 → 10, 1 → 010. It is the fixed point starting with 1 of

ψ²: 0 → 01010, 1 → 1001010.

This was checked against the data. a(n) is the position of the n-th 1.

Put D(w) = |w|/r − |w|₁. Then D(ψ²(w)) = λ·D(w) with λ = 3 − 2√2 > 0, and n·r − a(n) = −r·D(P) for the prefix P ending at the n-th 1.

## Exact extrema

Let Mx_k(c) and Mn_k(c) be the maximum and minimum of D over the prefixes of ψ^(2k)(c) that end in 1. For k ≥ 1:

| | c = 0 | c = 1 |
|---|---|---|
| Mx_k(c) | −λ | −λ − λ^k |
| Mn_k(c) | √2 − 2 + √2·λ^k | √2 − 2 |

These are verified exactly for k ≤ 8. The induction step is verified symbolically: in the recursion every option is linear in L = λ^k with 0 < L ≤ λ, so it suffices to compare the options at the two endpoints.

## Consequences

Every prefix of the fixed point is a prefix of ψ^(2k)(1) for some k. Therefore:

- **Upper side.** max (n·r − a(n)) = −r(√2 − 2) = √2. It is attained exactly when n·r − a(n) = √2, which forces n = 1 because √2 is irrational. So n·r − a(n) < √2 for all n ≥ 2.
- **Lower side.** n·r − a(n) ≥ r(λ + λ^k) = (√2 − 1)(1 + λ^(k−1)) > √2 − 1, so the infimum √2 − 1 is never attained.

Brute force for n ≤ 3.9·10⁶ gives the range 0.41421387 to 1.41421356, the maximum occurring at n = 1.

## Suggested edit

Replace "for n ≥ 1" by "for n ≥ 2", and add that equality holds at n = 1 for the upper bound. The same equality occurs in A285075's companion sequence. The entry already notes that A285078 "appears to differ from A285075 only at a(1)".
