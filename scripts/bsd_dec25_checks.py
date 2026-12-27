"""Numerical checks for notes/bsd_dec25_four_consequences.md.
Requires cypari2, sympy, mpmath.  Run: python3 bsd_dec25_checks.py"""
import math
from collections import defaultdict
import cypari2
import mpmath as mp
from sympy import factorint, jacobi_symbol

pari = cypari2.Pari()
pari.allocatemem(10**9)
pari.default("realprecision", 40)
mp.mp.dps = 30


def sqf(n):
    return all(e == 1 for e in factorint(n).values())


def sixfree(k):
    return all(e < 6 for e in factorint(abs(k)).values())


def rootno(coeffs):
    return int(pari.ellrootno(pari.ellinit(coeffs)))


# 1. Mahler measures m(x+1/x+y+1/y+k) via Jensen's formula
def mahler_k(k):
    def inner(t):
        c = k + 2 * mp.cos(t)
        if abs(c) <= 2:
            return mp.mpf(0)
        return mp.log((abs(c) + mp.sqrt(c * c - 4)) / 2)
    x = (2 - k) / mp.mpf(2)
    pts = [0, mp.acos(x), mp.pi] if abs(x) <= 1 else [0, mp.pi]
    return mp.quad(inner, pts) / mp.pi


def lprime0(coeffs, N):
    return N / (4 * pari.Pi() ** 2) * pari.lfun(pari.ellinit(coeffs), 2)


print("m(P_1) =", mahler_k(1), " L'(E15,0) =", lprime0([1, 1, 1, -10, -10], 15))
print("m(P_3) =", mahler_k(3), " 2L'(E21,0) =", 2 * lprime0([1, 0, 0, -4, -1], 21))


# 1'. Three-variable: m((1+x)(1+y)+z) = -2 L'(E15,-1)   (Brunault)
def mahler_3var():
    def inner(a):
        c = 4 * mp.cos(a / 2)
        if c <= 1:
            return mp.mpf(0)
        return mp.quad(lambda b: mp.log(c * mp.cos(b / 2)), [0, 2 * mp.acos(1 / c)])
    return mp.quad(inner, [0, 2 * mp.acos(mp.mpf(1) / 4)]) / mp.pi ** 2


print("m((1+x)(1+y)+z) =", mahler_3var(), " -2L'(E15,-1) =",
      -2 * pari.lfun(pari.ellinit([1, 1, 1, -10, -10]), -1, 1))


# 2. Sha of congruent-number curves
def count(n, a, b, c):
    cnt = 0
    for x in range(-math.isqrt(n // a) - 1, math.isqrt(n // a) + 2):
        r = n - a * x * x
        if r < 0:
            continue
        for y in range(-math.isqrt(r // b) - 1, math.isqrt(r // b) + 2):
            s = r - b * y * y
            if s < 0 or s % c:
                continue
            z = math.isqrt(s // c)
            if z * z == s // c:
                cnt += 1 if z == 0 else 2
    return cnt


bad = tested = 0
for n in range(1, 1500):
    if not sqf(n):
        continue
    E = pari.ellinit([0, 0, 0, -n * n, 0])
    L1 = pari.lfun(E, 1)
    if abs(float(L1)) < 1e-10:
        continue
    sha = float(L1 / pari.ellbsd(E))
    if n % 2:
        a, m = count(n, 2, 1, 8) - 2 * count(n, 2, 1, 32), n
    else:
        a, m = count(n // 2, 4, 1, 8) - 2 * count(n // 2, 4, 1, 32), n // 2
    tested += 1
    bad += abs(sha - (a / 2 ** (len(factorint(m)) + 1)) ** 2) > 1e-6
print("Sha formula: tested", tested, "mismatches", bad)

# 3. theta-congruent root numbers depend on n mod 24
P3 = {6, 10, 11, 13, 17, 18, 21, 22, 23}
P23 = {5, 9, 10, 15, 17, 19, 21, 22, 23}
bad = 0
for n in range(1, 10001):
    if not sqf(n):
        continue
    bad += (rootno([0, 2 * n, 0, -3 * n * n, 0]) == -1) != (n % 24 in P3)
    bad += (rootno([0, -2 * n, 0, -3 * n * n, 0]) == -1) != (n % 24 in P23)
print("theta-congruent classes: mismatches", bad)

# 4. Mordell curves
E3 = {0: {1: -1, 2: -1, 4: -1, 5: 1, 7: 1, 8: -1}, 1: {1: 1, 2: -1, 4: 1, 5: -1, 7: 1, 8: -1},
      2: {1: 1, 2: -1, 4: 1, 5: -1, 7: 1, 8: -1}, 3: {1: -1, 2: 1, 4: 1, 5: -1, 7: -1, 8: -1},
      4: {1: -1, 2: 1, 4: -1, 5: 1, 7: -1, 8: 1}, 5: {1: -1, 2: 1, 4: -1, 5: 1, 7: -1, 8: 1}}


def split(k, p):
    v = 0
    while k % p == 0:
        k //= p
        v += 1
    return v, k


def mordell_w(k):
    v2, u2 = split(k, 2)
    v3, u3 = split(k, 3)
    e2 = -1 if (u2 % 4 == 1 and v2 in (1, 3, 4, 5)) else 1
    e3 = E3[v3][u3 % 9]
    s = 1
    for p, v in factorint(abs(k)).items():
        if p >= 5:
            s *= jacobi_symbol(-1, p) if v % 2 else jacobi_symbol(-3, p)
    return -e2 * e3 * s


bad = tot = 0
for k in range(-110000, 110001):
    if k == 0 or not sixfree(k):
        continue
    tot += 1
    bad += mordell_w(k) != rootno([0, 0, 0, 0, k])
print("Mordell criterion: tested", tot, "mismatches", bad)
