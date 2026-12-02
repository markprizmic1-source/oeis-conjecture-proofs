# A323844 ("same game"): the column polynomials

**Status:** Proved.

- **Structure (all m):** T(b,m) is a polynomial in b of degree exactly ⌊m/2⌋ for m ≥ 2. Its leading coefficient is Catalan(m/2) for even m and C(m, (m−3)/2) for odd m. This is the conjecture involving A238879.
- **Kurz's eleven column formulas (m ≤ 11):** all correct.
- **The five conjectured columns m = 12, …, 16:** all correct.

Kurz listed the first eleven formulas "without proof"; the entry asks whether they are facts or conjectures. The columns m ≤ 16 are now proved by exhaustive computation.

Scripts:
- `scripts/top1000/check_a323844.py`: Python, exhaustive for m ≤ 14.
- `scripts/top1000/a323844_count.c` with `check_a323844_c.py`: C, exhaustive for m = 14, 15, 16.

## Statement

T(b,m) is the number of strings of length m over a b-letter alphabet that can be emptied by repeatedly deleting a maximal run of two or more equal symbols, with the neighbouring pieces then joining.

## 1. Polynomial structure

Deleting a run removes at least two copies of one symbol. So in a winning string every symbol that occurs, occurs at least twice, and at most j ≤ ⌊m/2⌋ distinct symbols are used.

Winning is invariant under renaming symbols. Classify strings by their set partition of positions, equivalently their restricted-growth form. Let W(m,j) be the number of winning restricted-growth strings with exactly j symbols. Then

T(b,m) = Σ_{j=1}^{⌊m/2⌋} W(m,j) · b(b−1)⋯(b−j+1)    (m ≥ 1, every b ≥ 1).

This is Kurz's remark, now with the exact form of the coefficients.

## 2. Leading coefficient, for all m

Take j = ⌊m/2⌋.

- If m = 2k, every symbol occurs exactly twice.
- If m = 2k+1, one symbol occurs three times and the others twice.

**Each symbol is deleted in one move.** A symbol with two copies obviously is. For one with three copies, deleting a run of two of them would leave the third copy alone forever, so all three are deleted together. At that moment all copies of the symbol are adjacent. So every symbol occurring between two of its copies was deleted earlier.

**Winning implies non-crossing.** If two classes crossed, as in c…d…c…d, each would have to be deleted before the other. So the classes of a winning string form a non-crossing partition.

**Non-crossing implies winning.** Every non-crossing partition with blocks of size 2 and 3 is winning: repeatedly delete a block of minimal span, whose elements are then consecutive.

**Counting.** By Kreweras' formula, the number of non-crossing partitions of [n] with b blocks and m_i blocks of size i is n!/((n−b+1)! ∏ m_i!). Hence

W(2k, k) = (2k)!/((k+1)!·k!) = Catalan(k),
W(2k+1, k) = (2k+1)!/((k+2)!·(k−1)!) = C(2k+1, k−1).

These match the conjectured leading coefficients, (2/(m+2))·C(m, m/2) and C(m, (m−3)/2). Since they are positive, the degree is exactly ⌊m/2⌋ for m ≥ 2. ∎

## 3. The columns m ≤ 16, by exhaustive computation

The computation enumerates every restricted-growth string of length m whose blocks all have size at least 2. For m = 16 there are 1,216,070,380 of them. Each is tested by a complete search over deletion sequences, memoized on canonical shorter strings.

W(m,j) for j = 1, 2, …:

| m | W(m,1), W(m,2), … |
|---|---|
| 12 | 1, 1386, 10511, 10395, 2475, 132 |
| 13 | 1, 2938, 33189, 44759, 15015, 1287 |
| 14 | 1, 6174, 103467, 185640, 85085, 12012, 429 |
| 15 | 1, 12888, 320970, 755125, 452543, 88088, 5005 |
| 16 | 1, 26734, 990556, 3013050, 2306780, 603148, 56056, 1430 |

The resulting polynomials agree with:
- all of Kurz's formulas for m = 1..11;
- the conjectured formulas for m = 12..16.

The table rows b = 2, 3, 8 of the entry are reproduced for m ≤ 12.

As a cross-check, T(2,m) = 2 + 2W(m,2) agrees with Burns–Purcell's formula 2^m − 2m·F(m−2) − (−1)^m − 1. For example, at m = 16 both give 53470.

Running times: the C program needs 0.05 s, 7 s, 50 s and 406 s for m = 13, 14, 15, 16.

The two implementations agree for every m ≤ 14:
- Python, a straightforward recursive search, used for m ≤ 14;
- C, a hashed memo, used for m = 14..16.

## Suggested edit

Replace "It is not clear whether Kurz's formulas are statements of fact … or just conjectures" and "we may also conjecture the following" with "These formulas (m ≤ 16) are correct: verified by exhaustive enumeration of the W(m,j) in T(b,m) = Σ_j W(m,j)·(b)_j." Then add the proof that the leading coefficient is A238879(m−2), via non-crossing partitions.
