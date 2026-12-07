#!/usr/bin/env python3
"""A069954: a(n) = C(2^(n+1), 2^n)/2 = A061548(2^(n-1)) for n >= 1 (A061548 has offset 0).
The comment's 'a(n) = A061548(A000051(n))' is off by one in the index.  Proof in notes/dec2026b/A069954.md.
"""
from math import comb
from fractions import Fraction

A061548_DATA = [1, 3, 35, 231, 6435, 46189, 676039, 5014575, 300540195, 2268783825]   # offset 0


def A061548(m):
    return Fraction(comb(4*m, 2*m), 2**(4*m)).numerator


def a(n):
    return comb(2**(n + 1), 2**n) // 2


assert [A061548(m) for m in range(len(A061548_DATA))] == A061548_DATA
for n in range(1, 13):
    assert a(n) == A061548(2**(n - 1))
print("a(n) = A061548(2^(n-1)) for 1 <= n <= 12: OK")
assert a(1) == 3 and A061548(2**1 + 1) == 231 and A061548(2) == 35
print("the comment as written fails at n = 1 (A061548(A000051(1)) = 231, a(1) = 3): OK")


def oddpart(t):
    while t % 2 == 0:
        t //= 2
    return t


for m in range(1, 2001):
    c = comb(4*m, 2*m)
    assert A061548(m) == oddpart(c)
    assert (oddpart(c) == c // 2) == (m & (m - 1) == 0), m
print("odd part of C(4m,2m) equals C(4m,2m)/2 iff m is a power of 2, m <= 2000: OK")
print("OK")
