# A336244: the coefficient conjectures for subdivisions of a two-row grid

**Bonus item.** Rank 1352, outside the top 1000.

**Sequence.** A(m, n) counts the subdivisions of the grid with m points in the top row and n in the bottom row (Robeva and Sun, 2020). For (m, n) ≠ (1, 1),

A(m, n) = 2^{m−2}/(n−1)!·Q_n(m),

where Q_n is a monic polynomial of degree n − 1. A336244 lists the coefficients T(n, k) of Q_n(m) in descending powers of m. Also A(m, n) = U(m−1, n−1), where U = A059576 is the summatory Pascal triangle.

**Conjectures (in the entry).**
- (a) T(n, 2) = (n−1)(3n−4)/2.
- (b) T(n, 3) = (n−2)(n−1)(27n² − 97n + 72)/24.
- (c) T(n, 4) = (n−3)(n−2)(n−1)²(27n² − 156n + 208)/48.
- (d) T(n, n−1) = (n−1)!·Σ_{k=1..n−1} C(n−1, k)/k = A103213(n−1).

**Status.** **Proved** (all four).

## Proof

**1. The g.f. of U.** A059576 defines U(a, b) as the sum of all earlier entries in the rectangle 0 ≤ α ≤ a, 0 ≤ β ≤ b (the "parallelogram" of the entry, in U coordinates). Let R(a, b) be the full rectangle sum. Then R = 2U − [a = b = 0]. Since R has g.f. F/((1−x)(1−y)), where F = Σ U(a, b)xᵃyᵇ, we get

F/((1−x)(1−y)) = 2F − 1, so F = (1−x)(1−y)/(1 − 2x − 2y + 2xy).

**2. A closed form for Q_n.** Extract [y^{n−1}] using r = 2(1−x)/(1−2x):
- Σ_a U(a, n−1)xᵃ = (1−x)/(1−2x)·(r^{n−1} − r^{n−2}) = 2^{n−2}(1−x)^{n−1}/(1−2x)ⁿ for n ≥ 2.
- Taking [x^{m−1}] gives

  Q_n(m) = 2^{n−1} Σ_{j=0}^{n−1} C(n−1, j)(−1/2)^j Π_{u=−j}^{n−2−j} (m + u).

  This holds for all m ≥ 1 with (m, n) ≠ (1, 1); the terms with j ≥ m vanish on both sides.

**3. The key identity.** For a polynomial in j written in falling factorials, use

2^{n−1}Σ_j C(n−1, j)(−1/2)^j j^{(r)} = (−1)^r (n−1)^{(r)},

where t^{(r)} denotes the falling factorial t(t−1)⋯(t−r+1). This is Σ_j C(N, j)z^j j^{(r)} = N^{(r)}z^r(1+z)^{N−r} with z = −1/2.

**4. Conjectures (a)–(c).** The coefficient of m^{n−1−s} in Π_{u=−j}^{n−2−j}(m + u) is the elementary symmetric function e_s of the progression −j, …, n−2−j, which is a polynomial in j and n. Hence

T(n, s+1) = Σ_r (−1)^r (n−1)^{(r)}·[j^{(r)}] e_s.

- For s = 1: e_1 = (n−1)(n−2)/2 − (n−1)j, so T(n, 2) = (n−1)(n−2)/2 + (n−1)² = (n−1)(3n−4)/2. This is (a).
- For s = 2 and s = 3 the same computation is done symbolically in the check script: Newton's identities from Faulhaber power sums, then conversion to falling factorials. It gives exactly (b) and (c).

**5. Conjecture (d).** T(n, n−1) is the coefficient of m¹.
- For j ≤ n−2 the product contains the factor m. Its coefficient is the product of the other factors, (−1)^j j!(n−2−j)!.
- For j = n−1 the coefficient is (−1)ⁿ(n−1)!H_{n−1}.

Summing,

T(n, n−1) = (n−1)!·(Σ_{k=1}^{n−1} 2^k/k − H_{n−1}) = (n−1)! Σ_{k=1}^{n−1} (2^k − 1)/k.

Finally, Σ_{k≤N} C(N, k)/k = Σ_{k≤N} (2^k − 1)/k, because both sides increase by (2^N − 1)/N when N − 1 → N; on the left this uses C(N, k) − C(N−1, k) = C(N−1, k−1). ∎

## Check

`scripts/top1000/check_a336244.py` (about 30 s) checks the following:
- the g.f. against the parallelogram definition and the data of A059576;
- the formula for Q_n against A(m, n) and A336244's data;
- the symbolic derivations of (a)–(c) and the falling-factorial identity;
- (d) for n < 14.

## Suggested OEIS edit

Change "Conjectures:" to "Formulas (proved, see link)". Add Q_n(m) = 2^(n-1)*Sum_{j=0..n-1} binomial(n-1,j)*(-1/2)^j*Product_{u=-j..n-2-j} (m+u) and the A059576 g.f. (1-x)(1-y)/(1-2x-2y+2xy).
