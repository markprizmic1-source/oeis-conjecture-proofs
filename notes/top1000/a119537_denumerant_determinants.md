# A119537: the denumerant determinants vanish for every n ≥ 8

**Bonus item.** Rank 1677, outside the top 1000.

**Sequence.** a(n) is the determinant of the n × n matrix filled row by row with the first n² terms of A000115. A000115 lists the denumerants, with g.f. 1/((1−x)(1−x²)(1−x⁵)).

**Conjecture (R. G. Wilson v, 2006).** a(n) = 0 for n > 7.

**Status.** **Proved.**

## Proof

**The rank is at most 8.** The terms q(k) of A000115 satisfy the order-8 linear recurrence whose characteristic polynomial is (1−x)(1−x²)(1−x⁵) reversed. So every shifted sequence k ↦ q(k + s) lies in the 8-dimensional solution space of that recurrence.

Row i of the matrix is the window (q(s_i), …, q(s_i + n − 1)) with s_i = n(i−1). Restriction to a window is linear, so all rows lie in a space of dimension at most 8, and the matrix has rank at most 8.

**Conclusion.**
- For n ≥ 9 the rank bound gives a(n) = 0.
- For n = 8 the determinant is 0 by direct computation; the entry's example shows the singular matrix. ∎

## Check

`scripts/top1000/check_a119537.py` checks the following:
- A000115 against its g.f. and against the recurrence;
- a(1..12) = 1, 0, −3, −3, 0, −54, 343, 0, 0, 0, 0, 0;
- rank ≤ 8 in every case.

## Suggested OEIS edit

Replace "Conjecture: a(n>7)=0" by "a(n) = 0 for n >= 8: A000115 satisfies a linear recurrence of order 8, so the matrix has rank <= 8 (and a(8) = 0 by computation)."
