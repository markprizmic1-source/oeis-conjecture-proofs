# Kimberling's bounds for letter positions in binary morphic words: 20 proved, 1 corrected, 4 disproved

**Bonus item.** These are unranked companion entries.

**Status:** independent re-derivation; not counted as new. All 25 items here (A283965, A284371, A284507, A284655, A284658, A284931, A284936, A284937, A284941, A285126, A285127, A285129, A285130, A285276, A285343, A285346, A285360, A285374, A285375, A285531, A285532, A285534, A285535, A285618, A285619) already have complete Lean proofs or disproofs in the Open Math Agents repository.

**Prior art (Open Math Agents).** The Open Math Agents repository (github.com/open-math-agents; snapshot of 2 Dec 2026, 08:48 UTC, before this run started) contains complete Lean proofs or disproofs for A283965, A284371, A284507, A284655, A284658, A284931, A284936, A284937, A284941, A285126, A285127, A285129, A285130, A285276, A285343, A285346, A285360, A285374, A285375, A285531, A285532, A285534, A285535, A285618, A285619, in `proofs/oeis-aNNNNNN.lean` (`OMA.solution` or `OMA.disproof`). Those proofs predate this run. I missed them in my first prior-art check, which searched the proof filenames case-sensitively. The arguments and computations below are independent and agree with them.


Script: `scripts/top1000/kimberling_batch2.py`. It reuses the discrepancy machinery of `kimberling_batch.py` and the sharp-case prover `kimberling_sharp.py` from the earlier Kimberling batches. Results are in `kimb_batch2.json`.

This pass covers the statement forms the first passes did not parse: bounds written with n·√2 or n·√3, integer-slope bounds "2n − a(n) ∈ {…}", integer limits, and bounds whose r is given only as a decimal.

## Method

Each entry lists the positions a(n) of a letter t in a word w. The word w is a fixed point of a binary morphism σ, or a c-limiting word, i.e. the fixed point of σ². The script regenerates w and the positions and matches both against the OEIS data.

For r = 1/f_t, the functional D(u) = |u|/r − |u|_t is a left eigenvector of the incidence matrix for the second eigenvalue λ. So D(σu) = λ·D(u), and n·r − a(n) = −r·D(prefix ending at the n-th t).

The extreme values over the prefixes of σ^k(c) satisfy an exact recursion in k:

- **When |λ| < 1:** a rigorous enclosure (K = 300 levels plus a geometric tail) proves the bounds whenever they hold with a margin.
- **Sharp cases:** where the true infimum or supremum equals the conjectured bound, the extremes have closed forms A + B·λ^k on each parity class of k. These are proved by a symbolic induction step: the options are affine in L = λ^k, so it suffices to check the endpoints of the L-range. Taking k → ∞ then gives the exact range.
- **Strictness:** n·√2 − a(n) and n·√3 − a(n) are irrational for n ≥ 1, so an integer bound that equals the infimum or supremum is never attained. The strict inequality therefore holds.

## Proved: bounds (14)

| A-number | base word | conjecture | exact range of n·r − a(n) (closure) | how |
|---|---|---|---|---|
| A285343 | A285341: Fixed point of the morphism 0 -> 10, 1 -> 1011. | -1 < n√2 − a(n) < 1 | [−1, 1] | sharp: closed forms + induction |
| A285360 | A285358: Fixed point of the morphism 0 -> 10, 1 -> 1101. | 0 < n√2 − a(n) < 2 | [0, √2] | sharp: closed forms + induction |
| A285375 | A285373: Fixed point of the morphism 0 -> 10, 1 -> 1110. | 0 < n√2 − a(n) < 3 | [0.414214, 2.414214] (enclosure) | enclosure with margin |
| A285276 | A285274: 0-limiting word of the morphism 0->10, 1-> 0111. | −2 < n√2 − a(n) < 1 | [−2, 1] | sharp: closed forms + induction |
| A284941 | A284939: Fixed point of the morphism 0 -> 01, 1 -> 1101, starting with 0. | −1 < n√2 − a(n) < 2 | [-0.585786, 1.414214] (enclosure) | enclosure with margin |
| A284931 | A284929: Fixed point of the morphism 0 -> 01, 1 -> 1011. | −1 < n√2 − a(n) < 1 | [−1, √2 − 1] | sharp: closed forms + induction |
| A284655 | A284653: 0-limiting word of the morphism 0 -> 1, 1 -> 0110. | −1 < n√3 − a(n) < 2 | [−1, √3] | sharp: closed forms + induction |
| A284658 | A284656: 1-limiting word of the morphism 0 -> 1, 1 -> 0110. | −1 < n√3 − a(n) < 2 | [−1, √3] | sharp: closed forms + induction |
| A284507 | A284505: Fixed point of the morphism 0->1, 1->1100. | −2 < n√3 − a(n) < 4 | [-1.577350, 3.154701] (enclosure) | enclosure with margin |
| A283965 | A283963: Fixed point of the morphism 0 -> 1, 1 -> 1010. | −1 < n√3 − a(n) < 2 | [-0.422650, 1.577350] (enclosure) | enclosure with margin |
| A284371 | A284369: Fixed point of the morphism 0->1, 1->1001. | −2 < n√3 < 3 (sic; read −2 < n√3 − a(n) < 3) | [−2, 1 + √3] | sharp: closed forms + induction |
| A285346 | A285345: Fixed point of the morphism 0 -> 10, 1 -> 1100. | 2n + 1 − a(n) ∈ {0,1} | [-1.000000, 0.000000] (enclosure) | λ = 0: σ kills D, enclosure exact |
| A284936 | A284935: Fixed point of the morphism 0 -> 01, 1 -> 1100. | a(n) − 2n + 1 ∈ {0,1,2} | [-1.000000, 1.000000] (enclosure) | λ = 0: σ kills D, enclosure exact |
| A284937 | A284935: Fixed point of the morphism 0 -> 01, 1 -> 1100. | 2n − a(n) ∈ {0,1,2} | [0.000000, 2.000000] (enclosure) | λ = 0: σ kills D, enclosure exact |

The three integer-slope items (A285346, A284936, A284937) come from morphisms whose incidence matrix [[1,2],[1,2]] has eigenvalues 3 and 0. The discrepancy of each σ-image is therefore 0, the range is attained at level 1, and the claimed value sets are exactly right.

## Proved: limits a(n)/n → 2 (6)

A285618 and A285619 come from the fixed point of 0→11, 1→1000. A285531, A285532, A285534 and A285535 come from the 0- and 1-limiting words of 0→11, 1→0100.

In both cases the incidence matrix is [[0,3],[2,1]]. It is primitive, with eigenvalues 3 and −2 and Perron vector (1,1). So both letters have frequency 1/2, and a(n)/n → 2. Here |λ| = 2, so the discrepancy is unbounded, but the limit holds by Perron–Frobenius.

## Corrected (1): A285374

A285374 lists the positions of 0 in A285373, the fixed point of 0→10, 1→1110. Their density is 1/(2+√2), so a(n)/n → 2+√2. The stated conjecture −4 < n√2 − a(n) < 1 is therefore false: n√2 − a(n) → −∞ linearly, and already at n = 2, a(2) = 8 gives 2√2 − 8 = −5.17…

With the evidently intended slope r = 2+√2, the statement holds: the enclosure of n(2+√2) − a(n) is [-3.414214, -8.79e-62] ⊂ (−4, 1). The companion A285375 (positions of 1, slope √2) is in the proved table.

## Disproved (4): non-Pisot morphism 0→10, 1→0000

A285125 and A285128 are the 0- and 1-limiting words of 0→10, 1→0000. Its incidence matrix has eigenvalues (1 ± √17)/2 = 2.56…, −1.56…, so the second eigenvalue has modulus greater than 1.

**The bounds fail for every real r.**

- If r ≠ 1/f_t, then n·r − a(n) drifts linearly.
- If r = 1/f_t, the eigen-relation gives |D(σ^{2k}(c))| = 2.438…^k·|D(c)|, where c is the start letter. Here D(c) ≠ 0 because r is irrational. By the prefix argument, n·r − a(n) is then unbounded.

Concrete witnesses already occur in the listed data, for every r in the stated decimal interval [r₀, r₀ + 10⁻⁴):

| A-number | conjecture | true limit 1/f_t | witness (n, a(n)) | n·r − a(n) for r in the interval | observed range up to 10⁶+ terms |
|---|---|---|---|---|---|
| A285126 | 0 < n·r − a(n) < 1, r = 1.3903… | (sqrt(17) + 7)/8 = 1.39039… | (3, 3) | [1.1709, 1.1712] | [0.4, 2481.2] |
| A285129 | −1 < n·r − a(n) < 1, r = 1.3903… | (sqrt(17) + 7)/8 = 1.39039… | (2, 4) | [-1.2194, -1.2192] | [-1588.6, -0.6] |
| A285127 | −3 < n·r − a(n) < 0, r = 3.5621… | (3 + sqrt(17))/2 = 3.56155… | (2, 11) | [-3.8758, -3.8756] | [-6353.3, -1.4] |
| A285130 | −1 < n·r − a(n) < 3, r = 3.5621… | (3 + sqrt(17))/2 = 3.56155… | (2, 3) | [4.1242, 4.1244] | [2.6, 4070.2] |

The stated r = 3.5621… in A285127 and A285130 is also off: the true limit is (3+√17)/2 = 3.56155…

**Name typo.** A285130 is named "complement of A285139", but A285139 is an unrelated word. The complement of A285130 is A285129.

## Prior art excluded from this pass

The following entries were skipped because the entry already contains a proof or a disproof:

- A285077 (Dekking)
- A284906 (Dekking, via A285250)
- A284895 (already noted false)
- A287373, A287775, A287665, A287770, A189573 and A189665 (Dekking)

