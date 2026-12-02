# A145027: the conditional statement about A000382 (and a definition/data clash in A000382)

**Status:** Proved, as a conditional statement. The note also finds that A000382's data and its comment disagree from a(8) on. Under the comment's definition, Plouffe's recurrence is false; the correct constant is −1, not −2.

Script: `scripts/top1000/check_a145027_a000382.py`.

## The statement

A145027 is defined by a(n) = a(n−1) + a(n−2) + a(n−3) with a(1), a(2), a(3) = 2, 3, 4.

The open item is R. J. Mathar's comment (2011): *if the conjectured recurrence in A000382 is correct, then a(n) = A000382(n+2) − A000382(n+1) for n ≥ 4.*

The conjectured recurrence in A000382 is A000382(n) = A000382(n−1) + A000382(n−2) + A000382(n−3) − 2.

## Proof of the conditional

Write u(n) = A000382(n) (offset 4). Suppose the recurrence holds for n ≥ 8, which is the range implied by Plouffe's generating function. Let d(n) = u(n+2) − u(n+1).

For n ≥ 7, both u(n+2) and u(n+1) satisfy the recurrence. The constant −2 cancels in the difference, so

d(n) = d(n−1) + d(n−2) + d(n−3).

That is the recurrence of A145027. The initial values also match: d(4) = 20 − 11 = 9, d(5) = 36 − 20 = 16 and d(6) = 65 − 36 = 29, which are A145027(4), A145027(5) and A145027(6). Hence d(n) = A145027(n) for all n ≥ 4. ∎

The script checks the identity on all stored terms: n = 4..32 of A145027 against A000382 up to n = 34. The stored A000382 data satisfy the recurrence for every n from 8 to 34, and fail at n = 7, since 36 ≠ 20 + 11 + 6 − 2.

## What the hypothesis depends on: A000382's data clash with its comment

A000382 says only "Restricted permutations" (from Mendelsohn, 1961). Its comment line reads: *"The fourth column of A008305, divided by 4."*

The fourth column of A008305 is c(n) = per(I + P + P² + P³) for the n × n cyclic shift P (this column is A004306). It equals 24, 44, 80, 144, 264, 484, 888, 1632, … for n ≥ 4. The values were checked by brute force for n ≤ 16.

(The mismatch at n = 8 is also noted in the comment of OMA's Lean statement `statements/oeis-a000382.lean`. This note adds the proof of the corrected recurrence and the consequence for A145027.)

So the comment's definition gives c(n)/4 = 6, 11, 20, 36, **66, 121, 222, 408**, 750, …, whereas A000382 stores 6, 11, 20, 36, **65, 119, 218, 400**, 735, …. The two first differ at n = 8.

**Proved formula for the column.** Use the 8-state transfer matrix T, whose states are the subsets of the three targets after the current source that are already taken. For n ≥ 4, c(n) = tr(Tⁿ).

The characteristic polynomial of T is (x − 1)²(x³ − x² − x − 1)², and T⁴ − 2T³ + I = 0 holds exactly. Hence c(n) = 2c(n−1) − c(n−4) for n ≥ 8.

Now let b(n) = c(n)/4. Then b(n) = b(n−1) + b(n−2) + b(n−3) − **1** for n ≥ 7.

So **under the comment's definition, the conjectured recurrence of A000382 (with −2) is false**: it fails first at n = 8, giving 65 instead of 66. Mathar's hypothesis is then false too. The differences of the true column/4 are 9, 16, 30, 55, 101, …, not A145027.

Under the stored data, the recurrence with −2 holds for n ≥ 8 on all 31 terms. Those terms past the Handbook's were added from the conjectured g.f. itself.

## Suggested OEIS edits

- **A145027:** the conditional comment is true. It can say "(this is immediate: the constant −2 cancels in the differences)".
- **A000382 and A000496:** the comment "The fourth column of A008305, divided by 4" contradicts the data from a(8) = 65 on; the true value is 66 (see A004306). Either the comment should be removed, or an editor with access to Mendelsohn (1961) should decide whether the data are a mis-transcription of the A004306 values. If the comment's definition is intended, the conjectured recurrence is false, and the correct one is a(n) = a(n−1) + a(n−2) + a(n−3) − 1.
