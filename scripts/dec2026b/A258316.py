#!/usr/bin/env python3
"""A258316: (n+1)x(k+1) binary arrays whose 2x2 blocks read clockwise are rotations of 0000 or 0011.
T(n,k) = F(n+3) + F(k+3) - 1.  Proof in notes/dec2026b/A258316.md."""
import itertools

DATA = [int(t) for t in "5,7,7,10,9,10,15,12,12,15,23,17,15,17,23,36,25,20,20,25,36,57,38,28,25,28,38,57,91,59,41,33,33,41,59,91,146,93,62,46,41,46,62,93,146,235,148,96,67,54,54,67,96,148,235,379,237,151,101,75,67,75,101,151,237,379,612".split(',')]


def fib(m):
    a, b = 0, 1
    for _ in range(m):
        a, b = b, a + b
    return a


def T(n, k):
    return fib(n + 3) + fib(k + 3) - 1


ALLOWED = set()
for p in ((0, 0, 0, 0), (0, 0, 1, 1)):
    for r in range(4):
        ALLOWED.add(p[r:] + p[:r])


def col_pair_ok(c0, c1):
    """columns c0 (left), c1 (right), each a tuple over the rows"""
    return all((c0[i], c1[i], c1[i + 1], c0[i + 1]) in ALLOWED for i in range(len(c0) - 1))


def brute(R, C):
    cnt = 0
    for bits in itertools.product((0, 1), repeat=R * C):
        cols = [tuple(bits[i * C + j] for i in range(R)) for j in range(C)]
        if all(col_pair_ok(cols[j], cols[j + 1]) for j in range(C - 1)):
            cnt += 1
    return cnt


for R in range(2, 11):
    for C in range(2, 11):
        if R * C <= 20:
            assert brute(R, C) == T(R - 1, C - 1), (R, C)
print("brute force (<= 20 cells): OK")
for R in range(2, 9):
    cols = list(itertools.product((0, 1), repeat=R))
    succ = [[j for j, c in enumerate(cols) if col_pair_ok(b, c)] for b in cols]
    v = [1] * len(cols)
    for C in range(2, 41):
        v = [sum(v[j] for j in succ[i]) for i in range(len(cols))]
        assert sum(v) == T(R - 1, C - 1), (R, C)
print("transfer-matrix counts R <= 8, C <= 40: OK")
anti = [T(i, d - i) for d in range(2, 30) for i in range(1, d)]
assert DATA == anti[:len(DATA)]
print("listed terms (%d): OK" % len(DATA))
for k in range(1, 8):
    assert all(T(n, k) == 2 * T(n - 1, k) - T(n - 3, k) for n in range(4, 40))
    assert all(T(n, n + k) == 2 * T(n - 1, n - 1 + k) - T(n - 3, n - 3 + k) for n in range(4, 40))
print("recurrence a(n) = 2a(n-1) - a(n-3) for rows, columns, diagonals: OK")
print("OK")
