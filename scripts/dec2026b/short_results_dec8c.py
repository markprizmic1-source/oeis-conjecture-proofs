#!/usr/bin/env python3
"""Short results: A248877, A268242, A267009 and A266990, A087000, A090818.
Write-up: notes/dec2026b/short_results_dec8c.md."""
from fractions import Fraction
from math import gcd
from sympy import bernoulli, isprime, primerange, n_order, primitive_root

# A248877: a(n) = 3*2^(n+3) - 25
a = [None, 23, 71]
for n in range(3, 400):
    a.append(3 * a[-1] - 2 * a[-2])
assert all(a[n] == 3 * 2 ** (n + 3) - 25 for n in range(1, 400))
assert [n for n in range(1, 400) if a[n] % 11 == 0] == [n for n in range(1, 400) if n % 10 == 7]
assert [n for n in range(1, 400) if a[n] % 13 == 0] == [n for n in range(1, 400) if n % 12 == 11]
assert [n for n in range(1, 400) if a[n] % 23 == 0] == [n for n in range(1, 400) if n % 11 == 1]
for m in range(1, 60):                                  # every prime factor recurs with period ord_p(2)
    for p in [q for q in primerange(5, 10 ** 5) if a[m] % q == 0]:
        L = n_order(2, p)
        assert all(a[m + k * L] % p == 0 for k in range(1, (399 - m) // L + 1))
print('A248877: a(n) = 3*2^(n+3) - 25; 11 | a(n) iff n == 7 (mod 10), 13 iff n == 11 (mod 12), 23 iff n == 1 (mod 11); '
      'prime factors recur with period ord_p(2)')

# A268242: privileged factors of the Thue-Morse word, counted by length
TM = [bin(i).count('1') % 2 for i in range(1 << 12)]
W = ''.join(map(str, TM))
from functools import lru_cache


@lru_cache(maxsize=None)
def privileged(w):
    if len(w) <= 1:
        return True
    for k in range(len(w) - 1, 0, -1):                  # longest privileged border u (prefix = suffix)
        u = w[:k]
        if w.endswith(u) and privileged(u):
            # w must be a complete first return to u: u occurs in w exactly twice (as prefix and suffix)
            occ = [i for i in range(len(w) - k + 1) if w[i:i + k] == u]
            return occ == [0, len(w) - k]
    return False


DATA = [1, 2, 2, 2, 2, 0, 4, 0, 8, 0, 8, 0, 4, 0, 0, 0, 0, 0, 2, 0, 2, 0, 4, 0, 8, 0, 8, 0, 4, 0, 6, 0, 14, 0]
counts = []
for n in range(0, 34):
    facs = {W[i:i + n] for i in range(len(W) - n)}
    counts.append(sum(1 for f in facs if privileged(f)))
    comp = lambda f: f.translate(str.maketrans('01', '10'))
    assert all(comp(f) in facs for f in facs)            # the factor set is closed under complement
assert counts == DATA, counts
print('A268242: privileged factor counts reproduced for n < 34; factors pair off with their complements')

# A267009 / A266990: for p == 1 (mod 4), g -> p - g permutes the primitive roots, so their average is p/2
for p in primerange(3, 3000):
    g = primitive_root(p)
    roots = sorted(pow(g, e, p) for e in range(1, p) if gcd(e, p - 1) == 1)
    avg = Fraction(sum(roots), len(roots))
    if p % 4 == 1:
        assert sorted(p - r for r in roots) == roots and avg == Fraction(p, 2)
    if avg > Fraction(p, 2):
        assert p % 4 == 3
print('A267009/A266990: for p == 1 (mod 4) the primitive roots are symmetric about p/2 (p < 3000)')

# A087000: for p with even period 2k, k is the least j with p | 10^j + 1
for p in primerange(7, 20000):
    L = n_order(10, p)
    if L % 2 == 0:
        k = L // 2
        assert pow(10, k, p) == p - 1 and all(pow(10, j, p) != p - 1 for j in range(1, k))
print('A087000: half-period = least k with p | 10^k + 1 (p < 20000)')

# A090818: 3(3^k - 1) B(2k) is never an integer for k == 2 (mod 4)
for k in range(2, 400, 4):
    v = 3 * (3 ** k - 1) * bernoulli(2 * k)
    assert v.q != 1 and v.q % 5 == 0
print('A090818: for k == 2 (mod 4) the denominator keeps the factor 5 (k < 400)')
print('OK')
