# A211898 — the conjectured 3-adic valuation

**Conjecture (Hanna).** The highest power of 3 dividing a(n) is 3^{A089792(n)}, where A089792(n) = n − v_3(n!). Equivalently, n!·a(n)/3^n is an integer not divisible by 3.

**Status:** proved.

## Proof

1. **Rescaling.** Since 2^k − (−1)^k = 3J_k with J_k the Jacobsthal numbers (integers), the g.f. is

   A(x) = exp(Σ_k (2^k−(−1)^k)^k x^k/k) = B(3x),  B(x) = exp(Σ_k J_k^k x^k/k).

   Hence a(n) = 3^n b(n), with b(n) = [x^n]B(x).

2. **The integer d(n).** By the exponential formula, d(n) := n!·b(n) = Σ_{σ∈S_n} Π_{cycles C of σ} J_{|C|}^{|C|} is an integer. Choosing the cycle through the element 1 gives

   d(n) = Σ_{k=1..n} (n−1)(n−2)⋯(n−k+1) · J_k^k · d(n−k),  d(0) = 1.

3. **Reduction mod 3.** For k ≥ 4, the coefficient is a product of k−1 ≥ 3 consecutive integers, so it is ≡ 0. For k = 3, J_3 = 3. Since J_1 = J_2 = 1,

   d(n) ≡ d(n−1) + (n−1)·d(n−2) (mod 3).

   This is the involution recurrence. With d(0) = 1, d(1) = 1, d(2) ≡ 2, induction on m gives

   d(3m) ≡ 1, d(3m+1) ≡ 1, d(3m+2) ≡ 2 (mod 3).

   The inductive step uses (3m+2)·1 ≡ 2, (3m+3)·2 ≡ 0 and (3m+4)·1 ≡ 1.

4. **Conclusion.** d(n) is never divisible by 3. Hence v_3(a(n)) = v_3(3^n d(n)/n!) = n − v_3(n!) = A089792(n), and n!a(n)/3^n = d(n) is an integer prime to 3. ∎

## Verification

`scripts/top1000/check_a211898.py` checks the following for n < 120:

- d(n) mod 3 follows the pattern 1, 1, 2;
- a(n) = 3^n d(n)/n! reproduces the data and is integral;
- v_3(a(n)) = n − v_3(n!).
