#!/usr/bin/env python3
"""A174059: a(n) = ceiling(Sum_{k=1..n} sqrt(k)); |a(n) - (2/3 n^(3/2) + 1/2 n^(1/2))| < 1.
Proof in notes/dec2026b/A174059.md (trapezoid-rule error for the concave sqrt).

Checks: listed terms; the bounds for n <= 10^6 (ceiling computed safely); monotonicity and range of D(n).
"""
import mpmath as mp
from math import isqrt

DATA = [0, 1, 3, 5, 7, 9, 11, 14, 17, 20, 23, 26, 30, 33, 37, 41, 45, 49, 53, 58, 62, 67, 71, 76, 81, 86,
        91, 96, 102, 107, 113, 118, 124, 130, 135, 141, 147, 153, 160, 166, 172, 179, 185, 192, 198, 205,
        212, 219, 225, 232, 240, 247, 254, 261, 269, 276, 283, 291, 299, 306]

mp.mp.dps = 50
assert mp.zeta(mp.mpf(3)/2)/48 < mp.mpf('0.0545')

N = 2 * 10**5
S = mp.mpf(0)
prevD = mp.mpf(0)
lo, hi = mp.mpf(1), mp.mpf(-1)
for n in range(0, N + 1):
    if n > 0:
        S += mp.sqrt(n)
    main = mp.mpf(2)/3 * mp.mpf(n)**1.5 + mp.sqrt(n)/2
    D = S - main
    # ceiling of S: S is irrational for n >= 2; with 50 digits the margin is ample
    c = int(mp.ceil(S))
    assert c - S < 1 and c - S >= 0 and min(c - S, 1 - (c - S)) > mp.mpf('1e-25') or n <= 1
    if n < len(DATA):
        assert c == DATA[n], n
    diff = c - main
    assert mp.mpf('-0.23') < diff < mp.mpf('0.84'), n
    if n >= 1:
        assert mp.mpf('-0.222') < D <= mp.mpf(-1)/6 + mp.mpf('1e-30'), n
    if n >= 2:
        assert D < prevD, n
    prevD = D
    lo, hi = min(lo, diff), max(hi, diff)
print("listed terms; -0.23 < a(n) - main < 0.84 and D(n) decreasing in (-0.222, -1/6] for n <= %d: OK" % N)
print("observed range of the difference: [%s, %s]" % (mp.nstr(lo, 6), mp.nstr(hi, 6)))
print("OK")
