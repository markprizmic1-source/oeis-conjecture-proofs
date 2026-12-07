#!/usr/bin/env python3
"""A264805: n (not divisible by 100) with concat(1,n) and concat(6,n) both squares; every term is 8625 (mod 9000).
Write-up: notes/dec2026b/A264805.md."""
from math import isqrt

DATA = [80625, 890625, 724297265625, 9774697265625, 6447206984619140625]


def terms_with_L_digits(L):
    """All n with L digits, 100 not dividing n, 10^L + n = s^2 and 6*10^L + n = t^2, via (t-s)(t+s) = 5*10^L."""
    out, info = [], []
    N = 5 * 10 ** L
    for al in range(0, L + 1):
        for be in range(0, L + 2):
            u = 2 ** al * 5 ** be
            if N % u:
                continue
            v = N // u
            if v <= u or (u + v) % 2:
                continue
            s, t = (v - u) // 2, (v + u) // 2
            n = s * s - 10 ** L
            if 10 ** (L - 1) <= n < 10 ** L and n % 100 and t * t == 6 * 10 ** L + n:
                out.append(n)
                info.append((al, be, s))
    return out, info


found = []
for L in range(1, 120):
    ns, info = terms_with_L_digits(L)
    for n, (al, be, s) in zip(ns, info):
        assert s % 2 == 1 and s % 25 == 0, (L, n)          # the two facts the proof establishes
        assert al in (1, L - 1)
        assert n % 9000 == 8625, (L, n)
    found += ns
found.sort()
assert found[:5] == DATA
# brute force for small L as an independent check of the search
small = [n for n in range(1, 10 ** 6) if n % 100 and isqrt(10 ** len(str(n)) + n) ** 2 == 10 ** len(str(n)) + n
         and isqrt(6 * 10 ** len(str(n)) + n) ** 2 == 6 * 10 ** len(str(n)) + n]
assert small == [n for n in found if n < 10 ** 6] == [80625, 890625]
print('%d terms with at most 119 digits; all are 8625 (mod 9000), with s odd and 25 | s' % len(found))
print('first terms:', found[:8])
print('OK')
