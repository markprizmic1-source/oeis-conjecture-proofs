# A334596 — rotationally symmetric XOR-triangles

**Status:** the conjectured formula is proved. It reads a(1) = 2; a(n) = 0 if n = 2^k + 1; otherwise a(n) = 2^{A008611(n−4)}.

## Setup

Index the cells of a side-n triangle by (a,b,c) ≥ 0 with a + b + c = n−1. Here a is the row, the top row is a = 0, x_b = v(0, b, n−1−b), and the corners are Z^{n−1} (top-left), Y^{n−1} (top-right) and X^{n−1} (bottom). The XOR rule says v(a+1,b,c) + v(a,b+1,c) + v(a,b,c+1) = 0 for every a+b+c = n−2. This rule is symmetric under permuting the coordinates.

Identify v with the linear functional X^aY^bZ^c ↦ v(a,b,c) on degree-(n−1) forms over GF(2). The XOR rule says exactly that v kills (X+Y+Z)·Poly_{n−2}. So the space of XOR-triangles is W = Q^*, where

  Q = Poly_{n−1}/(X+Y+Z)Poly_{n−2} ≅ GF(2)[X,Y]_{d},  d = n−1  (set Z = X+Y).

The 120° rotation is the cyclic substitution τ: X→Y→Z→X. On Q it acts as (X,Y) ↦ (Y, X+Y), a linear map of order 3.

## Theorem

Let V_n be the set of rotationally symmetric triangles, that is, τ-invariant v. Then:

1. dim V_n = #{0 ≤ i ≤ d : i ≡ 2d (mod 3)} = A008611(d);
2. the top-left entry x_0 is not identically zero on V_n iff d is not a power of 2 (d ≥ 1).

So for n ≥ 2, a(n) = #{v ∈ V_n : x_0 = 1} is 0 when n−1 is a power of 2, and 2^{A008611(n−1)−1} = 2^{A008611(n−4)} otherwise. This uses A008611(m) = A008611(m−3) + 1. For n = 1, both 0 and 1 count, so a(1) = 2.

**Proof.**

1. **The dimension.** V_n = (Q^*)^τ, which is the dual of the coinvariants Q/(τ−1)Q. Since |⟨τ⟩| = 3 is odd, Q = Q^τ ⊕ (τ−1)Q, so dim V_n = dim Q^τ. Over GF(4), the substitution has eigenvectors U and W with eigenvalues ω and ω². The monomial U^iW^{d−i} is then multiplied by ω^{i+2(d−i)} = ω^{2d−i}. So the invariants are spanned by the monomials with i ≡ 2d (mod 3). Their number is A008611(d): it is 1, 0, 1 for d = 0, 1, 2 and grows by 1 when d increases by 3. Extending the field does not change the dimension.

2. **The corner.** For v ∈ V_n, the corner value v(Z^d) depends only on the class of Z^d in the coinvariants. Averaging (1+τ+τ²) identifies the coinvariants with Q^τ, since 3 = 1 in GF(2). So the corner functional is non-zero on V_n iff X^d + Y^d + Z^d ≠ 0 in Q, i.e. iff (X+Y)^d ≠ X^d + Y^d over GF(2). By Lucas' theorem, binom(d,i) is even for all 0 < i < d exactly when d is a power of 2. ∎

The impossibility for n = 2^k + 1 also has a one-line check. The bottom vertex is Σ_j binom(2^k, j) x_j = x_0 + x_{n−1}, which must equal the corners x_0 = x_{n−1} = 1. That is impossible.

## Verification

`scripts/top1000/check_a334596.py` checks the following:

- the 56 listed terms;
- brute force over all top rows for n ≤ 16;
- for n ≤ 70, GF(2) linear algebra on ρ − I (the fixed-space dimension equals A008611(n−1), and the corner functional is non-zero iff n−1 is not a power of 2).
