#!/usr/bin/env python3
"""A152060: det(xI - C_n) = 2 T_{2n}(sqrt(x)/2) + 2(-1)^n for the Cartan ring matrix C_n, n >= 3 (Bala).
Proof in notes/dec2026b/A152060.md."""
import sympy as sp
import numpy as np

DATA = [int(t) for t in "1,1,-2,1,-4,3,1,-6,9,-4,1,-8,20,-16,4,1,-10,35,-50,25,-4,1,-12,54,-112,105,-36,4,1,-14,77,-210,294,-196,49,-4,1,-16,104,-352,660,-672,336,-64,4,1,-18,135,-546,1287,-1782,1386,-540,81,-4,1,-20,170,-800,2275,-4004,4290,-2640,825,-100,4".split(',')]
x, y = sp.symbols('x y')


def C(n):
    M = sp.zeros(n, n)
    for i in range(n):
        M[i, i] = 2
        if i + 1 < n:
            M[i, i + 1] = M[i + 1, i] = -1
    M[0, n - 1] = M[n - 1, 0] = 1
    return M


rows = {}
for n in range(3, 15):
    cp = sp.expand((x * sp.eye(n) - C(n)).det())
    rhs = sp.expand(2 * sp.chebyshevt(2 * n, y) + 2 * (-1)**n).subs(y, sp.sqrt(x) / 2)
    assert sp.expand(cp - rhs) == 0, n
    rows[n] = [int(c) for c in sp.Poly(cp, x).all_coeffs()]
print("det(xI - C_n) = 2 T_2n(sqrt(x)/2) + 2(-1)^n for 3 <= n <= 14: OK")

# match the listed rows for n >= 3 (rows 1, 2 of the triangle are conventions)
n = 0                                            # row n has n + 1 entries, rows start at n = 0
pos = 0
rowlist = []
while pos < len(DATA):
    rowlist.append(DATA[pos:pos + n + 1])
    pos += n + 1
    n += 1
for n, row in enumerate(rowlist, start=0):
    if n >= 3 and len(row) == n + 1:
        assert row == rows[n], n
print("listed rows n >= 3 agree: OK")

for n in range(3, 31):
    M = np.array(C(n).tolist(), dtype=float)
    ev = np.sort(np.linalg.eigvalsh(M))
    pred = np.sort([2 - 2 * np.cos((2 * j + 1) * np.pi / n) for j in range(n)])
    assert np.allclose(ev, pred, atol=1e-9)
print("eigenvalues 2 - 2cos((2j+1)pi/n), n <= 30: OK")
print("OK")
