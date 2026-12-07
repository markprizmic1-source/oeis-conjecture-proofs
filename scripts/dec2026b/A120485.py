#!/usr/bin/env python3
"""A120485: a(n) = Sum_{k=1..n} (-1)^(k+n) k^n ~ (e/(e+1)) n^n, with |a(n)/n^n - e/(e+1)| <= 3/n (n >= 2).
Proof in notes/dec2026b/A120485.md."""
from fractions import Fraction
import mpmath as mp

DATA = [1, 1, 3, 20, 190, 2313, 34461, 607408, 12360636, 285188825, 7356173275, 209762134236,
        6552069616170, 222481706868337, 8159714626124985, 321456928026650816, 13538204870285608696,
        606979028986115413329]


def a(n):
    # the k = 0 term counts as 0^0 = 1 when n = 0 (the entry has a(0) = 1)
    return sum((-1)**(k + n) * k**n for k in range(0, n + 1))


assert [a(n) for n in range(len(DATA))] == DATA
print("listed terms: OK")
mp.mp.dps = 50
E = mp.e / (mp.e + 1)
assert mp.e*(mp.e + 1)/(mp.e - 1)**3 < mp.mpf('1.993')
assert 2/(1 - mp.exp(-1)) < mp.mpf('3.17')
assert all(mp.mpf('3.17')*mp.exp(-mp.mpf(n)/2) < mp.mpf(1)/n for n in range(6, 200))
worst = 0
for n in range(2, 2001):
    err = abs(mp.mpf(a(n)) / mp.mpf(n)**n - E)
    assert err <= mp.mpf(3)/n, n
    worst = max(worst, err*n)
print("|a(n)/n^n - e/(e+1)| <= 3/n for 2 <= n <= 2000 (max n*error = %s): OK" % mp.nstr(worst, 4))
print("OK")
