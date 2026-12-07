"""A007114: e.g.f. (1-x)^x.  Claim: a(n) > 0 for all n > 9.
Proof (see notes/A007114.md):  c_n = a(n)/n! = M_n + E_n with
  M_n = (1/pi) * int_0^1 s^(1+s) sin(pi s) (1+s)^(-n-1) ds  > 0,
  |E_n| <= 9 e^(2 pi) 2^(-n)  (circle |x| = 2),
and M_n > 9e^{2pi} 2^{-n} for n >= 30.  This script
 (1) computes a(n) exactly for n <= 60 and checks the sign pattern,
 (2) checks the contour formula numerically (c_n - M_n is tiny and within the bound),
 (3) checks the elementary inequality at n = 30 and the monotonicity facts used."""
from fractions import Fraction
from math import factorial, exp, pi, log
import mpmath as mp

N = 60
g = [Fraction(0)] * (N + 2)
for k in range(1, N + 1):
    g[k + 1] = Fraction(-1, k)              # x*log(1-x)
dg = [(k + 1) * g[k + 1] for k in range(N + 1)]
c = [Fraction(0)] * (N + 1); c[0] = Fraction(1)
for n in range(1, N + 1):
    c[n] = sum(dg[k] * c[n - 1 - k] for k in range(n)) / n
a = [c[n] * factorial(n) for n in range(N + 1)]
assert all(x.denominator == 1 for x in a)
assert [int(x) for x in a[:15]] == [1,0,-2,-3,4,30,66,0,-496,-1512,1800,51480,487752,4633200,50605296]
assert all(a[n] > 0 for n in range(10, N + 1))
print("exact: a(n) > 0 for 10 <= n <= %d" % N)

mp.mp.dps = 40
BOUND = 9 * mp.e ** (2 * mp.pi)
for n in [2, 5, 10, 20, 30, 40, 60]:
    M = mp.quad(lambda s: s ** (1 + s) * mp.sin(mp.pi * s) * (1 + s) ** (-n - 1), [0, 0.25, 0.5, 1]) / mp.pi
    err = mp.mpf(c[n].numerator) / c[n].denominator - M
    assert abs(err) <= BOUND * mp.mpf(2) ** (-n), (n, err)
    print(n, mp.nstr(M, 12), "c_n - M_n =", mp.nstr(err, 5), " bound", mp.nstr(BOUND * mp.mpf(2) ** (-n), 5))

# inequality for n >= 30
K = 2 * exp(-1 / exp(1)) / pi                    # constant from s^s >= e^{-1/e}, sin(pi s) >= 2s
n = 30
delta = (2 / 3) ** (n - 2) * n * (n - 1) / 2       # relative size of the tail term
lhs = K * 2 / (n * (n - 1) * (n - 2)) * (1 - delta)
rhs = 9 * exp(2 * pi) * 2.0 ** (-n)
assert lhs > rhs, (lhs, rhs)
# monotonicity: delta_n decreasing, 2^n/(n(n-1)(n-2)) increasing for n >= 30
for m in range(30, 2000):
    assert (2 / 3) * (m + 1) / (m - 1) < 1
    assert 2 * (m - 2) / (m + 1) > 1
print("n=30: lower bound for M_n = %.3e > %.3e = bound for |E_n|" % (lhs, rhs))
print("A007114: positivity for n > 9 verified (analytic for n >= 30, exact for 10..60)")
