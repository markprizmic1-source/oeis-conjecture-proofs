# Kimberling's limit conjectures a(n)/n → θ for letter positions in morphic words: 41 proved, 7 disproved

**Bonus item.** These are unranked companion entries.

**Status:** independent re-derivation; not counted as new. All 48 items here (A284469, A284470, A284472, A284473, A284488, A284489, A284491, A284492, A284509, A284510, A284513, A284514, A284525, A284526, A284528, A284529, A284534, A284535, A284589, A284590, A284681, A284682, A284955, A284956, A284958, A284959, A285413, A285428, A285429, A285502, A285503, A285505, A285506, A285566, A285567, A285569, A285597, A285598, A285600, A285601, A285622, A285623, A285626, A285627, A285658, A285659, A285662, A285663) already have complete Lean proofs or disproofs in the Open Math Agents repository.

**Prior art (Open Math Agents).** The Open Math Agents repository (github.com/open-math-agents; snapshot of 2 Dec 2026, 08:48 UTC, before this run started) contains complete Lean proofs or disproofs for A284469, A284470, A284472, A284473, A284488, A284489, A284491, A284492, A284509, A284510, A284513, A284514, A284525, A284526, A284528, A284529, A284534, A284535, A284589, A284590, A284681, A284682, A284955, A284956, A284958, A284959, A285413, A285428, A285429, A285502, A285503, A285505, A285506, A285566, A285567, A285569, A285597, A285598, A285600, A285601, A285622, A285623, A285626, A285627, A285658, A285659, A285662, A285663, in `proofs/oeis-aNNNNNN.lean` (`OMA.solution` or `OMA.disproof`). Those proofs predate this run. I missed them in my first prior-art check, which searched the proof filenames case-sensitively. The arguments and computations below are independent and agree with them.


Script: `scripts/top1000/kimberling_limits.py`. It uses the base-word builder in `kimberling_batch.py`.

## Method

Each entry lists the positions a(n) of a letter t in a word w. The word w is one of:

- the fixed point of a binary morphism σ;
- a c-limiting word, i.e. the fixed point of σ²;
- a {0→X, 1→Y}-transform δ(F) of the Fibonacci word.

The script regenerates w and the positions and matches both against the OEIS data.

**Frequencies.** In every case σ is primitive: some power of its incidence matrix M is positive, which the script checks. So the letter frequencies of w exist and are given by the normalized Perron eigenvector v of M (Perron–Frobenius; e.g. Queffélec, *Substitution Dynamical Systems*, Prop. 5.8). For the decorated word δ(F) the frequency of t is f_t = Σ_c v_c·|δ(c)|_t / Σ_c v_c·|δ(c)|.

**The limit.** It follows that a(n)/n → 1/f_t. The script computes 1/f_t exactly in ℚ(√d) and compares it with the conjectured θ.

## Proved (41)

| A-number | base word | θ = lim a(n)/n |
|---|---|---|
| A284469 | pos. of 0 in A284468 | sqrt(13)/6 + 7/6 |
| A284470 | pos. of 1 in A284468 | 1/2 + sqrt(13)/2 |
| A284472 | pos. of 0 in A284471 | sqrt(13)/6 + 7/6 |
| A284473 | pos. of 1 in A284471 | 1/2 + sqrt(13)/2 |
| A284509 | pos. of 0 in A284508 | sqrt(13)/6 + 7/6 |
| A284510 | pos. of 1 in A284508 | 1/2 + sqrt(13)/2 |
| A284513 | pos. of 0 in A284512 | sqrt(13)/6 + 7/6 |
| A284514 | pos. of 1 in A284512 | 1/2 + sqrt(13)/2 |
| A284525 | pos. of 0 in A284524 | sqrt(13)/6 + 7/6 |
| A284526 | pos. of 1 in A284524 | 1/2 + sqrt(13)/2 |
| A284528 | pos. of 0 in A284527 | sqrt(13)/6 + 7/6 |
| A284529 | pos. of 1 in A284527 | 1/2 + sqrt(13)/2 |
| A284534 | pos. of 0 in A284533 | sqrt(3)/2 + 3/2 |
| A284535 | pos. of 1 in A284533 | sqrt(3) |
| A284589 | pos. of 0 in A284588 | sqrt(3)/2 + 3/2 |
| A284590 | pos. of 1 in A284588 | sqrt(3) |
| A284681 | pos. of 0 in A284680 | sqrt(13)/6 + 7/6 |
| A284682 | pos. of 1 in A284680 | 1/2 + sqrt(13)/2 |
| A284955 | pos. of 0 in A284954 | sqrt(13)/6 + 5/6 |
| A284956 | pos. of 1 in A284954 | 3/2 + sqrt(13)/2 |
| A284958 | pos. of 0 in A284957 | sqrt(13)/6 + 5/6 |
| A284959 | pos. of 1 in A284957 | 3/2 + sqrt(13)/2 |
| A285502 | pos. of 0 in A285501 | sqrt(5)/2 + 3/2 |
| A285503 | pos. of 1 in A285501 | 1/2 + sqrt(5)/2 |
| A285505 | pos. of 0 in A285504 | sqrt(5)/2 + 3/2 |
| A285506 | pos. of 1 in A285504 | 1/2 + sqrt(5)/2 |
| A285566 | pos. of 0 in A285565 | sqrt(5)/2 + 3/2 |
| A285567 | pos. of 1 in A285565 | 1/2 + sqrt(5)/2 |
| A285569 | pos. of 0 in A285568 | sqrt(5)/2 + 3/2 |
| A285597 | pos. of 0 in A285596 | sqrt(17)/2 + 5/2 |
| A285598 | pos. of 1 in A285596 | 1/4 + sqrt(17)/4 |
| A285600 | pos. of 0 in A285599 | sqrt(17)/2 + 5/2 |
| A285601 | pos. of 1 in A285599 | 1/4 + sqrt(17)/4 |
| A285622 | pos. of 0 in A285621 | sqrt(5)/2 + 3/2 |
| A285623 | pos. of 1 in A285621 | 1/2 + sqrt(5)/2 |
| A285626 | pos. of 0 in A285625 | sqrt(5)/2 + 3/2 |
| A285627 | pos. of 1 in A285625 | 1/2 + sqrt(5)/2 |
| A285658 | pos. of 0 in A285657 | sqrt(17)/2 + 5/2 |
| A285659 | pos. of 1 in A285657 | 1/4 + sqrt(17)/4 |
| A285662 | pos. of 0 in A285661 | sqrt(5)/2 + 3/2 |
| A285663 | pos. of 1 in A285661 | 1/2 + sqrt(5)/2 |

## Disproved: the conjectured limit is not the true limit (7)

In each case the claimed θ and the true limit 1/f_t lie in different quadratic fields, or are different numbers in the same field. Each true value is also consistent with the data: a(n)/n at the last data term is within the usual O(1/n) deviation of 1/f_t.

| A-number | conjectured θ | true limit 1/f_t |
|---|---|---|
| A284488 | sqrt(13)/6 + 7/6 | (sqrt(3) + 3)/2 |
| A284489 | 1/2 + sqrt(13)/2 | sqrt(3) |
| A284491 | sqrt(13)/6 + 7/6 | (sqrt(3) + 3)/2 |
| A284492 | 1/2 + sqrt(13)/2 | sqrt(3) |
| A285413 | 61/26 - sqrt(3)/26 | (3 + sqrt(17))/4 |
| A285428 | 61/26 - sqrt(3)/26 | (sqrt(17) + 5)/4 |
| A285429 | sqrt(3)/47 + 82/47 | (3 + sqrt(17))/4 |

For A285428 and A285429 the claimed values ((61−√3)/26 = 2.27954… and (82+√3)/47 = 1.78153…) are numerically close to the true limits (5+√17)/4 = 2.28078… and (3+√17)/4 = 1.78078…, so they look like closed forms fitted to the numbers. For A285413 and the A2844xx entries the claimed value seems to be copied from a sibling entry.

**Prior art, excluded.** Dekking has already noted that the conjectures in A285401, A285402 and A285412 are false, and a 2017 comment by Zabolotskii in A284746 already shows that conjecture true. Limit conjectures with a proof in the entry (Dekking) were skipped.

