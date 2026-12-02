"""A119537 (rank 1677): det of the n X n matrix filled row by row with the first n^2 terms of A000115
(denumerants, g.f. 1/((1-x)(1-x^2)(1-x^5))).  The terms satisfy a linear recurrence of order 8, so all
windows of length n lie in an (at most) 8-dimensional space: the matrix has rank <= 8 and a(n) = 0 for n >= 9.
a(8) = 0 by direct computation."""
import sympy as sp
N = 200
q = [0] * N
for a in range(N):
    for b in range(0, N, 2):
        for c in range(0, N, 5):
            if a + b + c < N: q[a + b + c] += 1
# q(k) = number of solutions of a + b + c = k with b even, c multiple of 5  <->  1/((1-x)(1-x^2)(1-x^5))
x = sp.symbols('x')
s = sp.series(1 / ((1 - x) * (1 - x**2) * (1 - x**5)), x, 0, 40).removeO()
assert [s.coeff(x, k) for k in range(40)] == q[:40]
data = [1, 0, -3, -3, 0, -54, 343, 0]
dets = []
for n in range(1, 13):
    M = sp.Matrix(n, n, lambda i, j: q[n * i + j])        # first n^2 terms, row by row (A000115(0..n^2-1))
    dets.append(M.det())
    assert M.rank() <= 8
assert dets[:8] == data and all(d == 0 for d in dets[7:])
# the recurrence of order 8: coefficients of (1-x)(1-x^2)(1-x^5)
c = sp.Poly(sp.expand((1 - x) * (1 - x**2) * (1 - x**5)), x).all_coeffs()[::-1]
assert all(sum(c[i] * q[k - i] for i in range(9)) == 0 for k in range(8, N))
print("A119537: dets", dets, "; rank <= 8 for all n, so a(n) = 0 for n >= 9; a(8) = 0 computed")
