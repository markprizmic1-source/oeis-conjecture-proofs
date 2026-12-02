# Check script for the A215041 note: n^delta(n) / disc(minpoly of 2cos(pi/n)).
import sympy as sp
from mpmath import mp, mpf, cos, pi
from math import gcd
mp.dps = 400
x = sp.symbols('x')
def minpoly_2cos(n):
    # 2cos(pi/n) = 2cos(2pi/M), M = 2n; conjugates 2cos(2 pi j/M), gcd(j,M)=1, 0<j<M/2 (plus j=... for M<=2)
    M = 2*n
    if n == 1: return sp.Poly(x + 2, x)
    roots = [2*cos(2*pi*j/M) for j in range(1, M//2 + 1) if gcd(j, M) == 1 and 2*j != M]
    coeffs = [mpf(1)]
    for r in roots:
        new = [mpf(0)]*(len(coeffs)+1)
        for i, c in enumerate(coeffs):
            new[i] += c; new[i+1] -= c*r
        coeffs = new
    ints = [int(mp.nint(c)) for c in coeffs]
    assert all(abs(c - i) < mpf(10)**-100 for c, i in zip(coeffs, ints))
    P = sp.Poly(ints, x)
    assert P.is_irreducible
    return P
def phi(m): return sp.totient(m)
data = [1,2,3,2,5,3,7,2,9,5,11,9,13,7,45,2,17,27,19,25,189,11,23,81,125,13]
def conj(n):
    f = sp.factorint(n)
    delta = phi(2*n)//2
    if len(f) == 1:
        p, k = list(f.items())[0]
        if p == 2: return 2
        return p**((p**(k-1) + 1)//2)
    out = 1
    for p in f:
        if p != 2:
            assert delta % (p-1) == 0
            out *= p**(delta//(p-1))
    return out
for n in range(1, 91):
    P = minpoly_2cos(n)
    d = sp.discriminant(P.as_expr(), x)
    delta = P.degree()
    if n >= 2: assert delta == phi(2*n)//2
    val = sp.Rational(n**delta, d)
    if n <= len(data): assert val == data[n-1], (n, val)
    if n >= 2: assert val == conj(n), (n, val, conj(n))
print('A215041: formula verified for 2 <= n <= 90 (data matches for n <= 26)')
