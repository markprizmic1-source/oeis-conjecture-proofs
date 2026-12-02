# A307107: both conjectures are true

**Status:** Proved, both of them.

- Conjecture 2: every term of A025487 occurs.
- Conjecture 1: 1 is the most common value. It holds in the strong sense that in every initial segment, 1 occurs strictly more often than any other value.

Script: `scripts/top1000/check_a209863_a319687_a307107.py`.

## Set-up

A025487 is the sorted list of products of primorials. Equivalently, it is the set of numbers 2^(e₁)·3^(e₂)·…·p_k^(e_k) with e₁ ≥ e₂ ≥ … ≥ e_k ≥ 1.

For x in A025487 with ω(x) = k distinct primes, the largest primorial dividing x is P_k = p₁⋯p_k. That is A247451, and a(n) = A025487(n)/P_k.

## Conjecture 2: every m in A025487 occurs

Let k = ω(m) and x = m·P_k.

- x is a product of primorials, so x is in A025487.
- ω(x) = k, so the largest primorial dividing x is P_k.
- Hence the value of the sequence at x's index is x/P_k = m. ∎

## Conjecture 1: 1 is the most frequent value

The first n terms of A025487 are exactly its elements up to N = A025487(n). Count how often each value occurs among them.

- **Value 1.** The value 1 arises exactly at the primorials P_j, j ≥ 0, so it occurs #{j ≥ 0 : P_j ≤ N} times.
- **Any value m ≥ 2.** The value m arises exactly at x = m·P_j with j ≥ ω(m) ≥ 1. Such an x has ω(x) = j, and every x with x/P_{ω(x)} = m has this form. So m occurs #{j ≥ ω(m) : m·P_j ≤ N} ≤ #{j ≥ 1 : P_j ≤ N} times.
- **Comparison.** The bound for m is strictly less than the count for 1, because the count for 1 also includes j = 0. ∎

## Check

The script runs both checks on all 12651 terms of A025487 up to 10^15.
