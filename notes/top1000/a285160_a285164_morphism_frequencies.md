# A285160, A285161, A285163, A285164: a(n)/n → 2

**Bonus items.** Ranks 1258–1261 in the December 2026 ranking, so outside the top 1000.

**Sequences.** Let σ be the morphism 0 → 10, 1 → 0011. Its two limiting words are A285159 (the 0-word) and A285162 (the 1-word).
- A285160 and A285161 list the positions of 0 and of 1 in A285159.
- A285163 and A285164 list the positions of 0 and of 1 in A285162.

**Conjecture (in each entry).** a(n)/n → 2.

**Status.** Proved below for all four.

## Proof

1. **The limiting words are fixed points of σ².** σ(0) starts with 1 and σ(1) starts with 0, so σ² maps 0… to 0… and 1… to 1…. The 0-limiting word is the fixed point of σ² beginning with 0, and the 1-limiting word is the fixed point beginning with 1. The entries' own descriptions confirm this: iterate an even number of times for one word and an odd number for the other.

2. **σ is primitive.** Its incidence matrix (column j counts the letters of σ(j)) is M = [[1, 2], [1, 2]]. All entries are positive, so σ and σ² are primitive. M has eigenvalues 3 and 0, and the right Perron–Frobenius eigenvector is (1, 1).

3. **Letter frequencies.** In any fixed point of a primitive substitution every letter has a frequency, equal to the normalized PF eigenvector. This holds whether or not the substitution has constant length (Allouche–Shallit, *Automatic Sequences*, §8.4; Queffélec, *Substitution Dynamical Systems*, Ch. 5). Here both letters have frequency 1/2 in both limiting words.

4. **Positions.** If p_n is the position of the n-th occurrence of a letter of frequency 1/2, then n/p_n → 1/2. Hence a(n)/n → 2 in all four sequences. ∎

## Related entries (not counted as new)

The nine conjectures for the Thue–Morse transforms are A285959, A285965, A285971, A285973, A285979, A286054, A286056, A286065 and A286338. Their limits 4, 5, 3, 4, 5, 4, 4, 3, 3 follow the same way.
- The Thue–Morse word t is overlap-free, so two occurrences of a factor w can never overlap. Two overlapping occurrences would produce a word of period p = shift and length ≥ 2p + 1, which contains an overlap axaxa.
- Therefore StringReplace replaces every occurrence of w.
- The density of letter c in the transformed word is then (1/2 − |w|_c μ(w) + [x = c]μ(w)) / (1 − (|w| − 1)μ(w)). The factor frequencies μ come from the k-block presentation: μ(01) = μ(10) = 1/3, μ(00) = μ(11) = μ(010) = μ(101) = μ(0110) = 1/6, μ(1101) = 1/12.

Each of these nine is the complement of an entry that already has a formal proof in OMA (A285958, A285964, A285970, A285974, A285980, A286053, A286057, A286066, A286337). So they are recorded here only as corollaries.

**Name error in A285971.** The name reads "Positions of 0 in A285969", but the data, the Mathematica program and the conjectured limit 3 all concern the positions of **1**. The complement A285970 is the positions of 0, with limit 3/2.

## Check

`scripts/top1000/check_a285160_family.py` checks the following for all thirteen entries:
- It computes the PF eigenvectors exactly, including the Thue–Morse factor frequencies from the k-block substitutions.
- It confirms which letter's positions each OEIS data list actually contains.
- It compares the exact limits with the conjectured ones.
- It checks the empirical ratio on a prefix of length 2^20 or more.

## Suggested OEIS edits

- **A285160, A285161, A285163, A285164:** replace "Conjecture: a(n)/n -> 2" with "a(n)/n -> 2, because the morphism 0->10, 1->0011 is primitive with incidence matrix [[1,2],[1,2]], whose Perron–Frobenius eigenvector (1,1) gives both letters frequency 1/2."
- **A285971:** correct the name to "Positions of 1 in A285969; complement of A285970."
