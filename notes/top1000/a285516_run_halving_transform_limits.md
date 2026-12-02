# Kimberling's limit conjectures for the {00→0, 11→1}-transforms of three limiting words: 6 proved

**Bonus item.** These are unranked companion entries.

**Status:** independent re-derivation; not counted as new. All 6 items here (A285516, A285517, A285590, A285591, A285593, A285594) already have complete Lean proofs or disproofs in the Open Math Agents repository.

**Prior art (Open Math Agents).** The Open Math Agents repository (github.com/open-math-agents; snapshot of 2 Dec 2026, 08:48 UTC, before this run started) contains complete Lean proofs or disproofs for A285516, A285517, A285590, A285591, A285593, A285594, in `proofs/oeis-aNNNNNN.lean` (`OMA.solution` or `OMA.disproof`). Those proofs predate this run. I missed them in my first prior-art check, which searched the proof filenames case-sensitively. The arguments and computations below are independent and agree with them.


Script: `scripts/top1000/run_halving_limits.py`. Results are in `run_halving.json`.

## Setting

Each base word w is a c-limiting word of a binary morphism s, i.e. a fixed point of s²:

- A285501: 0→11, 1→0011
- A285565 and A285568: 0→11, 1→0110

The {00→0, 11→1}-transform scans w from left to right without overlaps. It therefore replaces each maximal run c^k by c^⌈k/2⌉. The script regenerates the transformed words A285515, A285589 and A285592, and the positions, and matches them against the OEIS data.

## Argument

**Run frequencies.** Let ρ_c(k) be the frequency of maximal runs c^k, i.e. of the factor c′c^kc′ where c′ is the other letter. These frequencies exist and are given exactly by the normalized Perron vector of the (k+2)-block substitution of s² (Queffélec, *Substitution Dynamical Systems*, §5.4). This holds for non-uniform primitive substitutions too.

**Which runs occur.** The script closes the factor sets under the block substitution. This shows that the runs listed below are the only ones that occur. For example, in A285501 the only runs are 00, 11 and 1⁶.

**Counting.** Counting letters in a prefix and in its image gives

  freq_t(y) = Σ_k ρ_t(k)·⌈k/2⌉ / (1 − Σ_{c,k} ρ_c(k)·⌊k/2⌋),

so a(n)/n → 1/freq_t(y).

**Consistency checks.** The run frequencies reproduce the Perron letter frequencies of w. The numbers of 0-runs and 1-runs are equal, since runs alternate.

## Results

| A-number | t | base word | runs (frequency) | lim a(n)/n | conjectured | a(N)/N, N ≈ 10⁶ |
|---|---|---|---|---|---|---|
| A285516 | 0 | A285515 = T(A285501) | 0^2: (3 - sqrt(5))/4, 1^2: (5 - 2*sqrt(5))/4, 1^6: (-2 + sqrt(5))/4 | sqrt(5)/2 + 3/2 | (3+sqrt(5))/2 | 2.618025 |
| A285517 | 1 | A285515 = T(A285501) | 0^2: (3 - sqrt(5))/4, 1^2: (5 - 2*sqrt(5))/4, 1^6: (-2 + sqrt(5))/4 | 1/2 + sqrt(5)/2 | (1+sqrt(5))/2 | 1.618037 |
| A285590 | 0 | A285589 = T(A285565) | 0^1: (-5 + 3*sqrt(5))/10, 0^2: (5 - 2*sqrt(5))/5, 1^2: (25 - 9*sqrt(5))/20, 1^4: (-15 + 7*sqrt(5))/20 | 1 + sqrt(5)/2 | 1+sqrt(5/4) | 2.118031 |
| A285591 | 1 | A285589 = T(A285565) | 0^1: (-5 + 3*sqrt(5))/10, 0^2: (5 - 2*sqrt(5))/5, 1^2: (25 - 9*sqrt(5))/20, 1^4: (-15 + 7*sqrt(5))/20 | 2*sqrt(5)/5 + 1 | 1+sqrt(4/5) | 1.894430 |
| A285593 | 0 | A285592 = T(A285568) | 0^1: (-5 + 3*sqrt(5))/10, 0^2: (5 - 2*sqrt(5))/5, 1^2: (25 - 9*sqrt(5))/20, 1^4: (-15 + 7*sqrt(5))/20 | 1 + sqrt(5)/2 | 1+sqrt(5/4) | 2.118040 |
| A285594 | 1 | A285592 = T(A285568) | 0^1: (-5 + 3*sqrt(5))/10, 0^2: (5 - 2*sqrt(5))/5, 1^2: (25 - 9*sqrt(5))/20, 1^4: (-15 + 7*sqrt(5))/20 | 2*sqrt(5)/5 + 1 | 1+sqrt(4/5) | 1.894420 |
