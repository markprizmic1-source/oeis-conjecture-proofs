# Check script for the A348567 note (fully symmetric recurrent sandpiles on the n x n grid).
from mpmath import mp, mpf, cos, pi, nint, sqrt
mp.dps = 80
a_data = [1,4,2,32,12,832,232,69632,14416,18719744,2876576,16158392320]
# b(n) = A348566(n,n): diagonal of the triangle 1; 1,4; 1,3,2; 1,14,7,128; 1,11,5,71,36; ...
tri = [1,1,4,1,3,2,1,14,7,128,1,11,5,71,36,1,52,18,1358,539,43264,1,41,13]
b_data = []; idx = 0
for m in range(0, 6):
    row = tri[idx: idx + m + 1]; idx += m + 1
    if len(row) == m + 1: b_data.append(row[-1])
lam = lambda n, h, k: 4 - 2*cos(h*pi/(n+1)) - 2*cos(k*pi/(n+1))
def a_prod(n):
    odd = range(1, n + 1, 2); P = mpf(1)
    for h in odd:
        for k in odd:
            if h <= k: P *= lam(n, h, k)
    return P
def b_prod(n):
    odd = range(1, n + 1, 2); P = mpf(1)
    for h in odd:
        for k in odd: P *= lam(n, h, k)
    return P
A030451 = lambda n: 3*((n + 1)//2) - n
for n in range(0, 12):
    A = a_prod(n); assert abs(A - a_data[n]) < mpf(10)**-40, (n, A)
for n in range(0, len(b_data)):
    B = b_prod(n); assert abs(B - b_data[n]) < mpf(10)**-40, (n, B)
for n in range(0, 40):
    A = a_prod(n); B = b_prod(n)
    assert abs(A*A - B*2**A030451(n)) < mpf(10)**-30 * A*A, n
# A030451 data check
assert [A030451(n) for n in range(12)] == [0,2,1,3,2,4,3,5,4,6,5,7]
# brute-force check of a(n) as det of the folded (D4-symmetrized) reduced Laplacian for n <= 12
import sympy as sp
def folded_det(n):
    cells = [(i, j) for i in range(n) for j in range(n)]
    def orb(c):
        i, j = c; s = set()
        for (x, y) in [(i, j), (j, i)]:
            for (u, v) in [(x, y), (n-1-x, y), (x, n-1-y), (n-1-x, n-1-y)]: s.add((u, v))
        return frozenset(s)
    orbits = sorted({orb(c) for c in cells}, key=lambda o: min(o))
    index = {o: t for t, o in enumerate(orbits)}
    M = sp.zeros(len(orbits), len(orbits))
    for o in orbits:
        v = min(o); r = index[o]
        M[r, r] += 4
        for (di, dj) in ((1,0),(-1,0),(0,1),(0,-1)):
            w = (v[0]+di, v[1]+dj)
            if 0 <= w[0] < n and 0 <= w[1] < n: M[r, index[orb(w)]] -= 1
    return M.det() if len(orbits) else 1
for n in range(0, 12):
    assert folded_det(n) == a_data[n], n
print('A348567: product formula, folded-Laplacian determinant and a(n)^2 = b(n)*2^A030451(n) verified (n < 40 numerically)')
