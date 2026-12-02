"""Checks for top1000 batch 4: A292042, A173102."""
from fractions import Fraction as Fr
from ps import mul, inv
def ok(n, c): print(('PASS ' if c else 'FAIL ') + n)
N = 80
# A292042: Re((ix;x)_inf) vs (1/2) sum_n (-x)^{n(n-1)/2}/(x;x)_n. Work with Gaussian integers as pairs.
def cmul(a, b):  # complex series as (re, im) lists
    re = [x - y for x, y in zip(mul(a[0], b[0], N), mul(a[1], b[1], N))]
    im = [x + y for x, y in zip(mul(a[0], b[1], N), mul(a[1], b[0], N))]
    return (re, im)
P = ([1] + [0]*(N-1), [0]*N)
for k in range(1, N):
    f_re = [0]*N; f_im = [0]*N; f_re[0] = 1; f_im[k] = -1     # 1 - i x^k
    P = cmul(P, (f_re, f_im))
lhs = P[0]
rhs = [Fr(0)]*N; poch = [1] + [0]*(N-1)
for n in range(0, 14):
    if n > 0:
        f = [0]*N; f[0] = 1
        if n < N: f[n] = -1
        poch = mul(poch, f, N)
    e = n*(n-1)//2
    if e >= N: break
    t = inv(poch, N); sgn = (-1)**e
    for i in range(N - e): rhs[i+e] += Fr(sgn, 2)*t[i]
ok('A292042 identity to x^79', [Fr(v) for v in lhs] == rhs)
# A173102: brute force count vs (-1+(-1)^n+18n^2)/8 and Hurt's double sum
def brute(n):
    M = 3*n; return sum(1 for z in range(1, M+1) for y in range(1, z) for x in range(1, y+1) if x + y == z)
import math
ok('A173102 brute = (-1+(-1)^n+18n^2)/8, n<=40', all(brute(n) == (-1 + (-1)**n + 18*n*n)//8 for n in range(1, 41)))
ok('A173102 Hurt double sum, n<=200', all(sum(math.ceil(Fr(i+j-n+3, 2)) for i in range(1, n+1) for j in range(1, n+1)) == (-1 + (-1)**n + 18*n*n)//8 for n in range(1, 201)))
