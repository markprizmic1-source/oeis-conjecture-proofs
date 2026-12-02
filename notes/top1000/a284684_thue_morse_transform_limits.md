# Kimberling's limit conjectures for letter positions in {u→v}-transforms of the Thue–Morse word: 32 proved, 1 corrected

**Bonus item.** These are unranked companion entries.

**Status:** independent re-derivation; not counted as new. All 33 items here (A284684, A284685, A284790, A284791, A284933, A284934, A285091, A285092, A285958, A285964, A285970, A285974, A285976, A285980, A286045, A286053, A286057, A286066, A286337, A286340, A286341, A286401, A286402, A286420, A286421, A286485, A286486, A286488, A286489, A286491, A286492, A286494, A286495) already have complete Lean proofs or disproofs in the Open Math Agents repository.

**Prior art (Open Math Agents).** The Open Math Agents repository (github.com/open-math-agents; snapshot of 2 Dec 2026, 08:48 UTC, before this run started) contains complete Lean proofs or disproofs for A284684, A284685, A284790, A284791, A284933, A284934, A285091, A285092, A285958, A285964, A285970, A285974, A285976, A285980, A286045, A286053, A286057, A286066, A286337, A286340, A286341, A286401, A286402, A286420, A286421, A286485, A286486, A286488, A286489, A286491, A286492, A286494, A286495, in `proofs/oeis-aNNNNNN.lean` (`OMA.solution` or `OMA.disproof`). Those proofs predate this run. I missed them in my first prior-art check, which searched the proof filenames case-sensitively. The arguments and computations below are independent and agree with them.


**Method credit.** The argument is Michel Dekking's. He proved A284626 this way in 2017 (see the comment there), and noted in A285977 that the same works for that entry.

This note carries out the computation for every remaining entry of the family whose own entry, or base word, contains no proof. Entries with a proof or a "can be proved" remark were skipped: A284623, A284626, A285962, A285968 and A285977.

Script: `scripts/top1000/tm_transform_limits.py`. Results are in `tm_limits.json`.

## Argument

Let x = A010060 be the Thue–Morse word. Let y be its {u→v}-transform, i.e. every occurrence of u in x is replaced by v. Let a(n) be the position of the n-th letter t in y.

**1. Occurrences of u in x never overlap.** For the words u used here, two overlapping occurrences would create a factor of the form axaxa, which the overlap-free word x does not contain. Words such as 0011 have no border at all, so they cannot overlap anyway. The script also checks this on 2^20 letters, and regenerates the base word and the positions against the OEIS data.

**2. Exact frequency of u.** The frequency μ_u of occurrences of u in x exists and is rational. It is the u-component of the normalized Perron eigenvector, for eigenvalue 2, of the |u|-block substitution of 0→01, 1→10 (Queffélec, *Substitution Dynamical Systems*, Ch. 5). The block substitution is primitive, which the script checks.

**3. Counting.** Count letters in a prefix of x and in its image. Since both letters of x have frequency 1/2, this gives

  freq_t(y) = (1/2 − μ_u·(|u|_t − |v|_t)) / (1 − μ_u·(|u| − |v|)),

so a(n)/n → 1/freq_t(y).

## Results

| A-number | t | base word | u → v | μ_u | lim a(n)/n | conjectured | a(N)/N at N ≈ 10⁶ |
|---|---|---|---|---|---|---|---|
| A284684 | 0 | A284627 | 0011 → 1 | 1/12 | 9/4 | 9/4 | 2.249999 |
| A284685 | 1 | A284627 | 0011 → 1 | 1/12 | 9/5 | 9/5 | 1.799999 |
| A284790 | 0 | A284789 | 1001 → 0 | 1/6 | 3/2 | 3/2 | 1.500003 |
| A284791 | 1 | A284789 | 1001 → 0 | 1/6 | 3 | 3 | 2.999983 |
| A284933 | 0 | A284792 | 1001 → 1 | 1/6 | 3 | 3 | 2.999989 |
| A284934 | 1 | A284792 | 1001 → 1 | 1/6 | 3/2 | 3/2 | 1.500000 |
| A285091 | 0 | A284848 | 1100 → 1 | 1/12 | 9/4 | 9/4 | 2.249999 |
| A285092 | 1 | A284848 | 1100 → 1 | 1/12 | 9/5 | 9/5 | 1.799999 |
| A285958 | 0 | A285957 | 01 → 0 | 1/3 | 4/3 | 4/3 | 1.333334 |
| A285964 | 0 | A285963 | 11 → 0 | 1/6 | 5/4 | 4/5 **(typo)** | 1.249999 |
| A285970 | 0 | A285969 | 0110 → 0 | 1/6 | 3/2 | 3/2 | 1.499999 |
| A285974 | 1 | A285972 | 10 → 1 | 1/3 | 4/3 | 4/3 | 1.333334 |
| A285976 | 0 | A285975 | 00 → 0 | 1/6 | 5/2 | 5/2 | 2.499997 |
| A285980 | 1 | A285978 | 00 → 1 | 1/6 | 5/4 | 5/4 | 1.250001 |
| A286045 | 0 | A286044 | 011 → 0 | 1/6 | 4/3 | 4/3 | 1.333332 |
| A286053 | 0 | A286052 | 101 → 0 | 1/6 | 4/3 | 4/3 | 1.333336 |
| A286057 | 1 | A286055 | 010 → 1 | 1/6 | 4/3 | 4/3 | 1.333334 |
| A286066 | 1 | A286064 | 0110 → 1 | 1/6 | 3/2 | 3/2 | 1.499999 |
| A286337 | 0 | A286336 | 1101 → 0 | 1/12 | 3/2 | 3/2 | 1.500002 |
| A286340 | 0 | A286339 | 1101 → 1 | 1/12 | 9/5 | 9/5 | 1.800001 |
| A286341 | 1 | A286339 | 1101 → 1 | 1/12 | 9/4 | 9/4 | 2.249996 |
| A286401 | 0 | A286400 | 1010 → 1 | 1/12 | 9/4 | 9/4 | 2.249999 |
| A286402 | 1 | A286400 | 1010 → 1 | 1/12 | 9/5 | 9/5 | 1.799999 |
| A286420 | 0 | A286419 | 0100 → 1 | 1/12 | 3 | 3 | 2.999992 |
| A286421 | 1 | A286419 | 0100 → 1 | 1/12 | 3/2 | 3/2 | 1.500000 |
| A286485 | 0 | A286484 | 0010 → 0 | 1/12 | 9/4 | 9/4 | 2.249999 |
| A286486 | 1 | A286484 | 0010 → 0 | 1/12 | 9/5 | 9/5 | 1.799999 |
| A286488 | 0 | A286487 | 0010 → 1 | 1/12 | 3 | 3 | 2.999992 |
| A286489 | 1 | A286487 | 0010 → 1 | 1/12 | 3/2 | 3/2 | 1.500000 |
| A286491 | 0 | A286490 | 0101 → 0 | 1/12 | 9/5 | 9/5 | 1.800001 |
| A286492 | 1 | A286490 | 0101 → 0 | 1/12 | 9/4 | 9/4 | 2.249996 |
| A286494 | 0 | A286493 | 1011 → 0 | 1/12 | 3/2 | 3/2 | 1.500002 |
| A286495 | 1 | A286493 | 1011 → 0 | 1/12 | 3 | 3 | 2.999977 |

**A285964.** The entry states a(n)/n → 4/5. That is impossible, since a(n) ≥ n. The true limit is 5/4: here u = 11 has μ = 1/6, and freq_0(y) = (1/2 + 1/6)/(1 − 1/6) = 4/5. So 4/5 is the frequency, and the limit is its reciprocal.

