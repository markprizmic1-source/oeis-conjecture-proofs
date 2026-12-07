#!/usr/bin/env python3
"""A232245: a(n) = s(n) + s(n^2) (binary weights) takes every value except 1 and 3.
Proof in notes/dec2026b/A232245.md: n = 2^k - 1 gives 2k, n = 2^k - 3 gives 2k - 1 (k >= 3).

Checks:
  1. the listed terms;
  2. both families for k <= 2000;
  3. the bit-position decomposition used in the proof, k <= 200;
  4. no n < 2^22 gives the value 1 or 3.
"""
DATA = [0, 2, 2, 4, 2, 5, 4, 6, 2, 5, 5, 8, 4, 7, 6, 8, 2, 5, 5, 8, 5, 9, 8, 7, 4, 8, 7, 10, 6, 9, 8, 10, 2,
        5, 5, 8, 5, 9, 8, 11, 5, 8, 9, 11, 8, 12, 7, 9, 4, 8, 8, 9, 7, 12, 10, 12, 6, 10, 9, 12, 8, 11, 10,
        12, 2, 5, 5, 8, 5, 9, 8, 11, 5, 9, 9, 13, 8, 11, 11, 10, 5, 9]


def s(m):
    return bin(m).count('1')


def a(n):
    return s(n) + s(n * n)


assert [a(n) for n in range(len(DATA))] == DATA
print("listed terms: OK")

for k in range(1, 2001):
    assert a(2**k - 1) == 2*k
for k in range(3, 2001):
    assert a(2**k - 3) == 2*k - 1
print("a(2^k - 1) = 2k (k >= 1) and a(2^k - 3) = 2k - 1 (k >= 3), k <= 2000: OK")

for k in range(2, 201):
    hi = (2**(k - 1) - 1) << (k + 1)
    assert hi + 1 == (2**k - 1)**2 and hi & 1 == 0 and s(hi) == k - 1
for k in range(3, 201):
    hi = (2**(k - 1) - 3) << (k + 1)
    assert hi + 9 == (2**k - 3)**2 and hi & 0b1111 == 0 and s(hi) == k - 2
    assert bin(2**k - 3) == '0b' + '1'*(k - 2) + '01'
print("bit decompositions, k <= 200: OK")

N = 1 << 22
assert all(a(n) not in (1, 3) for n in range(N))
print("no value 1 or 3 for n < 2^22: OK")
print("OK")
