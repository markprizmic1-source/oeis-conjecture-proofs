"""A342645 (rank 2407): T(n,k) = n! [x^k] P_n(x), P_n(x) = number of permutations of x letters with major index n
(x >= n).  By MacMahon and Euler's pentagonal theorem, for x >= n
   P_n(x) = sum_j eps_j C(x-1+n-g_j, n-g_j)   (g_j generalized pentagonal, eps_j = +-1),
so T(n,k) = sum_j eps_j n^(g_j falling) c(n-g_j, k)  (c = unsigned Stirling numbers of the first kind),
and T(n,n-m) = sum_{g_j<=m} eps_j n^(g_j falling) e_{m-g_j}(1..n-g_j-1): degree 2m, leading coeff 1/(2^m m!)."""
import sympy as sp
from math import factorial, comb
from sympy.functions.combinatorial.numbers import stirling
def inv_count(x, n):           # [q^n] prod_{i=1..x} (1+...+q^(i-1))
    poly = [1]
    for i in range(1, x + 1):
        new = [0] * (len(poly) + i - 1)
        for a, v in enumerate(poly):
            for b in range(i): new[a + b] += v
        poly = new[:n + 1]
    return poly[n] if n < len(poly) else 0
X = sp.symbols('x')
def P(n):
    pts = [(x, inv_count(x, n)) for x in range(n, 2 * n + 2)]
    return sp.expand(sp.interpolate(pts, X)) if n > 0 else sp.Integer(1)
pent = []                       # (g, eps) for g up to 60
for k in range(0, 12):
    for s in ([k] if k == 0 else [k, -k]):
        pent.append((s * (3 * s - 1) // 2, (-1) ** abs(s)))
pent.sort()
def T_formula(n, k):
    return sum(e * sp.ff(n, g) * stirling(n - g, k, kind=1, signed=False) for g, e in pent if g <= n)
data = [1,-1,1,-2,-1,1,0,-7,0,1,0,-14,-13,2,1,120,-46,-65,-15,5,1,0,516,-356,-165,-5,9,1,5040,1392,266,-1421,-280,28,14,1,
        0,46320,3772,-5740,-3871,-280,98,20,1,0,215280,212724,-26272,-31437,-7791,126,222,27,1]
rows = []
for n in range(0, 10):
    Pn = P(n)
    for x in range(n, n + 6): assert Pn.subs(X, x) == inv_count(x, n)
    row = [sp.factorial(n) * Pn.coeff(X, k) for k in range(n + 1)]
    assert row == [T_formula(n, k) for k in range(n + 1)], n
    rows += row
assert rows[:len(data)] == data
print("definition (interpolated inversion counts) = pentagonal/Stirling formula = data (n <= 9)")
N = sp.symbols('n')
def e_sym(s, r):    # e_s(1..r) as polynomial in r (via sympy summation of power sums / Newton)
    i = sp.symbols('i', integer=True)
    p = {k: sp.expand(sp.summation(i**k, (i, 1, r))) for k in range(1, s + 1)}
    e = {0: sp.Integer(1)}
    for t in range(1, s + 1):
        e[t] = sp.expand(sum((-1)**(j - 1) * e[t - j] * p[j] for j in range(1, t + 1)) / t)
    return e[s]
claims = {0: sp.Integer(1), 1: (-3*N + N**2)/2, 2: (-2*N + 21*N**2 - 22*N**3 + 3*N**4)/24,
          3: (96*N - 134*N**2 + 13*N**3 + 37*N**4 - 13*N**5 + N**6)/48}
for m in range(0, 7):
    Tm = sp.expand(sum(e * sp.ff(N, g) * e_sym(m - g, N - g - 1) for g, e in pent if g <= m))
    if m in claims: assert sp.expand(Tm - claims[m]) == 0, m
    deg = sp.Poly(Tm, N).degree(); lc = sp.Poly(Tm, N).LC()
    assert deg == 2 * m and lc == sp.Rational(1, 2**m * factorial(m)), (m, deg, lc)
    for n in range(m, 12): assert Tm.subs(N, n) == T_formula(n, n - m)
A290030 = [1,-1,3,-1,15,-3,63,-9,135,-15,99,-9,12285,-945,405,-27,6885,-405]
A053657 = [1,2,24,48,5760,11520,2903040,5806080,1393459200,2786918400]
for m in range(0, 9):
    assert abs(sp.Rational(A290030[m], A053657[m]))   # A053657 has offset 1 == sp.Rational(1, 2**m * factorial(m))
print("T(n,n-m), m <= 3: conjectured polynomials proved; degree 2m and leading coefficient 1/(2^m m!) for m <= 6;"
      " |A290030(m)/A053657(m+1)| = 1/(2^m m!) for m <= 8")
