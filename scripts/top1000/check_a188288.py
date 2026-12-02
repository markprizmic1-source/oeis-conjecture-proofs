# Check script for the A188288 note: lunar (base 2) divisors of 2^n - 3 and Sloane's g.f.
from itertools import combinations
import sympy as sp
def lunar_mul(a, b):
    r = 0; j = 0
    while b >> j:
        if (b >> j) & 1: r |= a << j
        j += 1
    return r
def divisors_brute(N):
    # d is a lunar divisor iff some e has lunar_mul(d, e) = N; supports: supp(d) + supp(e) = supp(N)
    L = N.bit_length(); cnt = 0
    for d in range(1, N + 1):
        if any(lunar_mul(d, e) == N for e in range(1, N + 1)): cnt += 1
    return cnt
def divisors_sets(n):
    # D subset of S = {0} u [2, n-1] containing 0, test D + E_max = S
    S = {0} | set(range(2, n)); elems = sorted(S - {0}); cnt = 0
    for k in range(0, len(elems) + 1):
        for comb in combinations(elems, k):
            D = {0, *comb}; M = max(D); Lr = n - 1 - M
            E = {0} | set(range(2, Lr + 1)) if Lr >= 2 else {0}
            if {d + e for d in D for e in E} == S: cnt += 1
    return cnt
data = [0,1,0,2,2,2,4,6,10,16,31,55,100,185,345,644,1209,2274,4298,8145]
for n in range(3, 11): assert divisors_brute(2**n - 3) == divisors_sets(n) == data[n], n
for n in range(3, 19): assert divisors_sets(n) == data[n], n
# the g.f.: x + x^3/(1-x) + sum_{l>=3} x^l (1-x)^2/(1-2x+x^(l-1)-x^l+x^(l+2)), checked to x^60
x = sp.symbols('x'); N = 60
g = x + x**3/(1 - x) + sum(x**l*(1 - x)**2/(1 - 2*x + x**(l-1) - x**l + x**(l+2)) for l in range(3, N + 2))
ser = sp.series(g, x, 0, N).removeO()
coef = [ser.coeff(x, k) for k in range(N)]
assert coef[:len(data)] == data
# the transfer-matrix count of the note: a(n) = 2 + sum_{L=2}^{n-3} [x^(n-1-L)] F_L, F_L = (x^2-x^L+x^(L+1)-x^(L+3))/(1-2x+x^L-x^(L+1)+x^(L+3))
def ours(n):
    tot = 2
    for L in range(2, n - 2):
        F = (x**2 - x**L + x**(L+1) - x**(L+3))/(1 - 2*x + x**L - x**(L+1) + x**(L+3))
        tot += sp.series(F, x, 0, n - L).removeO().coeff(x, n - 1 - L)
    return tot
for n in range(3, 40): assert ours(n) == coef[n], n
print('A188288: brute force (n <= 10), set model (n <= 18) and the g.f. (to x^60, transfer-matrix form to n < 40) agree')
