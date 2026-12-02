"""Checks for notes/top1000: A028362 (Heine c=0), A226513 family (Meixner), A090238.
Exact rational arithmetic; prints PASS/FAIL lines."""
from fractions import Fraction as Fr
from math import prod, factorial
from functools import lru_cache
import random
from sfrac import sfrac

def ok(name, cond): print(('PASS ' if cond else 'FAIL ') + name)

# --- A028362: sum_{n>=0} a(n+1) x^n, a(n)=prod_{i=1}^{n-1}(2^i+1)
N = 40
c = [prod(1 + 2**i for i in range(1, n + 1)) for n in range(N)]
al = sfrac(c)
claim = [2**((k+1)//2 - 1) * (2**((k+1)//2) + 1) if k % 2 else 2**(k//2) * (2**(k//2) - 1) for k in range(1, len(al) + 1)]
ok(f'A028362 S-fraction, {len(al)} coefficients', al == claim)
# general theorem sum (a;q)_n x^n
random.seed(1)
for _ in range(5):
    a = Fr(random.randint(-9, 9), random.randint(1, 5)); q = Fr(random.randint(2, 9), random.randint(1, 3))
    if q == 1: continue
    c = [prod(1 - a * q**i for i in range(n)) for n in range(24)]
    al = sfrac(c)
    cl = [q**((k-1)//2) * (1 - a * q**((k-1)//2)) if k % 2 else a * q**((k-1)//2) * (1 - q**((k-1)//2 + 1)) for k in range(1, len(al) + 1)]
    ok(f'Heine c=0 theorem at a={a}, q={q}', al == cl)

# --- A226513 family: e.g.f. (2-e^t)^(-beta)
@lru_cache(None)
def S2(n, k):
    if n == k: return 1
    if k == 0 or k > n: return 0
    return k * S2(n - 1, k) + S2(n - 1, k - 1)
def rising(b, i): return prod((b + j for j in range(i)), start=Fr(1))
for beta in [Fr(1), Fr(2), Fr(3), Fr(4), Fr(5), Fr(6), Fr(1, 2), Fr(7, 3)]:
    c = [sum(S2(k, i) * rising(beta, i) for i in range(k + 1)) for k in range(36)]
    al = sfrac(c)
    cl = [beta + (k - 1)//2 if k % 2 else 2 * (k//2) for k in range(1, len(al) + 1)]
    ok(f'Meixner S-fraction beta={beta} ({len(al)} coeffs)', al == cl)
rows = {'A226515': 3, 'A226738': 4, 'A226739': 5, 'A226740': 6}
oeis_start = {'A226515': [1,3,15,99,807,7803,87135,1102419], 'A226738': None, 'A226739': None, 'A226740': None}
d = [int(sum(S2(k, i) * rising(Fr(3), i) for i in range(k + 1))) for k in range(8)]
ok('A226515 data = row beta=3', d == oeis_start['A226515'])

# --- A090238
def T(nmax):
    t = [[Fr(0)] * (nmax + 1) for _ in range(nmax + 1)]; t[0][0] = Fr(1)
    for n in range(1, nmax + 1):
        for k in range(1, n + 1):
            t[n][k] = t[n-1][k-1] + Fr(n + k - 1, k) * t[n-1][k]
    return t
M = 30; TT = T(M)
F = [Fr(factorial(n)) for n in range(M + 1)]
def mul(a, b): return [sum(a[i] * b[n - i] for i in range(n + 1)) for n in range(M + 1)]
def inv(a):
    r = [Fr(0)] * (M + 1); r[0] = 1 / a[0]
    for n in range(1, M + 1): r[n] = -sum(a[i] * r[n - i] for i in range(1, n + 1)) / a[0]
    return r
def cf_value(nums, depth):
    # 1/(1 - nums[0]/(1 - nums[1]/...)) where nums are series; truncated at depth
    tail = [Fr(1)] + [Fr(0)] * M
    for s in reversed(nums[:depth]):
        tail = inv([ (Fr(1) if i == 0 else Fr(0)) - v for i, v in enumerate(mul(s, tail))])
    return tail
X = [Fr(0), Fr(1)] + [Fr(0)] * (M - 1)
for tv in [Fr(1), Fr(-2), Fr(3, 7)]:
    lhs = [sum(TT[n][k] * tv**k for k in range(n + 1)) for n in range(M + 1)]
    g1 = inv([(1 + tv) - tv * F[0]] + [-tv * F[n] for n in range(1, M + 1)])
    ok(f'A090238 claim 1 at t={tv}', lhs == g1)
    # claim 2: 1 - t + t/(1 - x/(1 - t x - x H)), H = 1/(1-2x/(1-2x/(1-3x/(1-3x/...))))
    H = cf_value([[Fr(0), Fr(m)] + [Fr(0)] * (M - 1) for m in [2,2,3,3,4,4,5,5,6,6,7,7,8,8,9,9,10,10,11,11,12,12,13,13,14,14,15,15,16,16]], 30)
    inner = [ (Fr(1) if i == 0 else Fr(0)) - (tv if i == 1 else Fr(0)) - v for i, v in enumerate(mul(X, H))]
    mid = inv([(Fr(1) if i == 0 else Fr(0)) - v for i, v in enumerate(mul(X, inv(inner)))])
    rhs = [(1 - tv) + tv * mid[0]] + [tv * v for v in mid[1:]]
    ok(f'A090238 claim 2 at t={tv}', lhs == rhs)
