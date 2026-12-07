#!/usr/bin/env python3
"""A061053: a(n) = (n+1)! * Sum_{k=0..n} C(2k,k) B(n-k), B(1) = -1/2.
Claim (R. Israel): for n >= 64, a(n) < 0 iff n == 0 or 1 (mod 4).  Proof in notes/dec2026b/A061053.md.

Checks:
  1. listed terms; sign pattern and non-vanishing for 64 <= n <= 300; a(64) first negative; a(n) > 0 for n < 64;
  2. constants of the estimate for n >= 100;
  3. the bounds (E), (O) dominate the true ratio |rest|/|main| for 100 <= n <= 300.
"""
from fractions import Fraction
from math import comb, factorial, pi
import sympy as sp
import mpmath as mp

NM = 300
DATA = [1, 3, 31, 416, 7316, 158592, 4079832, 121418880, 4102640064, 155127605760, 6488944560000,
        297483185986560, 14831664692912640, 798949604318423040, 46240823333993702400,
        2861614126455843225600, 188557593322666066329600]

B = [Fraction(int(sp.bernoulli(j).p), int(sp.bernoulli(j).q)) for j in range(NM + 1)]
B[1] = Fraction(-1, 2)                                   # convention of the entry


def S(n):
    return sum(comb(2*k, k) * B[n - k] for k in range(n + 1))


a = []
for n in range(NM + 1):
    v = factorial(n + 1) * S(n)
    assert v.denominator == 1
    a.append(v.numerator)
assert a[:len(DATA)] == DATA
assert all(t != 0 for t in a)
assert all(a[n] > 0 for n in range(64)) and a[64] < 0
assert len(str(-a[64])) == 130 and str(-a[64]).startswith("146151619")
assert all((a[n] < 0) == (n % 4 in (0, 1)) for n in range(64, NM + 1))
print("data, non-vanishing, first negative a(64), sign pattern 64 <= n <= %d: OK" % NM)

# 2. constants
mp.mp.dps = 50
r8 = (8*mp.pi)**2
assert r8 / (27*28) < mp.mpf('0.8356')
assert mp.zeta(26) < mp.mpf('1.0000001') and mp.zeta(2) < mp.mpf('1.645')
assert 1/(1 - mp.mpf('0.8356')) * mp.mpf('1.0000001') < mp.mpf('6.09')


def h(m, r):
    return (8*mp.pi)**(2*(m - r)) * mp.factorial(2*r) / mp.factorial(2*m)


m = 50
assert mp.mpf('6.09') * h(m, m - 1) < mp.mpf('0.389')
assert 12 * mp.mpf('1.645') * mp.mpf('0.8356')**(m - 14) * h(m, m - 1) < mp.mpf('0.003')
assert 12 * mp.mpf('1.645') * h(m, 1) < mp.mpf('1e-18')
assert (8*mp.pi)**100 / mp.factorial(100) < mp.mpf('1e-17')
print("constants of the estimate: OK")


# 3. the bounds versus the true ratio
def bound(n):
    m = n // 2
    tail = sum(mp.zeta(2*r) * h(m, r) for r in range(1, m))
    if n % 2 == 0:
        return mp.mpf(9)/16 * (8*mp.pi)**n / mp.factorial(n) + tail
    return mp.mpf(9)/8 * (8*mp.pi)**(2*m) / mp.factorial(2*m) + 2*tail


worst = (0, None)
for n in range(64, NM + 1):
    main = B[n] if n % 2 == 0 else 2*B[n - 1]
    ratio = abs(S(n) - main) / abs(main)
    rf = mp.mpf(ratio.numerator) / ratio.denominator
    if rf > worst[0]:
        worst = (rf, n)
    if n >= 100:
        bd = bound(n)
        assert rf <= bd < mp.mpf('0.8'), n
assert worst[1] == 65 and mp.mpf('0.287') < worst[0] < mp.mpf('0.289')
print("bounds (E), (O) dominate the true ratio for 100 <= n <= %d; worst ratio for n >= 64: %.3f at n = %d: OK"
      % (NM, float(worst[0]), worst[1]))
print("OK")
