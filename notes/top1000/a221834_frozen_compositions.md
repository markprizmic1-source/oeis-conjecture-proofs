# A221834: the "frozen single 1" interpretation fails at n = 8

**Bonus item.** Rank 1843 in the December 2026 ranking, so outside the top 1000.

**Sequence.** 1, 1, 2, 3, 7, 13, 27, 54, 111, 225, 456, … (offset 0). The g.f. is Σ_{k≥1} x^k (1 − x^k)^{k−1}/(1 − x)^{k−1}. The data list a(n) = [x^{n+1}] of this sum.

**Conjecture (G. L. Simay, in the entry).** a(n) is the number of compositions of n when every single instance of the part 1 is frozen, written [1]. The entry's worked example lists the 13 classes for n = 5: 5; 4,[1]; 3,2; 2,3; 3,1,1; 1,3,1; 1,1,3; 2,2,[1]; 2,1,1,1; 1,2,1,1; 1,1,2,1; 1,1,1,2; 1,1,1,1,1.

So a composition with **exactly one** part equal to 1 is counted once for each ordering of its other parts, wherever the 1 sits. Compositions with zero or at least two 1's keep their full order. The open-math-agents formal statement `statements/oeis-a221834.lean` uses the same convention: it takes the single 1 as last and asserts a(n+1) = frozenCount n in its indexing.

**Status.** **Disproved.** The interpretation agrees with the data for n ≤ 7 and fails for every n from 8 to 16. The first counterexample is n = 8, where a(8) = 111 but there are 110 frozen classes.

## Counting the frozen classes

A composition of n with exactly one part 1 is obtained from a composition c of n − 1 into parts ≥ 2, with k(c) parts, by inserting the 1 into one of k(c) + 1 slots. Freezing merges those k(c) + 1 compositions into a single class, so it loses k(c) of them. Hence

  frozen(n) = 2^{n−1} − T(n−1),  T(m) = Σ_{c ⊨ m, parts ≥ 2} k(c),  Σ_m T(m) x^m = x²(1−x)/(1−x−x²)².

| n | 1 | 2 | 3 | 4 | 5 | 6 | 7 | **8** | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| a(n) | 1 | 2 | 3 | 7 | 13 | 27 | 54 | **111** | 225 | 456 | 926 | 1877 |
| frozen(n) | 1 | 2 | 3 | 7 | 13 | 27 | 54 | **110** | 223 | 453 | 919 | 1863 |

For n = 8 the count is T(7) = 1 + 4·2 + 3·3 = 18: the compositions of 7 into parts ≥ 2 are 7; 5,2; 2,5; 4,3; 3,4; 3,2,2; 2,3,2; 2,2,3. Hence frozen(8) = 128 − 18 = 110 ≠ 111.

A different reading is also ruled out. If all *isolated* 1's are frozen, the count is even smaller and already fails at n = 6 (25 instead of 27).

## Check

`scripts/top1000/check_a221834.py` checks the following:
- It computes the g.f. coefficients and confirms they reproduce the OEIS data with the shift [x^{n+1}].
- It enumerates all compositions for n ≤ 16 and counts the frozen classes with the representative used in the Lean statement.
- It confirms agreement for n ≤ 7 and disagreement for 8 ≤ n ≤ 16.
- It checks the closed form 2^{n−1} − T(n−1).

## Suggested OEIS edit

Add to Simay's comment: "This interpretation holds only for n <= 7. With a single part 1 frozen, the number of classes is 2^(n-1) - T(n-1), where T has g.f. x^2(1-x)/(1-x-x^2)^2. This gives 110, 223, 453, … for n = 8, 9, 10, …, whereas a(8) = 111, a(9) = 225, a(10) = 456."
