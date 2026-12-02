# A342645: the diagonals of the stable major-index triangle

**Bonus item.** Rank 2407, outside the top 1000. Open Math Agents has a Lean statement of the general conjecture (`oeis-a342645.lean`), but no proof.

**Sequence.** P_n(x) is the number of permutations of x letters with major index n. For x ≥ n this is a polynomial in x, and T(n, k) = n!·[x^k] P_n(x).

**Conjectures (in the entry).**
- T(n, n) = 1.
- T(n, n−1) = (n² − 3n)/2.
- T(n, n−2) = (3n⁴ − 22n³ + 21n² − 2n)/24.
- T(n, n−3) = (n⁶ − 13n⁵ + 37n⁴ + 13n³ − 134n² + 96n)/48.
- In general, T(n, n−m) is a polynomial in n of degree 2m with leading coefficient |A290030(m)/A053657(m+1)|.

**Status.** **Proved** (all of them).

## Proof

**Step 1: a closed form for T(n, k).**
- By MacMahon, the major index is equidistributed with the inversion number, with g.f. Π_{i≤x}(1 − q^i)/(1 − q)^x.
- For x ≥ n, the coefficient of qⁿ does not change if the numerator is replaced by the full Euler product Σ_j ε_j q^{g_j}. Here the g_j are the generalized pentagonal numbers and the ε_j = ±1 are the signs from Euler's pentagonal theorem.
- Hence P_n(x) = Σ_{g_j≤n} ε_j C(x − 1 + n − g_j, n − g_j).
- Expanding the rising factorials with unsigned Stirling numbers c(r, k) of the first kind gives

  T(n, k) = Σ_j ε_j · n^{(g_j)} · c(n − g_j, k),

  where n^{(g)} = n(n−1)⋯(n−g+1) is the falling factorial.

**Step 2: the diagonals.** Since c(r, r − s) = e_s(1, …, r−1),

T(n, n−m) = Σ_{g_j≤m} ε_j · n^{(g_j)} · e_{m−g_j}(1, …, n − g_j − 1).

**Step 3: degree and leading coefficient.**
- Newton's identities express e_s(1..N) through the power sums p_k(N) = Σ_{i≤N} i^k. Each p_k is a polynomial of degree k + 1 in N.
- So e_s(1..r−1) is a polynomial in r of degree 2s. Its top term comes only from p₁^s/s!, which gives leading coefficient 1/(2^s s!).
- The j-th term of Step 2 therefore has degree 2m − g_j in n. Only j = 0 reaches degree 2m.
- Hence T(n, n−m) is a polynomial of degree 2m with leading coefficient 1/(2^m m!), valid for all n ≥ m.

**Step 4: matching A290030/A053657.** The number |A290030(m)/A053657(m+1)| equals 1/(2^m m!): the Nörlund polynomial B_m^{(s)} has leading coefficient (−1/2)^m (Bencherif, Lemma 1, as cited in the OMA statement). The script also checks this for m ≤ 8.

**Step 5: the four explicit formulas.** Expanding Step 2 for m ≤ 3 (only g ∈ {0, 1, 2} enter) gives exactly the four conjectured polynomials. For example, T(n, n−1) = C(n, 2) − n. ∎

## Check

`scripts/top1000/check_a342645.py` checks the following:
- the closed form against the definition (interpolated inversion counts) and the entry's data, for n ≤ 9;
- the symbolic identities for m ≤ 3;
- degree 2m and leading coefficient 1/(2^m m!) for m ≤ 6;
- the A290030/A053657 ratios.

## Suggested OEIS edit

Replace "Conjecture:" and "Conjectures:" by statements, and add the formula T(n,k) = Sum_j eps_j*n!/(n-g_j)!*|Stirling1(n-g_j,k)| (pentagonal g_j).
