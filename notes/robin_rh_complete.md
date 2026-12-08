# A067698, A189686, A350299: Robin's list ends at 5040

Mark Vladimir Prizmic, 8 Dec 2026

## Result

**Theorem.** Let r(n) = σ(n) / (n log log n), and let e^γ = 1.78107…

1. **[A067698](https://oeis.org/A067698) is complete.** The integers n ≥ 2 with σ(n) ≥ e^γ n log log n are exactly these 27:
   2, 3, 4, 5, 6, 8, 9, 10, 12, 16, 18, 20, 24, 30, 36, 48, 60, 72, 84, 120, 180, 240, 360, 720, 840, 2520, 5040.
2. **[A189686](https://oeis.org/A189686) is complete.** The superabundant numbers that violate Robin's inequality are exactly these 16:
   2, 4, 6, 12, 24, 36, 48, 60, 120, 180, 240, 360, 720, 840, 2520, 5040.
3. **[A350299](https://oeis.org/A350299) is complete.** The k > 1 with r(k) > r(m) for every m > k are exactly these 11:
   3, 4, 6, 12, 24, 60, 120, 180, 360, 2520, 5040.

Each entry already says that its list is complete if the Riemann hypothesis holds. That hypothesis is now a theorem.

## Input: RH

On 20 Nov 2026 Levent Alpöge released a Lean 4 proof of the Riemann hypothesis and of GRH for Dirichlet L-functions. On 21 Nov 2026 the Lean FRO and the Mathlib Initiative certified the formal proof of RH. Only RH for ζ is used below.

## Proof

**Robin's theorem** (G. Robin, *Grandes valeurs de la fonction somme des diviseurs et hypothèse de Riemann*, J. Math. Pures Appl. 63 (1984) 187–213): RH holds if and only if σ(n) < e^γ n log log n for every n > 5040. With RH proved, the inequality holds for every n > 5040.

**1. A067698.** By Robin's theorem, every term is at most 5040. An exact check of 2 ≤ n ≤ 5040 gives the 27 terms above. For n = 2, log log 2 < 0, so n = 2 is a term. For 3 ≤ n ≤ 5040, |r(n) − e^γ| ≥ 0.00155 throughout, so floating-point rounding cannot affect the comparison. The check was also run at 50 digits with mpmath.

**2. A189686.** By definition this is A004394 ∩ A067698. By part 1 every term is at most 5040. The superabundant numbers up to 5040 were recomputed and intersected with the list from part 1, giving the 16 terms above.

**3. A350299.** Gronwall's theorem gives lim sup r(m) = e^γ. By Robin's theorem, r(m) < e^γ for every m > 5040, so the value e^γ is never attained there.
- Suppose r(k) < e^γ, for any k. Gronwall gives an m > k with r(m) > r(k), so k is not a term. In particular, no k > 5040 is a term.
- Every term therefore has r(k) ≥ e^γ and k ≤ 5040. For such k, every m > 5040 has r(m) < e^γ ≤ r(k). So k is a term exactly when r(k) > r(m) for all k < m ≤ 5040.
- An exact check of 3 ≤ k ≤ 5040 gives the 11 terms above. For k = 2, r(2) < 0, so k = 2 is not a term.

All three lists agree with the data already shown in the OEIS. What is new is only that each list is now known to be complete.

## Computation

The check runs in about 2 s: σ by a divisor sieve up to 5040, and r(n) at 50 digits (mpmath). It printed:

```
A067698 27 [2, 3, 4, 5, 6, 8, 9, 10, 12, 16, 18, 20, 24, 30, 36, 48, 60, 72, 84, 120, 180, 240, 360, 720, 840, 2520, 5040]
min |ratio - e^gamma| over 3..5040: 0.0015572347302284547
A189686 16 [2, 4, 6, 12, 24, 36, 48, 60, 120, 180, 240, 360, 720, 840, 2520, 5040]
A350299 11 [3, 4, 6, 12, 24, 60, 120, 180, 360, 2520, 5040]
r(5040) = 1.790973366534881  e^gamma = 1.781072417990198
```

Script: [`scripts/dec2026/robin_rh_check.py`](../scripts/dec2026/robin_rh_check.py).

## Proposed OEIS comments

- **A067698:** "Since the Riemann hypothesis has been proved (L. Alpöge, Lean proof, Nov 2026, certified by the Lean FRO and Mathlib Initiative), Robin's theorem shows that 5040 is the last term and the sequence is complete. – _Mark Vladimir Prizmic_, Dec 08 2026". Add keywords `fini,full`.
- **A189686:** the same comment. Keywords `fini,full`.
- **A350299:** "The sequence is complete: by Robin's theorem and the now-proved Riemann hypothesis (L. Alpöge, Nov 2026), r(m) < exp(gamma) for every m > 5040, so by Gronwall's theorem no k > 5040 is a term, and a direct check below 5041 gives the 11 terms shown. – _Mark Vladimir Prizmic_, Dec 08 2026". Keywords `fini,full`.
