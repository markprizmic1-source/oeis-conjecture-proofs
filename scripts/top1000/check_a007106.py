"""A007106 (rank 1565): labeled odd-degree trees on 2n nodes.
E(x) = sum a(n) x^(2n-1)/(2n-1)! = sinh(R), R = x cosh(R)  (planted trees with even numbers of children).
(i) E is the series reversion of arcsinh(x)/sqrt(1+x^2);  (ii) sinh(x cosh(x cosh(... x))) -> E x-adically.
Exact rational power-series arithmetic modulo x^N."""
from fractions import Fraction as Fr
from math import comb, factorial
from itertools import product
N = 26
def mul(a, b):
    c = [Fr(0)] * N
    for i, u in enumerate(a):
        if u:
            for j in range(N - i):
                if b[j]: c[i + j] += u * b[j]
    return c
def exp_s(a):            # a[0] == 0
    out = [Fr(0)] * N; out[0] = Fr(1)
    for n in range(1, N):
        out[n] = sum(k * a[k] * out[n - k] for k in range(1, n + 1)) / n
    return out
def neg(a): return [-u for u in a]
def cosh_s(a): e, f = exp_s(a), exp_s(neg(a)); return [(u + v) / 2 for u, v in zip(e, f)]
def sinh_s(a): e, f = exp_s(a), exp_s(neg(a)); return [(u - v) / 2 for u, v in zip(e, f)]
X = [Fr(0)] * N; X[1] = Fr(1)
def xmul(a): return [Fr(0)] + a[:N - 1]
R = X[:]
for _ in range(N): R = xmul(cosh_s(R))          # fixed point R = x cosh R
E = sinh_s(R)
data = [1,4,96,5888,686080,130179072,36590059520,14290429935616,7405376630685696,4917457306800619520,4071967909087792857088]
coef = [E[2*n - 1] * factorial(2*n - 1) for n in range(1, N // 2 + 1)]
assert all(c.denominator == 1 for c in coef) and coef[:len(data)] == data[:len(coef)]
assert all(E[2*n] == 0 for n in range(N // 2))
for nn in (2, 4, 6, 8):                         # Pruefer-code count: degree = 1 + multiplicity
    cnt = 0
    for code in product(range(nn), repeat=nn - 2):
        deg = [1] * nn
        for c in code: deg[c] += 1
        cnt += all(d % 2 == 1 for d in deg)
    assert cnt == data[nn // 2 - 1], nn
for n in range(2, 12):                          # Burstein's sum
    assert sum(comb(2*n, k) * (n - k) ** (2*n - 2) for k in range(n)) // 2 == data[n - 1]
# (i) g(E) = x with g(y) = arcsinh(y)/sqrt(1+y^2): arcsinh(E) = R and sqrt(1+E^2) = cosh(R), so check R/cosh(R) = x
C = cosh_s(R)
assert mul(C, X) == R                            # R = x cosh R  <=>  R/cosh(R) = x
E2 = mul(E, E); one = [Fr(1)] + [Fr(0)] * (N - 1)
assert [u + v for u, v in zip(one, E2)] == mul(C, C)          # 1 + E^2 = cosh(R)^2 (so sqrt(1+E^2) = cosh R)
# arcsinh(E) = R: derivative check  R' = E'/sqrt(1+E^2) = E'/cosh(R)
d = lambda a: [(k + 1) * a[k + 1] for k in range(N - 1)] + [Fr(0)]
assert mul(d(R), C)[:N - 1] == d(E)[:N - 1]
# (ii) approximants
Rk = X[:]
for k in range(0, 10):
    Ek = sinh_s(Rk)
    assert Ek[:2*k + 2] == E[:2*k + 2], k
    Rk = xmul(cosh_s(Rk))
print("A007106: data, Pruefer counts, Burstein sum, reversion of arcsinh(x)/sqrt(1+x^2) and x-adic limit verified mod x^%d" % N)
