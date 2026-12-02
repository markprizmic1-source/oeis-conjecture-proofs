# A382814 (Fibonachos): both conjectures are true

**Status:** Proved.

- a(n) = n/2 exactly for n ∈ {2, 8, 10, 32}.
- For n > 32, a(n) > n/2 if and only if F(m) − 1 ≤ n ≤ F(m+1) − 2 for some odd m.

Script: `scripts/top1000/check_a382814.py`.

## The game

Two players alternate. On successive turns they take F(1), F(2), F(3), … nachos. When fewer nachos remain than the next Fibonacci number, the count restarts at F(1), and the alternation continues. a(n) is the first player's total.

## A recursion

Write D(n) = 2a(n) − n, the first player's advantage, with D(0) = 0.

**Blocks.** Say n is in block k if F(k+2) − 1 ≤ n ≤ F(k+3) − 2. The first round makes exactly k takes, F(1) + … + F(k) = F(k+2) − 1 nachos in all. It leaves r = n − F(k+2) + 1, with 0 ≤ r ≤ F(k+1) − 1. The game then restarts on r.

**First-round shares.** Since F(1) + F(3) + … + F(2j−1) = F(2j):
- if k is even, the first player took F(k) in the first round and moves first in the restart;
- if k is odd, the first player took F(k+1), and the second player moves first in the restart.

Using F(k+2) = F(k+1) + F(k), this gives

- k even: D(n) = −F(k−1) + 1 + D(r),
- k odd: D(n) = F(k−1) + 1 − D(r).

## Lemma

Let M_k and m_k be the maximum and minimum of D on [0, F(k+1) − 1]. For all k ≥ 2,

M_k ≤ F(k−2) + 1 and m_k ≥ −F(k−2).

*Proof.* The cases k = 2..6 are checked directly. For the step from k to k+1 (k ≥ 6), split the range:

[0, F(k+2) − 1] = [0, F(k+1) − 1] ∪ (part of block k−1) ∪ {F(k+2) − 1}.

- **The old range** is bounded by M_k and m_k, which lie within the new bounds.
- **Block k−1**, where r ≤ F(k) − 1, using the bounds for k−1:
  - if k−1 is odd, D lies between F(k−2) + 1 − M_{k−1} ≥ F(k−4) ≥ 0 and F(k−2) + 1 − m_{k−1} ≤ F(k−1) + 1;
  - if k−1 is even, D lies between −F(k−2) + 1 + m_{k−1} ≥ −F(k−1) + 1 and −F(k−2) + 1 + M_{k−1} ≤ −F(k−4) + 2.
- **The point F(k+2) − 1** (block k, r = 0): D = F(k−1) + 1 if k is odd, and −F(k−1) + 1 if k is even.

All of these values lie in [−F(k−1), F(k−1) + 1]. ∎

## Proof of the conjectures

Let n ≥ 33 = F(9) − 1, so n is in block k ≥ 7, and r ≤ F(k+1) − 1.

- **k odd:** D(n) = F(k−1) + 1 − D(r) ≥ F(k−1) + 1 − (F(k−2) + 1) = F(k−3) ≥ 3 > 0.
- **k even (so k ≥ 8):** D(n) = −F(k−1) + 1 + D(r) ≤ −F(k−1) + 1 + F(k−2) + 1 = 2 − F(k−3) ≤ −3 < 0.

So for n > 32, D(n) ≠ 0, and D(n) > 0 exactly when the block index k is odd. With m = k + 2, block k is the interval [F(m) − 1, F(m+1) − 2], and k is odd exactly when m is odd. That is the second conjecture.

For n ≤ 32, direct computation gives D(n) = 0 exactly at n = 2, 8, 10, 32. Together with D(n) ≠ 0 for n > 32, this is the first conjecture. ∎

## Checks

- The recursion matches a direct simulation of the game for all n < 200000 (and the 29 data terms).
- The lemma's bounds hold numerically up to k = 26.
- Both conjectures hold for all n < 200000.
