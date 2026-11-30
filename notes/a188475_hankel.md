# A188475: the Hankel transform of A137398(n+1) is (2n³+3n²+n+3)/3

**Not new.** A sorry-free Lean proof already exists in [lefttosolve2/open-math-agents](https://github.com/lefttosolve2/open-math-agents) (`proofs/oeis-a188475.lean`). It was adapted from The Omega Institute's [trureturing](https://github.com/The-Omega-Institute/trureturing) (`CatalanPowerHankel/BarryA188475.lean`) and uses orthogonal polynomials and a Gram-matrix cofactor. We found it after finishing our proof. Below is an independent proof that gives the explicit J-fraction. We make no priority claim.

## Statement
Let s_n = A137398(n+2), so s = 1, 2, 7, 22, 74, 252, … Its g.f. is
G(x) = 2/(1 − 2x − 4x² + √(1−4x)).
Put H_n = (2n³+3n²+n+3)/3 and H_{−1} = 1. Then det(s_{i+j})_{0≤i,j≤n} = H_n.

## Proof
1. With C the Catalan g.f., √(1−4x) = 1 − 2xC and xC² = C − 1, so
   G = (C − 1 − 2x) / (x(4x²+4x−1)).
2. We claim G has the J-fraction
   G = 1/(1 − b₀x − λ₁x²/(1 − b₁x − λ₂x²/(…))), where:
   - b_k = 2(4k⁶ + k⁴ + 12k³ − 5k² − 12k + 9)/(9 H_{k−1}H_k);
   - λ_k = H_k H_{k−2}/H_{k−1}², so λ₁ = 3.
3. Define the tails explicitly. For m ≥ 1, let κ = m−1, h = H_κ and h' = H_{κ+1}. Set
   T_m = [h³C − h(4κ(κ+1)x² + β_κ x + h²)] / [h' x (4κ²x² + δ_κ x + H_{κ−1}H_κ)],
   where β_κ = 2(2κ⁴+4κ³+κ²−7κ−3)/3 and δ_κ = 4κ(κ³−κ−3)/3.
   - Each T_m is a power series: its numerator vanishes at x = 0 and H_{κ−1}H_κ ≠ 0.
   - The identity (1 − b_k x − λ_{k+1}x² T_{k+1})·T_k = 1 holds in ℚ(k,x)[C]/(xC² − C + 1) as an identity of rational functions in k. The script checks this symbolically.
   - Base case: (1 − 2x − 3x²T₁)·G = 1.
   - Since H_k > 0 for all integers k ≥ −1, the identity holds for every k ≥ 1.
4. So G equals the J-fraction coefficientwise. By Heilermann's formula, det(s_{i+j})_{0..n} = Π_{i=1}^{n} λ_i^{n+1−i}. Since λ_i = H_i H_{i−2}/H_{i−1}², this product telescopes to H_n (using H_{−1} = H_0 = 1). ∎

## Checks
`scripts/a188475.py` runs the symbolic identity, the base case, and the J-fraction against 60 coefficients of G.
