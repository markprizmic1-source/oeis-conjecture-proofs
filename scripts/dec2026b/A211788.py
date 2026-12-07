#!/usr/bin/env python3
"""A211788: the row-reversed triangle is the Riordan array (f, g) with
g = x(1+g)/(1-g)^2 (A003169) and f = 1/(1-g) (A003168).  Proof in notes/dec2026b/A211788.md.

Checks:
  1. recurrences (R1), (R2) against direct enumeration of Carlitz's two-line arrays, n <= 7;
  2. the triangle from (R1), (R2) reproduces the listed terms of A211788;
  3. S(m, k) = T(m+1, m+1-k) equals [x^m] f g^k for m <= M;
  4. the Lagrange-inversion closed forms for [x^n] g and [x^n] f, n <= M;
  5. f and g reproduce the listed terms of A003168 and A003169;
  6. T(n, n) = A003168(n-1) (the entry's "A003168(n)" is an index slip).
"""
from itertools import product
from math import comb
from fractions import Fraction

A211788 = [1, 1, 1, 1, 4, 4, 1, 7, 21, 21, 1, 10, 47, 126, 126, 1, 13, 82, 324, 818, 818, 1, 16,
           126, 642, 2300, 5594, 5594, 1, 19, 179, 1107, 4977, 16741, 39693, 39693, 1, 22, 241,
           1746, 9335, 38642, 124383, 289510, 289510, 1, 25, 312, 2586, 15941, 77273, 301630,
           939880, 2157150, 2157150]
A003168 = [1, 1, 4, 21, 126, 818, 5594, 39693, 289510, 2157150, 16348960, 125642146, 976789620,
           7668465964, 60708178054, 484093913917, 3884724864390, 31348290348086,
           254225828706248, 2070856216759478, 16936016649259364]           # offset 0
A003169 = [1, 3, 14, 79, 494, 3294, 22952, 165127, 1217270, 9146746, 69799476, 539464358,
           4214095612, 33218794236, 263908187100, 2110912146295, 16985386737830,
           137394914285538, 1116622717709012, 9113225693455362, 74659999210200292]  # offset 1
M = 40


# 1. direct enumeration of the two-line arrays
def brute(n):
    cnt = {}
    cols = [(a, b) for a in range(1, n + 1) for b in range(1, n + 1)]

    def rec(i, prev, acc):
        if i > n:
            a, b = prev
            if a == b:
                cnt[a] = cnt.get(a, 0) + 1
            return
        for (a, b) in cols:
            if max(a, b) > i:
                continue
            if prev is not None and max(prev) > min(a, b):
                continue
            rec(i + 1, (a, b), acc)
    rec(1, None, None)
    return [cnt.get(k, 0) for k in range(1, n + 1)]


def tri(nmax):
    T = {1: [1]}
    for n in range(1, nmax):
        row = [sum((2 * k - 2 * j + 1) * T[n][j - 1] for j in range(1, k + 1)) for k in range(1, n + 1)]
        row.append(row[-1])                                     # (R2)
        T[n + 1] = row
    return T


T = tri(M + 1)
for n in range(1, 8):
    assert brute(n) == T[n], n
print("(R1), (R2) agree with direct enumeration for n <= 7: OK")

flat = [t for n in range(1, 11) for t in T[n]]
assert flat == A211788
print("triangle reproduces the %d listed terms of A211788: OK" % len(A211788))


# power series mod x^(M+1), exact integers
L = M + 1


def mul(a, b):
    c = [0] * L
    for i, ai in enumerate(a):
        if ai:
            for j in range(L - i):
                c[i + j] += ai * b[j]
    return c


def inv1(a):
    assert a[0] == 1
    b = [1] + [0] * (L - 1)
    for n in range(1, L):
        b[n] = -sum(a[k] * b[n - k] for k in range(1, n + 1))
    return b


# g = x (1+g) / (1-g)^2 by fixed-point iteration
g = [0] * L
for _ in range(L + 1):
    one_m_g = [1] + [-t for t in g[1:]]
    num = [1 + g[0]] + g[1:]
    g = [0] + mul(num, inv1(mul(one_m_g, one_m_g)))[:L - 1]
f = inv1([1] + [-t for t in g[1:]])

# 3. S(m, k) = [x^m] f g^k
col = f[:]
for k in range(0, M + 1):
    for m in range(k, M + 1):
        assert T[m + 1][m - k] == col[m], (m, k)
    col = mul(col, g)
print("S(m, k) = [x^m] f g^k for m <= %d: OK" % M)

# 4. Lagrange closed forms
for n in range(1, M + 1):
    assert n * g[n] == sum(comb(n, k + 1) * comb(2 * n + k - 1, k) for k in range(n))
    assert n * g[n] == sum(comb(n, i) * comb(3 * n - 2 - i, n - 1 - i) for i in range(n))
    assert n * f[n] == sum(comb(n, k) * comb(2 * n + k, k - 1) for k in range(1, n + 1))
print("Lagrange closed forms for g and f, n <= %d: OK" % M)

# 5. data of A003168, A003169
assert f[:len(A003168)] == A003168
assert g[1:len(A003169) + 1] == A003169
print("f, g reproduce the listed terms of A003168 (%d) and A003169 (%d): OK" % (len(A003168), len(A003169)))

# 6. main diagonal
assert all(T[n][n - 1] == f[n - 1] for n in range(1, M + 1))
assert T[3][2] == 4 and A003168[2] == 4 and A003168[3] == 21
print("T(n, n) = A003168(n-1): OK")
print("OK")
