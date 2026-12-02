# A284753: −2 < n(1+√3) − a(n) < 3 for all n ≥ 1 (Kimberling's conjecture)

**Bonus item.** Rank 4104, outside the top 1000.

**Prior art.** Fokkink and Joshi, Ramanujan J. 69 (2026), Theorem 19, already prove this conjecture; the entry notes it. This note is an independent re-derivation that also gives the exact infimum −2.

**Status (independent re-derivation; not counted as new):** Proved. The lower bound −2 is sharp: it is the exact infimum and is never attained. The supremum is about 2.732 (numerically 1 + √3), so the upper bound 3 has room to spare.

Script: `scripts/top1000/check_a284753.py`.

## Set-up

a(n) is the position of the n-th 1 in A284751, the fixed point x of μ: 0 → 01, 1 → 0001.

Write r = 1 + √3 and λ = 1 − √3. For a finite word w, let D(w) = |w|/r − |w|₁.

**D scales under μ.** The vector (1/r, 1/r − 1) is a left eigenvector of the incidence matrix [[1,3],[1,1]] for the eigenvalue λ. Hence D(μ(w)) = λ·D(w).

If P is the prefix of x ending at the n-th 1, then n·r − a(n) = −r·D(P).

## Exact recursion

Let Mx_k(c) and Mn_k(c) be the maximum and minimum of D over the prefixes of μ^k(c) that end in 1.

Split μ(c) = c₁…c_m. Since D(μ^(k−1)(u)) = λ^(k−1)·D(u),

Mx_k(c) = max_j [ λ^(k−1)·D(c₁⋯c_{j−1}) + Mx_{k−1}(c_j) ],

and likewise for Mn. Every prefix of x ending in 1 is a prefix of μ^k(0) for some k, and Mx_k(0) does not decrease with k.

## Lower bound (exact)

**Lemma.** For all k ≥ 1:

- Mx_k(0) = 2/r − λ^(2⌊k/2⌋);
- Mx_k(1) = 2/r − λ^(k−2) for k even, and 2/r − (2 − √3)·λ^(k−1) for k odd.

*Proof.* The cases k = 1..4 are checked exactly.

For the step from k to k+1, put L = λ^k. Every option in the recursion then has the form 2/r + c·L with c ∈ ℚ(√3).
- If k is even, then L > 0, and the maximum is the option with the largest c.
- If k is odd, then L < 0, and the maximum is the option with the smallest c.

In both cases the chosen option is exactly the claimed closed form at level k + 1. This is verified symbolically in the script. ∎

Hence every prefix P of x ending in 1 satisfies D(P) ≤ 2/r − λ^(2⌊k/2⌋) < 2/r, that is,

**n·r − a(n) > −2.**

The bound is sharp: Mx_k(0) → 2/r, so n·r − a(n) comes arbitrarily close to −2 (for example −1.9814 for some n ≤ 2.78·10⁶).

## Upper bound

From the recursion for Mn at level 259, together with the tail bound 3f₁|λ|^k/(1 − |λ|) for all higher levels (f₁ = 1/r), we get D(P) ≥ −1 − 10⁻³⁴.

So n·r − a(n) ≤ r(1 + 10⁻³⁴) = 2.732… < 3. The computed supremum is 1 + √3 to 30 digits. It is not attained, since n·r − a(n) is irrational.

Dekking had already shown in the entry that the sequence n·r − a(n) is bounded, using Adamczewski's theorem, but not with these constants.

## Checks

- Brute force for n ≤ 2.78·10⁶ gives min −1.98142 and max 2.70666, consistent with the proof.
- The closed forms match the exact recursion at every level computed.
