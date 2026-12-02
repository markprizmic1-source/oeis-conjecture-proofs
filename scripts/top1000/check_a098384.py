# A098384 / A098348: ordered factorizations of hook-type numbers p^(m+1) q_1...q_r.
# Checks (i) brute-force counts vs e.g.f. 2^m e^x/(2-e^x)^(m+2),
# (ii) A098384 rows = unique coefficients c_{r,j} with H(m+1,r)=sum_j C(m,j)2^(m-j)c_{r,j},
# (iii) Bala's four A098384 formulas.
import sympy as sp
from functools import lru_cache
from math import comb, factorial
from sympy.functions.combinatorial.numbers import stirling
x, t = sp.symbols('x t')

@lru_cache(None)
def H(n):  # ordered factorizations of n into factors > 1
    if n == 1: return 1
    return sum(H(n // d) for d in sp.divisors(n) if d > 1)

primes = list(sp.primerange(3, 60))
def hook(a, r):  # 2^a * (r further distinct primes)
    return H(2**a * sp.prod(primes[:r]))

ok = True
R, M = 6, 7
# (i)
for m in range(M):
    ser = sp.series(2**m*sp.exp(x)/(2-sp.exp(x))**(m+2), x, 0, R+1).removeO()
    for r in range(R+1):
        ok &= sp.factorial(r)*ser.coeff(x, r) == hook(m+1, r)
# (ii)+(iii) formula T(n,k) = 2^k sum_{i=k+1}^{n+1} C(i,k+1)(i-1)! S2(n+1,i)
def T(n, k): return 2**k*sum(comb(i, k+1)*factorial(i-1)*stirling(n+1, i) for i in range(k+1, n+2))
for r in range(R+1):
    # inverse double binomial transform of column r: c_j = sum_i C(j,i)(-2)^(j-i) H(i+1,r)
    for j in range(M):
        c = sum(comb(j, i)*(-2)**(j-i)*hook(i+1, r) for i in range(j+1))
        ok &= c == (T(r, j) if j <= r else 0)
# known rows
rows = [[1],[3,2],[13,18,8],[75,158,144,48],[541,1530,2120,1440,384],[4683,16622,30960,31920,17280,3840]]
ok &= all(T(n, k) == rows[n][k] for n in range(6) for k in range(n+1))
# e.g.f. and column g.f.
G = sp.exp(x)/((2-sp.exp(x))*(2*t+2-(2*t+1)*sp.exp(x)))
Gs = sp.expand(sp.series(G, x, 0, 8).removeO())
for n in range(8):
    for k in range(n+1):
        ok &= sp.factorial(n)*Gs.coeff(x, n).coeff(t, k) == T(n, k)
    for k in range(4):
        col = sp.series(2**k*sp.exp(x)*(1-sp.exp(x))**k/(sp.exp(x)-2)**(k+2), x, 0, 8).removeO()
        ok &= sp.factorial(n)*col.coeff(x, n) == (T(n, k) if k <= n else 0)
# recurrence T(n,k)=2kT(n-1,k-1)+3(k+1)T(n-1,k)+(k+2)T(n-1,k+1) and the PDE behind it
Tz = lambda n, k: T(n, k) if 0 <= k <= n else 0
ok &= all(T(n, k) == 2*k*Tz(n-1, k-1) + 3*(k+1)*Tz(n-1, k) + (k+2)*Tz(n-1, k+1) for n in range(1, 10) for k in range(n+1))
pde = sp.diff(G, x) - (2*t*(G + t*sp.diff(G, t)) + 3*(G + t*sp.diff(G, t)) + (G + t*sp.diff(G, t) - G.subs(t, 0))/t)
ok &= sp.simplify(pde) == 0
print('A098384/A098348 checks:', ok)
