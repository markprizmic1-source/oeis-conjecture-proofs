#!/usr/bin/env python3
"""A207864: stable partitions of the ladder graph; a(n) = (1/e) Sum_{k>=0} (k^2+k+1)^(n-1)/k! (Bala).
Proof in notes/dec2026b/A207864.md."""
import itertools
import sympy as sp

DATA = [1, 4, 34, 500, 10900, 322768, 12297768, 580849872, 33093252880, 2227152575552,
        174131286983712, 15604440074084672, 1584856558077903168, 180712593036822482176,
        22946861101272125055616, 3222156375409363475703040]


def brute(n):
    cells = [(r, c) for r in range(n) for c in range(2)]
    cnt = 0
    def rec(i, vals, mx):
        nonlocal cnt
        if i == len(cells):
            cnt += 1
            return
        r, c = cells[i]
        for v in range(mx + 2):
            if c == 1 and vals[i - 1] == v:
                continue
            if r > 0 and vals[i - 2] == v:
                continue
            rec(i + 1, vals + [v], max(mx, v))
    rec(0, [], -1)
    return cnt


assert [brute(n) for n in range(1, 6)] == DATA[:5]
print("brute-force array counts n <= 5: OK")


def colorings(n, k):
    states = [(a, b) for a in range(k) for b in range(k) if a != b]
    v = {s: 1 for s in states}
    for _ in range(n - 1):
        v = {(c, d): sum(cnt for (a, b), cnt in v.items() if c != a and d != b) for (c, d) in states}
    return sum(v.values())


for n in range(1, 7):
    for k in range(0, 8):
        assert colorings(n, k) == k * (k - 1) * (k * k - 3 * k + 3)**(n - 1), (n, k)
print("chromatic polynomial of the ladder, n <= 6, k <= 7: OK")

m = sp.symbols('m')
for n in range(1, len(DATA) + 1):
    p = sp.Poly(sp.expand((m * m + m + 1)**(n - 1)), m)
    val = sum(c * sp.bell(i) for (i,), c in p.terms())
    assert val == DATA[n - 1], n
print("(1/e) Sum (k^2+k+1)^(n-1)/k! = Sum_i p_i Bell(i) reproduces the %d listed terms: OK" % len(DATA))
print("OK")
