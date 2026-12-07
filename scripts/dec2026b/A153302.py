#!/usr/bin/env python3
"""A153302: A = cm4^2 + sm4^2; (D^(2n-1) f)(1) = a(n) with f = sqrt(x^4-1), D = f d/dx (Bala).
Proof in notes/dec2026b/A153302.md."""
from fractions import Fraction as Fr
from math import factorial
import sympy as sp

DATA = [1, 2, 12, 216, 7056, 368928, 28340928, 3000945024, 419025809664, 74600006164992,
        16492933524114432, 4433180509950990336, 1423737921326106710016, 538417241668323364773888,
        236818870322157143631249408]
L = 60                                          # power series in x to x^L


def mul(a, b):
    c = [Fr(0)] * (L + 1)
    for i, ai in enumerate(a):
        if ai:
            for j in range(L + 1 - i):
                c[i + j] += ai * b[j]
    return c


def integ(a):
    return [Fr(0)] + [a[i] / (i + 1) for i in range(L)]


cm = [Fr(1)] + [Fr(0)] * L
sm = [Fr(0)] * (L + 1)
for _ in range(L + 1):                          # Picard iteration: cm' = sm^3, sm' = cm^3
    cm_new = [Fr(1) + c if i == 0 else c for i, c in enumerate(integ(mul(mul(sm, sm), sm)))]
    sm_new = integ(mul(mul(cm, cm), cm))
    cm, sm = cm_new, sm_new
A = [x + y for x, y in zip(mul(cm, cm), mul(sm, sm))]
c4 = mul(mul(cm, cm), mul(cm, cm)); s4 = mul(mul(sm, sm), mul(sm, sm))
assert all(c4[i] - s4[i] == (1 if i == 0 else 0) for i in range(L + 1))
a = [A[2 * n] * factorial(2 * n) for n in range(L // 2 + 1)]
assert all(A[2 * n + 1] == 0 for n in range(L // 2))
assert [int(t) for t in a[:len(DATA)]] == DATA
A2 = [A[i + 2] * (i + 2) * (i + 1) for i in range(L - 1)]
A3 = mul(mul(A, A), A)
assert all(A2[i] == 2 * A3[i] for i in range(L - 1))
print("cm4^4 - sm4^4 = 1, listed terms, A'' = 2 A^3 (to x^%d): OK" % (L - 2))

y = sp.symbols('y')
Q = 2 * y**3
for n in range(1, 29):
    assert Q.subs(y, 1) == a[n], n
    Q = sp.expand(2 * y**3 * sp.diff(Q, y) + (y**4 - 1) * sp.diff(Q, y, 2))
print("Q_n(1) = a(n) for 1 <= n <= 28: OK")
# direct check of Step 2 with the operator itself for small n
f = sp.sqrt(y**4 - 1)
g = f
for k in range(1, 8):
    g = sp.simplify(f * sp.diff(g, y))
    if k % 2 == 1:
        assert sp.simplify(g.subs(y, 1) - a[(k + 1) // 2]) == 0
print("operator iterates D^(2n-1) f at y = 1 for n <= 4: OK")
print("OK")
