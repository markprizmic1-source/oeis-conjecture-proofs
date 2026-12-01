# Number-theory rows: A001006 and A248802 (proved); A002895 (reduced)

Mark Vladimir Prizmic, December 2026.

## A001006: p | M_{p−2} for primes p ≡ 1 (mod 6)
**Theorem.** For every prime p ≥ 5,

    M_{p−2} ≡ ((−3/p) − 1)/2 (mod p).

So M_{p−2} ≡ 0 (mod p) when p ≡ 1 (mod 6), and M_{p−2} ≡ −1 (mod p) when p ≡ 5 (mod 6).

*Proof.* Use M_n = Σ_k C(n,2k)·C_k and put h = (p−1)/2. Two standard congruences hold mod p:
- C(p−2, j) ≡ (−1)^j (j+1) for 0 ≤ j ≤ p−2;
- C(2k,k) ≡ C(h,k)(−4)^k for k ≤ h.

Since 2k ≤ p−2 means k ≤ h−1, and k+1 ≤ h is invertible mod p,

    M_{p−2} ≡ Σ_{k=0}^{h−1} ((2k+1)/(k+1)) C(h,k)(−4)^k = Σ (2 − 1/(k+1)) C(h,k)(−4)^k.

Evaluate the two pieces separately:
- Σ_{k<h} 2C(h,k)(−4)^k = 2((−3)^h − (−4)^h).
- Σ_{k<h} C(h,k)(−4)^k/(k+1) = (1 − (−3)^{h+1})/(4(h+1)) − (−4)^h/(h+1).

Now reduce mod p, writing ε = (−3/p) and δ = (−1/p):
- (−3)^h ≡ ε by Euler's criterion;
- (−4)^h = (−1)^h·2^{p−1} ≡ δ;
- 1/(h+1) ≡ 2.

This gives M_{p−2} ≡ 2(ε − δ) − ((1 + 3ε)/2 − 2δ) = (ε − 1)/2. Finally, ε = 1 exactly when p ≡ 1 (mod 3). ∎

**Check:** verified directly for 5 ≤ p < 1500.

## A248802: Conjectures 2 and 3 (smallest prime factor of 2^(2^n+2) + 3)
**Background.** Conjectures 1, 4 and 5 were proved in Lean by the OEIS Open benchmark (Adamczewski 2026). Here we prove the remaining two:
- **Conjecture 2:** a(36n+16) = 271 for n ≢ 1 (mod 5).
- **Conjecture 3:** a(84n+22) = 523 for n ≢ 0 (mod 5).

**Method.** Let N(m) = 2^(2^m+2) + 3.
- N(m) is odd. Also 3 ∤ N(m): the exponent 2^m + 2 is even, so 2^(2^m+2) ≡ 1 (mod 3), and N(m) ≡ 1 (mod 3).
- Fix an odd prime q ≥ 5 and let o = ord_q(2). Whether q | N(m) depends only on 2^m mod o. For m ≥ v₂(o), that residue is periodic in m, with period ord_{o′}(2), where o′ is the odd part of o.
- Every m in the two progressions is at least 16, and v₂(ord_q 2) < 10 for all q < 523. So every m checked is past the pre-period.
- For each prime q below the target (271 or 523), we enumerate m over the progression across a full joint period. That period accounts for both q's period and the excluded classes of n mod 5.

**Result.** The computation shows two things:
1. the target prime divides N(m) for every admissible m;
2. no smaller prime does.

This is a finite and complete check, so both conjectures hold. ∎ (Script: `scripts/a248802_conj23.py`.)

## A002895 (Domb numbers): Bala's claim that exp(Σ D_n xⁿ/(4n)) ∈ Z[[x]], i.e. A267219^{1/4} is integral. Reduced, not proved.
- **The test.** By the Dieudonné–Dwork criterion, the claim holds iff b_n = D_n/4 satisfies b_{mp^r} ≡ b_{mp^{r−1}} (mod p^r) for every prime p.
- **4 | D_n for n ≥ 1.** The k = 0 and k = n terms give 2·C(2n,n), which is ≡ 0 (mod 4). Every other term contains the factor C(2k,k)·C(2n−2k,n−k), which is a product of two even numbers.
- **Odd p.** D_n = CT(Λⁿ) with Λ = (1+x+y+z)(1+1/x+1/y+1/z). Constant terms of powers of an integer Laurent polynomial satisfy the Gauss congruences mod p^r. Since 4 is invertible mod odd p, the condition for b_n follows.
- **p = 2.** What remains is D(m·2^r) ≡ D(m·2^{r−1}) (mod 2^{r+2}).
  - This is verified for m·2^r ≤ 400.
  - The bound is tight at (m, r) = (1, 1), where D(2) − D(1) = 24.
  - Exponentiating, exp(Σ D_n xⁿ/(4n)) is integral through x⁵⁹.
  - **A proof of the 2-adic congruence is still open.**
