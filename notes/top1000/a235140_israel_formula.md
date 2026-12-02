# A235140: a(n) = (2n+7)/3 when every prime factor of n is ≡ 1 (mod 3)

**Sequence.** a(n) = numerator((2n+1)·B_{2n} + 1) mod (2n+1), taken as the least nonnegative residue.

**Conjecture (R. Israel, Nov 2024).** a(n) = (2n+7)/3 if n > 1 is in A004611, i.e. every prime factor of n is ≡ 1 (mod 3).

**Status.** Proved below.

This is unrelated to the Agoh–Giuga conjecture formalized in OMA's oeis-a235140.lean. The OMA reduction file oeis-a235140.R1.H1.lean does not address it.

## Proof

Let n > 1 have all prime factors ≡ 1 (mod 3). Then n is odd and n ≡ 1 (mod 3). Put m = 2n + 1, so m ≡ 0 (mod 3). Write m = 3k, where k = (2n+1)/3 ≥ 5.

**Step 1: the primes p with (p−1) | 2n are exactly 2 and 3.** Suppose p ≥ 5 is such a prime. Then p − 1 is even, so p − 1 = 2e with e | n and e > 1. Every divisor of n is ≡ 1 (mod 3), so p = 2e + 1 ≡ 0 (mod 3), which is impossible for a prime p ≥ 5.

**Step 2: von Staudt–Clausen.** By Step 1, B_{2n} = A − 1/2 − 1/3 for some integer A. Hence

  m·B_{2n} + 1 = mA − m/2 − k + 1 = (2mA − m − 2k + 2)/2.

The numerator N = 2mA − m − 2k + 2 is odd because m is odd, so N/2 is already in lowest terms.

**Step 3: reduce mod m.** N ≡ 2 − 2k ≡ 3k − 2k + 2 = k + 2 (mod m), and 0 ≤ k + 2 < 3k. So a(n) = k + 2 = (2n+7)/3. ∎

## Verification

`scripts/top1000/check_a235140.py` checks:
- the 30 DATA terms;
- the formula for all 132 values of n in A004611 with 1 < n < 1200;
- the prime set {2, 3} in Step 1.
