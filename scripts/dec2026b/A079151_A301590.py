#!/usr/bin/env python3
"""A079151 \\ {13} is a subsequence of A301590 (Hasler's question). Write-up: notes/dec2026b/A079151_A301590.md."""
from itertools import combinations
from math import prod

from sympy import factorint, primefactors, primerange

A079151 = [2, 3, 5, 7, 11, 13, 19, 23, 29, 31, 43, 47, 53, 59, 67, 71, 79, 83, 103, 107, 131, 139]
A301590 = [2, 3, 5, 7, 11, 17, 19, 23, 29, 31, 43, 47, 53, 59, 67, 71, 79, 83, 101, 103, 107, 127]
A023900 = lambda n: prod(1 - q for q in primefactors(n))

bigomega = lambda n: sum(factorint(n).values())
assert [p for p in primerange(2, 140) if bigomega(p - 1) <= 3] == A079151
# A301590 from its definition: x with A023900(x) = 1 - p must be a power of p (x checked up to 3*10^4)
assert [p for p in primerange(2, 128)
        if all(A023900(x) != 1 - p or set(primefactors(x)) == {p} for x in range(2, 30000))] == A301590


def other_prime_sets(p):
    """Prime sets S (S != {p}, |S| odd) with prod_{q in S} (q - 1) = p - 1, i.e. A023900(x) = 1 - p for rad(x) = prod S."""
    cands = [q for q in primerange(2, p + 1) if q != p and (p - 1) % (q - 1) == 0]
    return [S for r in range(3, len(cands) + 1, 2) for S in combinations(cands, r) if prod(q - 1 for q in S) == p - 1]


for p in primerange(2, 30000):
    if bigomega(p - 1) <= 3:
        assert other_prime_sets(p) == ([(2, 3, 7)] if p == 13 else []), p
# the only shape the proof leaves open: p - 1 = 4r with r prime and 2r + 1 prime; mod 3 this forces r = 3, p = 13
assert all(not (r != 3 and (4 * r + 1) % 3 and (2 * r + 1) % 3) for r in primerange(5, 10 ** 5))
print('all checks passed')
