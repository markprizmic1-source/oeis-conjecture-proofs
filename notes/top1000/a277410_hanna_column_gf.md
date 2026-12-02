# A277410 — Hanna's column-g.f. conjecture

**Status:** overlap with prior art; not counted as new. Open Math Agents lists a proof file, `proofs/oeis-a277410.lean`, in its proof index fetched on 2 Dec at 11:04 UTC. That predates this write-up (11:50 UTC). An earlier check, against an older snapshot, had found only the Lean statement. This note additionally proves the degree claim, and shows that Hanna's top-coefficient remark holds up to the sign (−1)^k.

## Setting

A(x,y) = Σ T(n,k) y^k x^n/n!, with G = ∫_0^x A dx and A(x − yG, y) = x + (1−y)G.

Put u = x − yG. Then yA(u) + (1−y)u = y(x + (1−y)G) + (1−y)(x − yG) = x. So yA + (1−y)x is the compositional inverse (in x) of x − yG, and Lagrange inversion (y a parameter, G = O(x²)) gives

  A = x + Σ_{n≥1} y^{n−1} D^{n−1}[G^n]/n!,   D = d/dx.

Write A = Σ_k A_k(x) y^k and G = Σ_k G_k y^k, with G_k = ∫_0^x A_k. Then A_0 = e^x − 1 and, for k ≥ 1,

  A_k = G_k + R_k,  R_k = Σ_{n=2..k+1} D^{n−1}[ Σ_{j_1+⋯+j_n = k−n+1} G_{j_1}⋯G_{j_n} ]/n!.   (★)

So A_k′ − A_k = R_k′ and A_k(0) = R_k(0). R_k involves only G_j with j < k.

## Theorem

For every k ≥ 0,

  A_k(x) = −1 + Σ_{l=1..k+1} q_{k,l}(x) e^{lx},  with deg q_{k,l} ≤ 2(k+1−l).

For k ≥ 1 we also have A_k = O(x^{k+2}).

**Proof by induction.** Call a term x^d e^{lx} a term of base l.

1. **The integrals G_j.** Suppose the claim holds for all j < k. Integrating x^d e^{lx} with l ≥ 1 gives a polynomial of degree d times e^{lx}, plus a constant. Integrating the constant −1 gives −x. So the base-0 part of G_j is γ_j − x for some constant γ_j, of degree ≤ 1. For l ≥ 1 the base-l part has degree ≤ 2(j+1−l).

2. **A product G_{j_1}⋯G_{j_n}.** Here Σ(j_i+1) = k+1. Let the bases be l_i, with Σl_i = l, and let Z factors have base 0. The degree of the base-l part is at most

   Σ_{l_i≥1} 2(j_i+1−l_i) + Z ≤ 2(k+1−l) − Z.

   Hence, in R_k (where n ≥ 2):
   - **base 0** (all l_i = 0): degree ≤ n before D^{n−1}, so ≤ 1 after;
   - **base 1** (exactly one l_i = 1, so Z = n−1 ≥ 1): degree ≤ 2k − 1;
   - **base l ≥ 2:** degree ≤ 2(k+1−l).

   D^{n−1} does not raise any degree, and the largest base is k+1.

3. **Solving (D − 1)A_k = DR_k base by base.** Write r_l for the base-l part of R_k.
   - **l ≥ 2:** (D + l − 1)a_l = (D + l)r_l, which preserves the degree.
   - **l = 1:** Da_1 = (D+1)r_1, which raises the degree by one, to ≤ 2k.
   - **l = 0:** if r_0 = α + βx, then a_0 = −β, a constant.

   The homogeneous solution Ce^x is a base-1 term of degree 0. This gives the stated shape.

4. **The constant c_k = a_0 = −β_k.** The coefficient of x in D^{n−1}[Π(γ_{j_i} − x)]/n! is (−1)^n. There are C(k, n−1) weak compositions of k−n+1 into n parts. So β_k = Σ_{n=2..k+1} (−1)^n C(k, n−1) = 1, and c_k = −1.

5. **Order of vanishing.** Every G_j is O(x^{j+2}) (O(x^{j+3}) for j ≥ 1). So each summand of R_k is O(x^{k+n+1−(n−1)}) = O(x^{k+2}). Then A_k − ∫A_k = R_k forces A_k = O(x^{k+2}). ∎

## Consequences

- **T(n,k) as an exponential polynomial.** By the theorem, for n ≥ 1, T(n,k) = Σ_{l=1..k+1} Q_{k,l}(n) l^n with deg Q_{k,l} ≤ 2(k+1−l).
- **The column o.g.f.** F(k,x) = Σ_{n≥1} T(n,k)x^n is therefore N(x)/Π_{j=0..k}(1 − (j+1)x)^{2(k−j)+1}, with deg N ≤ (k+1)². Moreover F(k,∞) = −E(0) = c_k = −1 ≠ 0, where E is the exponential polynomial evaluated at n = 0. Hence deg N = (k+1)² exactly.
- **Hanna's form.** By step 5, x^{k+1} divides N. Writing N = x^{k+1}P(k,x) gives Hanna's form with **deg P(k,x) = k(k+1)**, as conjectured.
- **The leading coefficient.** lead P = c_k · lead(den) = (−1)^{(k+1)²+1} Π_{l=1..k+1} l^{2(k+1−l)+1} = (−1)^k A059332(k+1), using A059332(m) = Π_{i<m} i!(i+1)!. This matches the listed P(1,x) = 3x − 2x² and P(3,x), whose top coefficient is −3456. So Hanna's "equals A059332(k+1)" needs the sign (−1)^k.

## Verification

`scripts/top1000/check_a277410.py` checks the following:

- It runs Hanna's iteration exactly for n ≤ 14 and compares it with the data.
- It computes A_k for k ≤ 5 from (★) and checks the base/degree profile, c_k = −1, and agreement with the iteration.
- For k ≤ 4 it checks that F(k,x)·den is a polynomial of degree (k+1)², divisible by x^{k+1}, with top coefficient (−1)^k A059332(k+1).
- It checks that the result reproduces the listed P(1,x), P(2,x) and P(3,x).
