# A163940 — Bala's explicit formula and row recurrence

**Status:** partial. Bala's conjectural explicit formula (Jul 2013) and his row-polynomial recurrence are proved here. His third observation, that the row polynomials have only real zeros, is still open; it was checked for n ≤ 25.

## Definition used

g(x,m) = Σ_{k≥1} (−1)^{k+1} k^m k! x^k is a formal power series, and E(x) = g(x,−1) = Σ_{k≥1} (−1)^{k+1}(k−1)! x^k. Write θ = x d/dx, so that g(x,m) = θ^{m+1}E. Termwise, θE = 1 − E/x, so for u = 1/x

  θ^{m+1}E = A_m(u) + B_m(u)·E,  with A_{m+1} = −uA_m′ + B_m,  B_{m+1} = −u(B_m′ + B_m),  A_{−1} = 0,  B_{−1} = 1.

The entry's polynomials are M(x,m) = (−1)^m x^m A_m(1/x) and B_m(u) = (−1)^{m+1} Σ_k S2(m+1,k)u^k. The comment's displayed normalization of the E-term is off by a factor x; the M-part matches the data exactly. T(m,k) = [x^k] M(x,m).

## 1. A closed form from the definition

θ^{m+1}E is a power series, so A_m(1/x) cancels the non-positive powers of x in B_m(1/x)E(x). This gives M(x,m) = x^m·\[x^{≤0}](ST(1/x, m)E(x)), where ST(u,m) = Σ_k S2(m+1,k)u^k. Reading off coefficients:

  T(n,k) = Σ_{j=0..k} (−1)^j j! S2(n+1, n+1+j−k).   (1)

## 2. Bala's formula

Expand (1) with S2(n+1, r) = r·S2(n, r) + S2(n, r−1). Shift the index in the second sum; the j = k term of the first sum vanishes because S2(n, n+1) = 0. This leaves

  T(n,k) = S2(n, n−k) + (n−k)·Σ_{j=0..k−1} (−1)^j j! S2(n, n+1+j−k),

which is Bala's conjectured formula.

## 3. Bala's row recurrence

Let r_n(u) = Σ_k T(n,k)u^{n−k}. By (1), r_n = Σ_s S2(n+1, s)φ_s(u), where φ_s(u) = Σ_{j<s} (−1)^j j! u^{s−1−j} and φ_{s+1} = uφ_s + (−1)^s s!.

Put w = e^t − 1. Then P(t) := Σ_n r_n t^{n+1}/(n+1)! = Σ_s φ_s w^s/s!, and ρ := P′ = e^t Σ_s φ_{s+1} w^s/s! = e^t(uP + 1/(1+w)) = 1 + u e^t P. Comparing coefficients in ρ − 1 = u e^t P gives

  r_n = u·Σ_{j=1..n} C(n,j) r_{j−1}   (n ≥ 1).

With x = 1/u, this is R(n,x) = n x^{n−1} + Σ_{k=1..n−1} C(n,k+1) x^{n−k−1} R(k,x); the j = 1 term is the n x^{n−1} term. ∎

Both formulas also agree with Meijer's column g.f.s 1/((1−(n−k)y)·Π_{i≤n−k}(1−iy)), which generated the data.

## Verification

`scripts/top1000/check_a163940.py` checks the following for n ≤ 13:

- the defining Laurent-series identity, termwise;
- the data, against the recursion for A_m;
- formula (1), Bala's formula and the column g.f.s;
- the row recurrence.
