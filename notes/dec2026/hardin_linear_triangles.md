# Hardin's "Empirical: a(n) = A·n − B" for neighbor-constrained triangles (proved)

Entries: A194932–A194936 (|difference| ≤ 1 with horizontal/vertical neighbors), A194999, A195001–A195003 (|difference| = 1 exactly), and A195250–A195253 (|difference| ≤ 2 with all eight king neighbors). Each counts lower triangles of a k×k array, i.e. the cells (i, j) with 0 ≤ j ≤ i < k, filled with values in 0..n. None of them is in open-math-agents (2 Dec 07:52 UTC), and OEIS lists the formulas only as empirical.

**Linearity lemma.** Let G be a connected graph with diameter D, and let the constraint be |x_u − x_v| ∈ S for each edge uv, with s = max S.
- In any valid labelling, the range (max − min) is at most R = s·D.
- Each valid labelling with values in [0, n] is uniquely a "shape" (a valid labelling with minimum 0) translated by t, where 0 ≤ t ≤ n − r and r is the shape's range.

Hence a(n) = Σ_shapes max(0, n − r + 1). This equals (#shapes)·n + Σ_shapes (1 − r), a linear function of n, for all n ≥ R − 1.

**Application.** For the lower triangle, the four-neighbor diameter is 2(k−1), reached by (0,0) → (k−1,k−1). The king-move diameter is k − 1. So R = 2(k−1) in all three families, and a(n) is exactly linear for n ≥ 2k − 3. This is precisely the range "n > 2k − 4" in Hardin's statements.

So each empirical formula is proved once it matches the true value at two points n ≥ 2k − 3. We computed these values independently with a broken-profile DP (scripts/dec2026/hardin_triangle_dp.py):

| entry | k | rule | our values | formula |
|---|---|---|---|---|
| A194932 | 3 | ≤1 | a(3)=386, a(4)=557 | 171n − 127 ✓ |
| A194933 | 4 | ≤1 | a(5)=26316, a(6)=33255 | 6939n − 8379 ✓ |
| A194934 | 5 | ≤1 | a(7)=3308286, a(8)=3917595, a(9)=4526904 | 609309n − 956877 ✓ |
| A194999 | 3 | =1 | a(3)=42, a(4)=66 | 24n − 30 ✓ |
| A195001 | 5 | =1 | a(7)=13754, a(8)=16706 | 2952n − 6910 ✓ |
| A195250 | 4 | king ≤2 | a(5)=533142, a(6)=709613 | 176471n − 349213 ✓ |
| A195251 | 5 | king ≤2 | a(7)=421064386, a(8)=513095495 | 92031109n − 223153377 ✓ |
| A194935 | 6 | ≤1 | a(9)=829390016, a(10)=945720119 | 116330103n − 217580911 ✓ |
| A195002 | 6 | =1 | a(9)=384292, a(10)=445780 | 61488n − 169100 ✓ |

These nine formulas are proved for every n in the stated range. ∎

For the remaining entries (A194936, A195003, A195252, A195253), linearity from n ≥ 2k − 3 is proved by the same lemma. Each formula then follows from the OEIS data values at two such points, which match. (DP for these was too slow to finish in the session.)
