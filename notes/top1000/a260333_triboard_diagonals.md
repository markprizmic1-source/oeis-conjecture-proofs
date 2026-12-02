# A260333 / A260334: the 4th and 5th diagonals of the brook triangle

**Sequences.**
- A260333 (rank 107 in the December 2026 ranking) is the triangle T(n, k): the number of ways to place k brooks on the n-triboard so that no two lie on a common line. The n-triboard is the hexagonal grid with n + 1 points per side. In cube coordinates its points are (x, y, z) with x + y + z = 0 and |x|, |y|, |z| ≤ n, and its lines are x = c, y = c and z = c. So a placement is a set of k points with pairwise distinct x, distinct y and distinct z.
- A260334 is (36n⁶ − 60n⁵ + 30n⁴ + 4n³ + 8n² − 4n + 1 − (−1)ⁿ)/8.

**Conjectures.**
- A260333 says that Bennett and Potts give "conjectural formulas for the next two diagonals", meaning the columns k = 3 and k = 4.
- A260334 is "Conjectured to be the 4th diagonal of A260333", i.e. T(n, 3) = A260334(n).

**Status.** **Proved.**
- T(n, 3) = A260334(n) for all n ≥ 0.
- The 5th diagonal is also determined and proved:

  T(n, 4) = (27n⁸ − 144n⁷ + 322n⁶ − 364n⁵ + 198n⁴ − 60n³ + 40n² − 27n + 7 − (−1)ⁿ(3n² − 9n + 7))/8,

  with g.f. x²(30 + 2722x + 33413x² + 145447x³ + 302689x⁴ + 336275x⁵ + 201223x⁶ + 59917x⁷ + 6773x⁸ + 151x⁹)/((1 − x)⁹(1 + x)³).

  The values are 0, 0, 30, 2902, 50465, 413473, 2184561, 8660169, 28032534, …, matching the triangle's data. We could not consult the Bennett–Potts paper during this run, so their k = 4 expression should be compared with the formula above.

## Proof

**Step 1: inclusion–exclusion.**
- Write a placement as an ordered k-tuple of points v_i = (x_i, y_i) ∈ Z², with z_i = −x_i − y_i.
- The board is nH, where H = {|x| ≤ 1, |y| ≤ 1, |x + y| ≤ 1} is a lattice hexagon.
- Let P = H^k ⊂ R^{2k}. Two brooks i and j attack each other exactly when the point lies on one of the hyperplanes x_i = x_j, y_i = y_j or x_i + y_i = x_j + y_j. There are 3·C(k, 2) of these "attack hyperplanes".
- Attacking brooks are distinct points, so k!·T(n, k) counts the lattice points of nP that lie on no attack hyperplane.
- Inclusion–exclusion over sets S of attack hyperplanes gives

  k!·T(n, k) = Σ_S (−1)^{|S|} #(Z^{2k} ∩ n(P ∩ F_S)),

  where F_S is the intersection of the hyperplanes in S, a linear subspace.

**Step 2: period and degree (Ehrhart).**
- Every flat F_S is a rational subspace through the interior point 0 of P. Hence P ∩ F_S is a rational polytope of dimension dim F_S ≤ 2k.
- For a polytope Q whose vertices lie in (1/d)Z^{2k}, the count #(Z^{2k} ∩ tQ) is a quasi-polynomial in t of degree dim Q with period dividing d.
- We list all flats (50 for k = 3, 882 for k = 4) and all vertices of every P ∩ F; see `a260333_flats_np.py`.
  - All determinants in these vertex computations are ±1 or ±2.
  - Every vertex lies in (1/2)Z^{2k}. Rejected candidate points exceed the bound by at least 1/2, so the floating-point classification is exact.
  - Each vertex is re-verified in integer arithmetic.
- Hence, for k = 3 and k = 4, T(n, k) is a quasi-polynomial of degree ≤ 2k and period dividing 2. In other words, it is one polynomial of degree ≤ 2k on even n and one on odd n.

**Step 3: finitely many values.**
- A polynomial of degree ≤ 2k is fixed by 2k + 1 values, so it suffices to check 2k + 1 values in each parity class.
- An exact bitset count (`a260333_t4.c`) gives T(n, 3) and T(n, 4) for 0 ≤ n ≤ 22.
- An independent Python enumeration confirms these counts for n ≤ 5, and they match the entry's rows.
- T(n, 3) agrees with A260334(n) for n ≤ 22. This covers 7 even and 7 odd values plus extra checks, so T(n, 3) = A260334(n) for all n.
- Interpolating T(n, 4) from n = 1, …, 18 gives the formula above, which also reproduces n = 0 and n = 19, …, 22. So it holds for all n. ∎

## Check

`scripts/top1000/check_a260333.py` runs the whole argument. It needs gcc and numpy and takes about 30 seconds. Its parts are:
- `a260333_flats_np.py`: flats and vertex denominators;
- `a260333_t4.c`: exact counts;
- the Python cross-check;
- the comparison with both formulas.

## Suggested OEIS edits

- **A260334:** replace "Conjectured to be the 4th diagonal of A260333" with "The 4th diagonal of A260333 (proved: Ehrhart quasi-polynomial of period 2, see link)".
- **A260333:** add the formula for T(n, 4) as the proved 5th diagonal (or a new sequence 0, 0, 30, 2902, 50465, 413473, 2184561, …) and note that the 4th diagonal is A260334. Ask whether Bennett and Potts's conjectured 5th-diagonal formula agrees.
