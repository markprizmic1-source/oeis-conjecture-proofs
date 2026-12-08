# Two array observations: A194030/A345347 and A336014

`scripts/dec2026b/short_results_dec8k.py` checks both results.

## A194030 and A345347: column 1 of the Fibonacci interspersion

**The definitions.**

- A194030 is Kimberling's natural interspersion of c = (1, 2, 3, 5, 8, …). Let f(m) = 1 if m ∈ c, and f(m) = 1 + f(m − 1) otherwise (A194029). Row n of the array lists, in increasing order, the m with f(m) = n.
- A345347(n) = F(k + 2) + n, where k is the largest index with F(k) ≤ n (F(0) = 0, F(1) = F(2) = 1).

**The claim.** "Column 1 appears to be A345347" (in A194030), and "Appears to be column 1 of A194030" (in A345347). With the offsets of the two entries, the claim is T(n, 1) = A345347(n − 1).

**Proof.** We find the least m with f(m) = n.

1. Let F(j) be the largest element of c that is ≤ m, with j ≥ 2. Then f(m) = m − F(j) + 1.
2. So f(m) = n iff m = F(j) + n − 1 and m < F(j + 1). The second condition says n − 1 < F(j + 1) − F(j) = F(j − 1), that is, F(j − 1) ≥ n.
3. The least such m comes from the least j. Hence T(n, 1) = F(i + 1) + n − 1, where i = min{i ≥ 1 : F(i) ≥ n}.
4. On the other side, let k be the largest index with F(k) ≤ n − 1. Then F(k + 1) ≥ n, and F(i) < n for every i ≤ k. So i = k + 1.
5. Hence T(n, 1) = F(k + 2) + (n − 1) = A345347(n − 1).

## A336014: subdiagonal 2

**The definition.** T(n, 1) = T(n, 2) = T(n, 3n − 2) = T(n, 3n − 1) = n, and T(n, k) = T(n − 1, k − 2) + T(n − 1, k − 1) for 3 ≤ k ≤ 3(n − 1).

**The claim.** "Subdiagonal 2 is A206268(n+2) for n >= 1 (conjectured)", that is, T(n + 2, n) = A206268(n + 2). Here A206268 counts the compositions with at most one part 1, and has g.f. (1 − x − 2x² + 2x³)/(1 − 2x − x² + 2x³ + x⁴).

**Proof.**

1. **The left part is self-contained.** For k ≤ n + 1 the recurrence only refers to entries with k′ ≤ n′ + 1, and the right boundary k = 3n − 2 lies beyond n + 1 for n ≥ 2. So on k ≤ n + 1, T agrees with the array U defined by U(n, 1) = U(n, 2) = n and U(n, k) = U(n − 1, k − 1) + U(n − 1, k − 2) for k ≥ 3, with U(1, k) = 0 for k ≥ 3.
2. **The g.f. of U.** Summing the recurrence gives

   Σ U(n, k) xⁿ y^k = x·y·(1 + y − x·y) / ((1 − x)²·(1 − x·y − x·y²)).

3. **The diagonals.** Put x = z and y = t/z, and expand 1/(1 − t − t²/z) as Σ_j t^(2j)/(z^j·(1 − t)^(j+1)); this is the expansion that agrees with the original series. Take the coefficient of z^d and write u = t²/(1 − t). The diagonal k = n − d (for any d ≥ −1) then has generating function

   G_d(t) = Σ_k T(k + d, k)·t^k = t·[(d + 1)/(1 − u) + u/(1 − u)²] + (t²/(1 − t))·[(d + 2)/(1 − u) + u/(1 − u)²].

4. **Subdiagonal 2.** For d = 2 this is t(3 − 2t − 3t² − t³)/(1 − t − t²)². That is exactly (A(t) − 1 − t − t²)/t², where A(t) is the g.f. of A206268. So T(n + 2, n) = A206268(n + 2). ∎

**A by-product.** Since 1 − u = (1 − t − t²)/(1 − t), every G_d has denominator dividing (1 − t − t²)² = 1 − 2t − t² + 2t³ + t⁴. This proves the entry's comment that the main diagonal, superdiagonal 1 and all subdiagonals satisfy b(k) = 2b(k−1) + b(k−2) − 2b(k−3) − b(k−4).

**Status: PROVED** (A194030, A345347, A336014).
