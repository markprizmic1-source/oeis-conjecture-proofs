#!/usr/bin/env python3
"""Kimberling's Pythagorean approximations (A195500 family): 16 empirical g.f.s proved.
Write-up: notes/dec2026b/pythagorean_approximations.md.

Definition (Moses' program in A195500/A195550): let p/q run over the convergents of
x = r + sqrt(1 + r^2); reduce (p^2 - q^2)/(2pq) to lowest terms b/a; c = sqrt(a^2 + b^2).
Here x = (P + sqrt(D))/Q is a quadratic irrational, so its continued fraction is periodic;
along steps of the period l, p and q satisfy y(k+2l) = T y(k+l) - (-1)^l y(k), and the parity
pattern of (p, q), which fixes the gcd g in {1, 2}, has period dividing 6l. Hence a, b and c
satisfy, for k >= t+1, the recurrence with characteristic polynomial
R(X) = (1 - mu X^L)(1 - s X^L + X^(2L)),  L = 6l,  s = lambda1^(2*6) + lambda2^(2*6),
mu = (det M)^6, where M is the period matrix. Barker's g.f. N/D satisfies the D-recurrence; both
satisfy lcm(R, D), so agreement on the first deg(lcm) + (start) terms proves the identity."""
from math import gcd, isqrt
import sympy as sp

X = sp.symbols('X')


def floor_quad(P, Q, D):
    """floor((P + sqrt(D))/Q) for non-square D, exactly: floor(P + sqrt D) = P + isqrt(D),
    and sqrt(D) is irrational, so (P + sqrt D)/Q is never an integer."""
    s = isqrt(D)
    assert s * s != D
    if Q > 0:
        return (P + s) // Q
    return -((P + s) // (-Q) + 1)


def cf(P, Q, D, n):
    out = []
    for _ in range(n):
        a = floor_quad(P, Q, D)
        out.append(a)
        P = a * Q - P
        Q = (D - P * P) // Q
    return out


def cf_period(P, Q, D):
    seen, seq, i = {}, [], 0
    while (P, Q) not in seen:
        seen[(P, Q)] = i
        a = floor_quad(P, Q, D)
        seq.append(a)
        P = a * Q - P
        Q = (D - P * P) // Q
        i += 1
    t = seen[(P, Q)]
    return seq, t, i - t


def triples(P, Q, D, n):
    c = cf(P, Q, D, n)
    p0, p1, q0, q1 = 1, c[0], 0, 1
    conv = [(p1, q1)]
    for a in c[1:]:
        p0, p1, q0, q1 = p1, a * p1 + p0, q1, a * q1 + q0
        conv.append((p1, q1))
    A, B, C = [], [], []
    for p, q in conv:
        num, den = p * p - q * q, 2 * p * q
        g = gcd(num, den)
        b, a = num // g, den // g
        A.append(a)
        B.append(b)
        h = isqrt(a * a + b * b)
        assert h * h == a * a + b * b
        C.append(h)
    return {'a': A, 'b': B, 'c': C}


JOBS = [  # (entry, x = (P + sqrt D)/Q, which, empirical g.f., first terms, index shift)
    ('A195552', (3, 2, 13), 'c', '-x*(x^5+x^4+5*x^3-1189*x^2-109*x-5)/(x^6-1298*x^3+1)', [5, 109, 1189, 6485, 141481], 0),
    ('A195555', (5, 2, 29), 'c', '-x*(x^5+x^4+13*x^3-18901*x^2-701*x-13)/(x^6-19602*x^3+1)', None, 0),
    ('A195558', (1, 3, 10), 'c', '-x*(x^5+x^4+x^3-25*x^2-13*x-1)/(x^6-38*x^3+1)', None, 0),
    ('A195561', (2, 3, 13), 'c', '-x*(x^9+x^8+x^7+5*x^6+109*x^5-1009*x^4-289*x^3-109*x^2-5*x-1)/(x^10-1298*x^5+1)', None, 0),
    ('A195564', (1, 4, 17), 'c', '-x*(x^5+x^4+x^3-41*x^2-25*x-1)/(x^6-66*x^3+1)', None, 0),
    ('A195567', (5, 4, 41), 'c', '-x*(x^9+x^8+5*x^7+5*x^6+325*x^5-3649*x^4-449*x^3-325*x^2-5*x-5)/(x^10-4098*x^5+1)', None, 0),
    ('A195570', (7, 4, 65), 'c', '-x*(x^5+x^4+5*x^3-241*x^2-17*x-5)/(x^6-258*x^3+1)', None, 0),
    ('A195573', (1, 5, 26), 'c', '-x*(x^5+x^4+x^3-61*x^2-41*x-1)/(x^6-102*x^3+1)', None, 0),
    ('A195612', (4, 5, 41), 'c', '-x*(x^5+x^4+5*x^3-3329*x^2-769*x-5)/(x^6-4098*x^3+1)', None, 0),
    ('A195499', (2, 1, 3), 'a', 'x*(3-x)/(1-3*x-3*x^2+x^3)', None, 0),
    ('A195503', (2, 1, 3), 'b', 'x*(4-x)/(1-4*x+x^2)', None, 0),
    ('A195547', (1, 2, 5), 'a', 'x*(1+4*x+12*x^2-2*x^3+12*x^4+4*x^5+x^6)/(1-17*x^3-17*x^6+x^9)', None, 0),
    ('A195548', (1, 2, 5), 'b', 'x*(3+5*x+8*x^2-12*x^3+20*x^4+x^6-x^7)/(1-17*x^3-17*x^6+x^9)',
     [0, 3, 5, 8, 39, 105, 136, 715, 1869, 2448], 1),   # Barker's g.f. is sum a(n+1) x^n
    ('A195563', (1, 4, 17), 'b', '-x^2*(x^7-x^6-72*x^4+56*x^3-16*x^2-9*x-7)/(x^9-65*x^6-65*x^3+1)', None, 0),
    ('A195568', (7, 4, 65), 'a', 'x*(3*x^6+8*x^5+120*x^4-134*x^3+120*x^2+8*x+3)/(x^9-257*x^6-257*x^3+1)', None, 0),
    ('A195569', (7, 4, 65), 'b', '-x*(x^8-x^7-4*x^6-272*x^5+48*x^4-88*x^3-209*x^2-15*x-4)/(x^9-257*x^6-257*x^3+1)', None, 0),
]

for name, (P, Q, D), which, gf, first, shift in JOBS:
    seq, t, ell = cf_period(P, Q, D)
    M = sp.eye(2)
    for a in seq[t:t + ell]:
        M = M * sp.Matrix([[a, 1], [1, 0]])
    T, det = M.trace(), M.det()
    L = 6 * ell
    s = [2, T]
    for j in range(2, 13):
        s.append(T * s[-1] - det * s[-2])
    R = sp.Poly(sp.expand((1 - det ** 6 * X ** L) * (1 - s[12] * X ** L + X ** (2 * L))), X)
    G = sp.sympify(gf.replace('^', '**'), locals={'x': X})
    num, den = sp.fraction(sp.cancel(G))
    E = sp.lcm(R, sp.Poly(den, X))
    n_check = t + 2 + 3 * L + E.degree() + sp.Poly(num, X).degree() + 12
    vals = triples(P, Q, D, n_check + 3)[which]
    if first:
        assert vals[:len(first)] == first, name
    ser = sp.series(G, X, 0, n_check + 1).removeO()
    assert ser.coeff(X, 0) == 0
    assert all(ser.coeff(X, n) == vals[n - 1 + shift] for n in range(1, n_check + 1)), name
    Rc = R.all_coeffs()[::-1]
    assert all(sum(Rc[j] * vals[k - j] for j in range(len(Rc))) == 0 for k in range(t + 1 + 3 * L, n_check)), name
    print(name, which, 'period', ell, 'checked', n_check, 'terms: g.f. proved' + (' (for a(n+1))' if shift else ''))
