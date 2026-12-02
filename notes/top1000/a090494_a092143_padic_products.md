# A090494 and A092143 — Bala's conjectured prime factorizations

**Status:** both proved by elementary counting. The related A092287 (including the rectangle case) and A129454 already have Lean proofs in Open Math Agents. A129365 is marked solved on the OEIS Open list, with Adamczewski's proof abstracts linked from the entry.

## A090494: a(n) = Π_{j,k ≤ n} lcm(j,k)

**Claim.** v_p(a(n)) = Σ_{t≥1} [(2p^t − 1)·q_t² + 2 q_t r_t], where q_t = ⌊n/p^t⌋ and r_t = n mod p^t.

**Proof.**

1. We have v_p(lcm(j,k)) = max(v_p j, v_p k) = Σ_{t≥1} [max(v_p j, v_p k) ≥ t].
2. A pair fails max(v_p j, v_p k) ≥ t exactly when neither j nor k is divisible by p^t. So, summing over all j, k ≤ n,

   v_p(a(n)) = Σ_{t≥1} (n² − (n − q_t)²) = Σ_t (2n q_t − q_t²).

3. Substituting n = q_t p^t + r_t gives 2nq_t − q_t² = (2p^t − 1)q_t² + 2q_t r_t. ∎

## A092143: a(n) = Π_{m ≤ n} Π_{d | m} d

**Claim.** v_p(a(n)) = Σ_{t≥1} b(⌊n/p^t⌋), where b = A006218, b(N) = Σ_{k≤N} ⌊N/k⌋.

**Proof.**

1. Each d ≤ n divides exactly ⌊n/d⌋ of the numbers m ≤ n, so a(n) = Π_{d≤n} d^{⌊n/d⌋}.
2. Hence

   v_p(a(n)) = Σ_{d≤n} ⌊n/d⌋ v_p(d) = Σ_{t≥1} Σ_{p^t | d ≤ n} ⌊n/d⌋.

3. Writing d = p^t m and using ⌊n/(p^t m)⌋ = ⌊⌊n/p^t⌋/m⌋, the inner sum is Σ_{m ≤ ⌊n/p^t⌋} ⌊⌊n/p^t⌋/m⌋ = b(⌊n/p^t⌋). ∎

## Verification

`scripts/top1000/check_a090494_a092143.py` compares both formulas with the exact products for n ≤ 60 and all primes p < 70. It also checks the listed terms of A090494.
