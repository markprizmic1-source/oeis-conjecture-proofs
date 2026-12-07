#!/usr/bin/env python3
"""A292178: Sum_{n != 0} (x - a^n)^n / n = -log(1 - x) for |x|, |a| < 1 (Bala).  Proof in notes/dec2026b/A292178.md."""
from fractions import Fraction
from math import comb
import mpmath as mp

for j in range(0, 61):
    for N in range(1, 61):
        assert Fraction(comb(j + N, j), j + N) == Fraction(comb(N + j - 1, j), N)
print("C(j+N,j)/(j+N) = C(N+j-1,j)/N for j, N <= 60: OK")

mp.mp.dps = 45


def S(x, a):
    tot = mp.mpf(0)
    n = 1
    while True:
        t1 = (x - a**n)**n / n
        t2 = (x - a**(-n))**(-n) / (-n)
        tot += t1 + t2
        if abs(t1) + abs(t2) < mp.mpf(10)**(-44) and n > 5:
            break
        n += 1
        assert n < 20000
    return tot


for x, a in [(0.5, 0.5), (0.3, -0.7), (0.9, 0.2), (mp.mpc(0.2, 0.5), mp.mpc(-0.3, 0.4)),
             (mp.mpc(-0.6, -0.1), mp.mpc(0.5, 0.5)), (0.75, 0.9)]:
    x, a = mp.mpmathify(x), mp.mpmathify(a)
    assert abs(S(x, a) + mp.log(1 - x)) < mp.mpf(10)**(-38), (x, a)
print("identity at six complex points, 38 digits: OK")

const = mp.nsum(lambda n: -1 / (n * (mp.mpf(1)/2 - 2**n)**n), [1, mp.inf])
digits = "626636138789436339719224117280962"
assert mp.nstr(const, 34, strip_zeros=False).replace('0.', '')[:30] == digits[:30]
assert abs(const - (mp.log(2) - mp.nsum(lambda n: (mp.mpf(1)/2 - mp.mpf(2)**(-n))**n / n, [1, mp.inf]))) < mp.mpf(10)**(-40)
print("constant digits and log 2 - Sum (1/2 - 2^-n)^n/n: OK")
print("OK")
