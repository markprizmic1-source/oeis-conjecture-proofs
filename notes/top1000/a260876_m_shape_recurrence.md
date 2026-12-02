# A260876: Hadjicostas's recurrence and closed formula for m-shape set partitions

**Sequence.** A260876 is the square array A(m, n) of m-shape set partitions (rank 870 in the December 2026 ranking). For m ≥ 1, A(m, n) counts set partitions of an mn-set whose block sizes are m times the parts of a partition of n, i.e. all block sizes are multiples of m. This matches the entry's definition and its SageMath program.

**Conjectures (P. Hadjicostas, 2019, in the entry).**
1. A(m, n) = Σ over (a_1, …, a_n) with Σ j·a_j = n of multinomial(nm; m·[1^{a_1}, 2^{a_2}, …, n^{a_n}]) / (a_1!·a_2!⋯a_n!). (Our local copy of the entry truncates this line after the description of the list; the terms are as stated, and the conjecture is that A(m, n) is their sum.)
2. A(m, n) = Σ_{k=0}^{n−1} C(mn − 1, mk)·A(m, k) for m ≥ 1, with A(m, 0) = 1.

**Status.** **Proved** (both, for every m ≥ 1). The Maple and Mathematica programs in the entry already compute the array with recurrence 2, so this also justifies them.

## Proof

**Recurrence 2.** Classify the partitions by the block B that contains the element mn.
- B has size m(n − k) for some 0 ≤ k ≤ n − 1.
- Choosing B means choosing its other m(n − k) − 1 elements from the remaining mn − 1. That can be done in C(mn − 1, m(n − k) − 1) = C(mn − 1, mk) ways.
- The remaining mk elements must be partitioned into blocks with sizes divisible by m, in A(m, k) ways.

Summing over k gives the recurrence. ∎ (For m = 0 the array is the partition numbers, and the argument does not apply, as the entry notes.)

**Formula 1.** Fix the shape: a_j blocks of size mj for each j. Assign the mn elements to an ordered list of labelled blocks in multinomial(mn; m·[1^{a_1}, …, n^{a_n}]) = (mn)!/Π_j ((mj)!)^{a_j} ways. Then forget the labels: blocks of equal size can be permuted in Π_j a_j! ways, and blocks of different sizes are already distinguished. So each shape contributes (mn)!/Π_j ((mj)!^{a_j} a_j!). Summing over the shapes, i.e. over the partitions of n, gives A(m, n). ∎

## Check

`scripts/top1000/check_a260876.py` checks the following:
- Brute-force enumeration of set partitions agrees with recurrence 2 and formula 1 for mn ≤ 10.
- Both reproduce the table in the entry (m ≤ 4, n ≤ 6).
- Recurrence 2 and formula 1 agree for m ≤ 7, n ≤ 15.

## Suggested OEIS edit

Change "Conjecture:" and "Conjecture for a recurrence:" to statements, with the one-line proofs above: condition on the block containing the largest element; count set partitions of a fixed shape. Add a link to the proof note.
