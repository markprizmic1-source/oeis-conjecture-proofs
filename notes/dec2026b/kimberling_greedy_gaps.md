# Kimberling's greedy sets for two affine maps: ten gap conjectures

Clark Kimberling's guide in A325417 lists sets S defined greedily by two maps f and g: a(n) is the least number, larger than the previous terms, that is not f(a(m)) or g(a(m)) for any m < n. So S is the unique set with

n ∈ S ⟺ n ∉ f(S) ∪ g(S).

The guide gives the sets, their complements and the two difference sequences. Each difference sequence carries a conjecture "every term is in {1, …, D}". This note proves ten of them. Earlier we did the pairs (2x, 3x) and (3x, 4x) (A325498, A325499, A325524, A325525), which open-math-agents had already proved; see [kimberling_2x3x_3x4x.md](kimberling_2x3x_3x4x.md).

## Parentless numbers

Call n *parentless* if n ≠ f(s) and n ≠ g(s) for every positive integer s. A parentless number is never excluded, so it lies in S. For the maps used here, being parentless depends only on n mod 6:

- n = 2s + c has a solution exactly when n ≡ c (mod 2);
- n = 3s + d has a solution exactly when n ≡ d (mod 3);
- n = ⌊3s/2⌋ has a solution exactly when n ≢ 2 (mod 3), since s = 2k gives 3k and s = 2k + 1 gives 3k + 1.

So if the parentless residues mod 6 are never more than D apart, every gap of S is at most D.

| Maps | Difference sequence | Parentless n | Largest gap between them | Conjecture |
|---|---|---|---|---|
| 2x, 3x+1 | A325444 | 3, 5 (mod 6) | 4 | {1,2,3,4} ✓ |
| 2x+1, 3x+1 | A325496 | 0, 2 (mod 6) | 4 | {1,2,3,4} ✓ |
| ⌊3x/2⌋, 2x | A325518 | 5 (mod 6) | 6 | {1,…,6} ✓ |
| ⌊3x/2⌋, 2x+1 | A325520 | 2 (mod 6) | 6 | {1,…,6} ✓ |
| ⌊3x/2⌋, 3x | A325522 | 2 (mod 3) | 3 | {1,2,3} ✓ |
| 2x, 3x−1 | A325526 | 1, 3 (mod 6) | 4 | {1,2,3,4} ✓ |
| 2x, 3x−2 | A325528 | 3, 5 (mod 6) | 4 | {1,2,3,4} ✓ |
| 2x−1, 3x−1 | A325530 | 0, 4 (mod 6) | 4 | {1,2,3,4} ✓ |
| 2x+1, 3x+2 | A325541 | 0, 4 (mod 6) | 4 | {1,2,3,4} ✓ |

The first terms of each sequence (1, and the numbers before the first parentless one) are checked directly. **Status: PROVED** for these nine.

## A325542: the complement for (2x+1, 3x+2)

The conjecture is that every gap of the complement A325540 is at most 7. By the table, S contains every s ≡ 0 or 4 (mod 6), so the complement contains 2s + 1 and 3s + 2 for all such s ≥ 4. These are the residues

- 2s + 1 ≡ 1 or 9 (mod 12), and
- 3s + 2 ≡ 2 or 14 (mod 18).

Modulo 36 they are 1, 2, 9, 13, 14, 20, 21, 25, 32, 33, with gaps 1, 7, 4, 1, 6, 1, 4, 7, 1, 4. So every gap of the complement is at most 7 once n ≥ 50, and the earlier terms are checked directly. **Status: PROVED.**

## Not settled here

The other complement conjectures need more than these parentless residues: A325445, A325495, A325497, A325519, A325523, A325527, A325529, A325531 and A325533. So do the member conjectures A325494 and A325532, whose bound is 3 while the parentless residues give 4. We also derived forced membership residue classes modulo 2⁸·3⁵. They gave the same bounds, because S itself is not periodic. A proof would need finer local structure.

## A misprint in the guide

In the guide in A325417, the row "3x, 4x | A325431 | A325432 | A325525 | A325526" should list the difference sequences A325524 and A325525. A325526 is the difference sequence for (2x, 3x−1), as the row below it says.

## Verification

`scripts/dec2026b/kimberling_greedy_gaps.py` builds every set greedily up to 200000 and compares it with the listed terms. It also checks the parentless residues, recomputes the A325542 residues, and confirms each bound on the whole computed range.
