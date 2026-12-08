#!/usr/bin/env python3
"""A152212: no k = 2 (mod 4) is a term; v2(sigma0(k)) = v2(k sigma1(k) - sigma2(k)) + 1 for k = 2 (mod 4).
Write-up: notes/dec2026b/A152212.md."""
from sympy import divisor_sigma, factorint

A152212 = [1, 3, 5, 7, 11, 12, 13, 15, 16, 17, 19, 20, 21, 23, 27, 29, 31, 33, 35, 37, 39, 41, 43, 44]
v2 = lambda x: (x & -x).bit_length() - 1
X = lambda k: k * divisor_sigma(k, 1) - divisor_sigma(k, 2)
term = lambda k: X(k) % divisor_sigma(k, 0) == 0
assert [k for k in range(1, 45) if term(k)] == A152212
for k in range(2, 400000, 4):                       # k = 2 (mod 4)
    assert v2(int(divisor_sigma(k, 0))) == v2(int(X(k))) + 1 and not term(k)
# the per-prime facts used: for odd p, v2(sigma2(p^e)) = v2(e+1) and v2(sigma1(p^e)) >= v2(e+1)
for p in [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 97, 127, 257]:
    for e in range(1, 40):
        s1 = (p ** (e + 1) - 1) // (p - 1)
        s2 = (p ** (2 * e + 2) - 1) // (p * p - 1)
        assert v2(s2) == v2(e + 1) and v2(s1) >= v2(e + 1)
# consequences: runs of consecutive terms have length <= 3, and a run of 3 starts at k = 3 (mod 4)
terms = [k for k in range(1, 20000) if term(k)]
runs, start = [], terms[0]
for a, b in zip(terms, terms[1:] + [None]):
    if b != a + 1:
        runs.append((start, a - start + 1))
        start = b
assert all(L <= 3 for _, L in runs) and all(s % 4 == 3 for s, L in runs if L == 3)
print('all checks passed')
