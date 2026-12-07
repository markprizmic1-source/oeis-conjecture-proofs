#!/usr/bin/env python3
"""A129062: diagonals T(d+x, x) = x(x+1)...(x+d) P_d(x), deg P_d = d-1.
The comment's 'for d even, P_d divisible by d-1+x' fails for d = 4, 6, ...;
the true factor is x + d/2.  Proof in notes/dec2026b/A129062.md.
"""
import sympy as sp
from sympy.functions.combinatorial.numbers import stirling

DATA = [1, 0, 1, 0, 2, 1, 0, 6, 6, 1, 0, 26, 36, 12, 1, 0, 150, 250, 120, 20, 1, 0, 1082, 2040, 1230, 300,
        30, 1, 0, 9366, 19334, 13650, 4270, 630, 42, 1, 0, 94586, 209580, 166376, 62160, 11900, 1176, 56,
        1, 0, 1091670, 2562354, 2229444, 952728, 220500, 28476, 2016, 72, 1]
x, z, w = sp.symbols('x z w')
cache = {}


def T(n, k):
    if (n, k) not in cache:
        cache[(n, k)] = sum(stirling(n, i, kind=2) * stirling(i, k, kind=1, signed=False)
                            for i in range(k, n + 1))
    return cache[(n, k)]


assert [T(n, k) for n in range(10) for k in range(n + 1)] == DATA
print("listed terms: OK")

DMAX = 14
for d in range(1, DMAX + 1):
    pts = [(k, T(k + d, k)) for k in range(2 * d + 2)]
    p = sp.expand(sp.interpolate(pts, x))
    assert sp.degree(p, x) == 2 * d
    pre = sp.prod([x + i for i in range(d + 1)])
    Pd, rem = sp.div(sp.Poly(p, x), sp.Poly(pre, x))
    assert rem.is_zero and Pd.degree() == d - 1
    # the polynomial reproduces further diagonal entries
    assert all(p.subs(x, k) == T(k + d, k) for k in range(2 * d + 2, 2 * d + 5))
    if d % 2 == 0:
        assert Pd.eval(-d // 2) == 0
        if d >= 4:
            assert Pd.eval(1 - d) != 0
    if d == 4:
        assert sp.factor(Pd.as_expr()) == sp.factor((x + 2) * (x**2 + 4 * x + 5) / 24)
        assert Pd.eval(-3) == sp.Rational(-1, 12)
print("factorisation, deg P_d = d-1, P_d(-d/2) = 0 (d even), P_d(1-d) != 0 (d even >= 4), d <= %d: OK" % DMAX)

f = -sp.log(2 - sp.exp(z))
phi = sp.log(2 - sp.exp(-w))
import mpmath as mp
for wv in ('0.1', '0.3', '-0.2'):
    wv = mp.mpf(wv)
    assert abs(-mp.log(2 - mp.exp(mp.log(2 - mp.exp(-wv)))) - wv) < mp.mpf('1e-14')
assert sp.simplify(sp.exp(-f.subs(z, phi)) - sp.exp(-w)) == 0   # exact: 2 - (2 - e^-w) = e^-w
assert sp.simplify(phi - (-f.subs(z, -w))) == 0
M = 20
g = sp.series(f / z, z, 0, 2 * M + 1).removeO()
for m in range(1, M + 1):
    assert sp.series(g**(-m), z, 0, 2 * m + 1).removeO().coeff(z, 2 * m) == 0
print("f(phi(w)) = w (exactly after exp, and numerically) with phi(w) = -f(-w); [z^(2m)] g^(-m) = 0 for m <= %d: OK" % M)
print("OK")
