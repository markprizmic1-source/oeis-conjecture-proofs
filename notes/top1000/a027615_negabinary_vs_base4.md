# A027615: when the negabinary 1-count differs from the base-4 digit sum

**Bonus item.** Rank 3193, outside the top 1000.

**Status:** Corrected and proved.

- The conjecture as printed is false. It is never satisfiable, and n = 14 is a counterexample.
- With the evident typo fixed (2^(k+1) becomes 2^(k−1)), it is true. The proof gives an exact formula for the difference.
- The accompanying density claim ("probability 1/6") is false: the differing n have density 1.

Script: `scripts/top1000/check_a027615.py`.

## Statement

a(n) is the number of 1's in the base −2 representation of n, and A053737(n) is the base-4 digit sum. J. Song's conjecture (2018) reads:

*a(n) ≠ A053737(n) if and only if there exists even k ≥ 4 such that n mod 2^k ≥ (5·2^(k+1) + 2)/3.*

The bound (5·2^(k+1) + 2)/3 exceeds 2^k, so the printed condition never holds. The printed conjecture would therefore say that a(n) = A053737(n) for all n. That is false: a(14) = 2, while 14 = 32₄ gives A053737(14) = 5.

## Exact formula

Pair up the base −2 digits. Since (−2)^(2i) = 4^i and (−2)^(2i+1) = −2·4^i, base −2 is the same as base 4 with digit set {−2, −1, 0, 1}. These digits contain 1, 1, 0 and 1 ones respectively, i.e. weights 1, 2, 0, 1.

Convert the ordinary base-4 digits d_i ∈ {0, 1, 2, 3} from the bottom up, with carry c ∈ {0, 1}. Let t = d_i + c.

| t | new digit | carry out |
|---|---|---|
| 0 or 1 | t | 0 |
| 2 or 3 | t − 4 | 1 |
| 4 | 0 | 1 |

A final carry produces one more digit 1.

Compare each digit's weight with d_i. A carry chain is started by a digit 2 or 3, which contributes −1. Inside the chain, digits 1 and 2 contribute 0, and each digit 3 contributes −3. The chain is ended by a 0 or by the top, which contributes +1. Hence

**a(n) − A053737(n) = −3 · #{i : d_i = 3 and a carry enters position i}.**

A carry enters position i exactly when the first digit below i that is not 1 exists and is 2 or 3. So a(n) ≠ A053737(n) exactly when the base-4 expansion contains 3·1^r·x (from high to low) with r ≥ 0 and x ∈ {2, 3}.

## The corrected conjecture

Let k = 2m with m ≥ 2. Then (5·2^(k−1) + 2)/3 = (10·4^(m−1) + 2)/3. Its m-digit base-4 expansion is 3 1^(m−2) 2; for example 14 = 32₄ and 54 = 312₄.

So "n mod 4^m ≥ 31…12₄" says that d_{m−1} = 3 and that the digits below it, read downward, are lexicographically at least 1^(m−2)2. That is exactly "the first non-1 digit below position m−1 is 2 or 3".

Hence:

> a(n) ≠ A053737(n) ⟺ there is an even k ≥ 4 with n mod 2^k ≥ (5·2^(k−1) + 2)/3. ∎

## The density claim

For a single position, the condition has probability (1/4)·(1/2)·Σ_r 4^(−r) = 1/6. That is presumably where "1/6" came from. But the condition can occur at any of the L positions of an L-digit number.

The n < 4^L that avoid it avoid the factor "32" in particular. Strings avoiding "32" number O(λ^L) with λ < 4. So the set where a(n) ≠ A053737(n) has **density 1**.

The fraction of differing n below 4^L is 0.36, 0.53, 0.66 and 0.71 for L = 4, 6, 8, 9.

## Checks

The script verifies the exact formula and the corrected equivalence for n < 4^9. It also finds n = 14 as the first failure of the printed version.
