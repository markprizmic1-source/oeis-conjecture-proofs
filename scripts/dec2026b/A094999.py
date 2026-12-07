#!/usr/bin/env python3
"""A094999: a(n) = floor(12^n/11^n). The comment's a(n) = floor(2^(n/8)) fails at n = 35 and for all n >= 49.
See notes/dec2026b/A094999.md."""
from fractions import Fraction


def a(n):
    return 12**n // 11**n


def floor_2_n_over_8(n):
    # largest m with m^8 <= 2^n
    lo, hi = 0, 2**(n // 8 + 1)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid**8 <= 2**n:
            lo = mid
        else:
            hi = mid - 1
    return lo


fails = [n for n in range(0, 2001) if a(n) != floor_2_n_over_8(n)]
assert all(a(n) == floor_2_n_over_8(n) for n in range(35))
assert fails[0] == 35 and a(35) == 21 and floor_2_n_over_8(35) == 20
assert [n for n in fails if n < 45] == [35, 37, 38, 41, 43]
assert all(n in fails for n in range(45, 2001))
import mpmath as mp
mp.mp.dps = 50
d = lambda n: mp.mpf(12)**n / mp.mpf(11)**n - mp.mpf(2)**(mp.mpf(n) / 8)
assert d(47) > 1 > d(46) and mp.mpf(1)/11 > mp.mpf(2)**(mp.mpf(1)/8) - 1
assert Fraction(12, 11)**8 > 2
print("agree for n <= 34; first failure n = 35 (21 vs 20); failures below 45:", [n for n in fails if n < 45])
print("d(47) > 1 > d(46); a(n) differs from floor(2^(n/8)) for 45 <= n <= 2000: OK")
print("OK")
