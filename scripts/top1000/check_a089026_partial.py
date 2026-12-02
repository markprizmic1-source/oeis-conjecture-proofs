# A089026, Ordowski's conjecture: for n > 3, a(n) = gcd(n, A007406(n-1)), A007406(m) = numerator(sum_{k<=m} 1/k^2).
# Prime n: Wolstenholme. Composite n: reduction (see note) - a prime p | n can divide the numerator only if
# p^2 | S_M = sum_{j<=M} j^-2 (mod p-adically), M = floor((n-1)/p^e), p^e <= n-1 < p^(e+1).
# (1) all pairs (p, M), M < p, p < P with p^2 | S_M;  (2) the e = 1 candidates n = (M+1)p (counterexample iff p^3 | S_M);
# (3) direct check of the conjecture for 4 <= n <= N with exact fractions.
import sys
from fractions import Fraction
from math import gcd
from sympy import primerange, isprime
import sys as _s
_s.path.insert(0, '/home/claude/run/scripts')
from kimberling_batch import data
P = int(float(sys.argv[1])) if len(sys.argv) > 1 else 40000
hits = []
for p in primerange(5, P):
    m3 = p ** 3; s = 0
    for M in range(1, p):
        s = (s + pow(M * M, -1, m3)) % m3
        if s % (p * p) == 0: hits.append((p, M, s))
print('pairs (p, M) with p^2 | S_M, p <', P, ':', [(p, M) for p, M, _ in hits])
for p, M, s in hits:
    print(f'  e = 1 candidate n = (M+1)p = {(M + 1) * p}: p^3 | S_M ? {s % p ** 3 == 0}  -> counterexample: {s % p ** 3 == 0}')
N = int(sys.argv[2]) if len(sys.argv) > 2 else 2500
H = Fraction(0); bad = []
for n in range(2, N + 1):
    H += Fraction(1, (n - 1) ** 2)            # H = sum_{k <= n-1} 1/k^2
    if n > 3:
        g = gcd(n, H.numerator)
        if g != (n if isprime(n) else 1): bad.append(n)
assert data('A089026')[:N][3:] == [(n if isprime(n) else 1) for n in range(4, min(N, len(data('A089026'))) + 1)]
print(f'direct check 4 <= n <= {N}: failures {bad}')
