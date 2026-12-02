# A136092 — Weiner's sum formula and recurrence for the USp(6) trace moments

**Status:** both of Weiner's conjectures (May 2016) are proved. Open Math Agents has a Lean statement (`statements/oeis-a136092.lean`) but no proof.

a(n) = A138540(2n) = E[tr(A)^{2n}] for A ∈ USp(6). Equivalently, a(n) is the number of 2n-step walks with steps ±e_1, ±e_2, ±e_3 from the origin back to the origin, staying in x ≥ y ≥ z ≥ 0.

- **(W1)** a(n) = Σ_{j=0..n+1} 180(2n)!(2j+2)!(2n−3j+2) / (j!(j+1)!(j+2)!(j+4)!(n−j+1)!(n−j+3)!).
- **(W2)** (n+3)(n+5)(n+6)a(n) − 4(2n−1)(5n²+22n+15)a(n−1) + 36(n−1)(2n−1)(2n−3)a(n−2) = 0 for n ≥ 2.

## Step 1: the e.g.f. as a Bessel determinant

Shift the closed chamber by ρ = (3,2,1) to make it open. The step set is invariant under the hyperoctahedral group B_3 and cannot jump across a wall. The reflection principle (Gessel–Zeilberger 1992; Grabiner–Magyar 1993) then gives

  Σ_m (#walks of length m) t^m/m! = det[ I_{|a−b|}(2t) − I_{a+b}(2t) ]_{a,b=1..3} =: f(t).

The same determinant follows from the Weyl integration formula for USp(6) and Andreief's identity. The check script confirms it against brute-force walk counts up to length 12.

## Step 2: (W2)

Put b(n) = a(n)/(2n)!. Then (W2) is equivalent to

  n(n+3)(n+5)(n+6)b(n) − 2(5n²+22n+15)b(n−1) + 9b(n−2) = 0 for all n ≥ 0

(with b(−1) = b(−2) = 0), i.e. to L g = 0, where g(s) = Σ b(n)s^n and

  L = θ(θ+3)(θ+5)(θ+6) − 2s(5(θ+1)² + 22(θ+1) + 15) + 9s²,  θ = s d/ds.

Since f(t) = g(t²), θ acts as (t/2)d/dt.

Write I_0 = I_0(2t) and I_1 = I_1(2t). Every I_k(2t) is a Q(t)-linear combination of I_0 and I_1, via I_{k+1} = I_{k−1} − (k/t)I_k. So f is a cubic form in I_0 and I_1 with coefficients in Q(t). The derivation D = d/dt acts by D I_0 = 2I_1 and D I_1 = 2I_0 − I_1/t.

Applying L to f and reducing **gives the zero polynomial identically**. Hence (W2) holds for every n ≥ 2. ∎

## Step 3: (W1), by Zeilberger's method

Let F(n,j) be the summand of (W1) and T(j) = 180(2n)!(2j+2)!/(j!(j+1)!(j+2)!(j+4)!(n−j+1)!(n−j+3)!). Then:

- F(n−i,j) = T(j)·r_i(n,j) with r_i rational, and T(j+1)/T(j) = a(j)/b(j), where a(j) = 2(2j+3)(n−j+1)(n−j+3) and b(j) = (j+1)(j+3)(j+5);
- the third-order operator R_Z has coefficients

  c_0 = (n+2)(n+3)(n+4)(n+5)(n+6),
  c_1 = −2(n+2)(n+4)(2n−1)(11n²+48n+25),
  c_2 = 4(n−1)(2n−3)(2n−1)(19n²+78n+68),
  c_3 = −72(n−2)(n−1)(2n−5)(2n−3)(2n−1);

- the certificate is

  x(j) = 9j⁴ − (36n+42)j³ + (44n²+80n+2)j² − (16n³−6n²−180n−178)j − (32n³+168n²+268n+147).

These satisfy a(j)x(j+1) − b(j−1)x(j) = n·Σ_i c_i r_i(n,j). Hence G(j) := b(j−1)x(j)T(j)/n satisfies

  G(j+1) − G(j) = Σ_i c_i F(n−i,j).

G(0) = 0 because b(−1) = 0, and G(j) = 0 for j ≥ n+2. Summing over j shows that W(n) := Σ_j F(n,j) satisfies R_Z for n ≥ 3.

R_Z is a left multiple of the (W2) operator: eliminating a(n) and a(n−1) with (W2) at n and at n−1 reduces R_Z to 0. So a(n) satisfies R_Z as well. The leading coefficient c_0 never vanishes for n ≥ 0, and a(n) = W(n) for n = 0, 1, 2 (namely 1, 1, 3). Therefore a(n) = W(n) for all n. ∎

## Side remark (not an OEIS issue)

The Open Math Agents statement `statements/oeis-a138540.lean` lists the terms 1, 0, 1, 0, 3, 0, 14, 0, 84, … These are USp(4)-type moments, not A138540, which reads 1, 0, 1, 0, 3, 0, 15, 0, 104, …. As written, its `main` theorem is false: E_{USp(6)}[tr⁶] = 5!! = 15.

## Verification

`scripts/top1000/check_a136092.py` checks the following:

- brute-force walk counts against the data;
- the series of the determinant against the data;
- L f = 0 symbolically;
- the Gosper/Zeilberger certificate identity;
- that R_Z reduces to 0 modulo (W2);
- (W1) against the data for n ≤ 17.
