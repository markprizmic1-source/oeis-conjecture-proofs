# Kimberling's u/v conjectures in six base-word entries: 5 proved, 1 corrected

**Bonus item.** These are unranked companion entries.

**Status:** independent re-derivation; not counted as new. All 6 items here (A283963, A283966, A284368, A284369, A284386, A284505) already have complete Lean proofs or disproofs in the Open Math Agents repository.

**Prior art (Open Math Agents).** The Open Math Agents repository (github.com/open-math-agents; snapshot of 2 Dec 2026, 08:48 UTC, before this run started) contains complete Lean proofs or disproofs for A283963, A283966, A284368, A284369, A284386, A284505, in `proofs/oeis-aNNNNNN.lean` (`OMA.solution` or `OMA.disproof`). Those proofs predate this run. I missed them in my first prior-art check, which searched the proof filenames case-sensitively. The arguments and computations below are independent and agree with them.


- A284368, A284369, A284505, A283966, A283963: proved.
- A284386: corrected. The stated r = (5+√3)/2 should be (5+√13)/2.

Script: `scripts/top1000/check_uv_basewords.py`, together with the earlier batch notes for the companion entries.

## Reading of the statement

Each entry is a fixed point of a morphism 0→1, 1→X. It defines u(n) = "# 0's ≤ n" and v(n) = "# 1's ≤ n", and conjectures L₁ < n·r − u(n) < U₁ and L₂ < n·s − v(n) < U₂, where 1/r + 1/s = 1.

Read literally, as counting functions, n·r − u(n) grows linearly, because r > 1. The only reading consistent with the bounds and with the companion entries is:

- u(n) = position of the n-th 0;
- v(n) = position of the n-th 1.

We use this reading and suggest rewording the definitions accordingly.

## Results

| entry | morphism | u-part (positions of 0) | v-part (positions of 1) | verdict |
|---|---|---|---|---|
| A284369 | 1→1001 | −3 < n·r − u(n) < 4: A284370 (proved, batch a285137) | −2 < n√3 − v(n) < 3: A284371 (proved, sharp, batch a283965) | proved |
| A284505 | 1→1100 | −3 < … < 4: A284506 (proved) | −2 < … < 4: A284507 (proved) | proved |
| A283966 | 1→10101 | −1 < … < 3: A283967 (proved) | −1 < … < 2: A284015 (proved) | proved |
| A283963 | 1→1010 | −1 < … < 2: A283964 (proved) | −1 < … < 2: A283965 (proved) | proved |
| A284368 | 1→1011 | 1 < n·r − u(n) < 3, r = (5+√13)/2; exact enclosure [1.53518, 2.53518] | −1 < n·s − v(n) < 1, s = (√13−1)/2; exact enclosure [−0.46482, 0.53518] | proved |
| A284386 | 1→1101 | 0 < n·r − u(n) < 2 with the corrected r = (5+√13)/2; exact enclosure [0.76759, 1.76759] | −1 < n·s − v(n) < 1, s = (√13−1)/2; exact enclosure [−0.23241, 0.76759] | corrected |

**Why A284386 is corrected.** As printed, r = (5+√3)/2 = 3.366… This is not 1/f₀ = (5+√13)/2 = 4.302…, so n·r − u(n) → −∞ linearly. The printed r also violates the stated identity 1/r + 1/s = 1, while (5+√13)/2 satisfies it.

For A284368 and A284386 the enclosures come from the exact discrepancy recursion with a rigorous tail. Both morphisms are primitive and Pisot. The observed extremes over 10⁶ terms match the enclosures to six digits.
