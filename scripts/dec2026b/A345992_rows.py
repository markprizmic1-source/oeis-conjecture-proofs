#!/usr/bin/env python3
"""A345992 (gcd(n, A344005(n))): the rows a(n) = 2 and a(n) = 3 (A354930 rows 2 and 3, A354984), a(n) <= n/3,
and the false part of the "Empirical" comment (a(375) = 125). Write-up: notes/dec2026b/A345992_rows.md."""
from math import gcd

from sympy import factorint

A345992 = [1, 1, 1, 1, 1, 2, 1, 1, 1, 2, 1, 3, 1, 2, 5, 1, 1, 2, 1, 4, 3, 2, 1, 8, 1, 2, 1, 7, 1, 5, 1, 1, 11, 2, 7, 4,
           1, 2, 3, 5, 1, 6, 1, 11, 9, 2, 1, 3, 1, 2, 17, 4, 1, 2, 5, 7, 3, 2, 1, 15, 1, 2, 9, 1, 5, 11, 1, 4, 23, 14, 1,
           8, 1, 2, 3, 19, 7, 6, 1, 5, 1, 2, 1, 4, 17, 2, 29, 8, 1, 9, 13, 23, 3, 2, 19, 32, 1, 2, 11, 4, 1, 17]
A354984 = [12, 21, 39, 48, 57, 75, 93, 111, 129, 147, 183, 192, 201, 219, 237, 291, 309, 327, 363, 381, 417, 453, 471,
           489, 507, 543, 579, 597, 633, 669, 687, 723, 768, 813, 831, 849, 867, 921, 939, 993, 1011, 1029, 1047, 1083,
           1101, 1119, 1137, 1191, 1227, 1263, 1299, 1317, 1371, 1389, 1461, 1497, 1569, 1587, 1623, 1641, 1713]
A278568 = [2, 6, 10, 14, 18, 22, 26, 34, 38, 46, 50, 54, 58, 62, 74, 82, 86, 94, 98, 106, 118, 122, 134, 142, 146, 158,
           162, 166, 178, 194, 202, 206, 214, 218, 226, 242, 250, 254, 262, 274, 278, 298, 302, 314, 326, 334, 338, 346,
           358, 362, 382, 386, 394, 398, 422, 446, 454, 458, 466, 478]


def A344005(n):
    m = 1
    while m * (m + 1) % n:
        m += 1
    return m


def splits_min(n):
    """Least m over the unitary splits n = g*h (m = 0 mod g, m = -1 mod h), and the g attaining it."""
    f = factorint(n)
    ps = [p ** e for p, e in f.items()]
    best = None
    for mask in range(1 << len(ps)):
        g = 1
        for i, q in enumerate(ps):
            if mask >> i & 1:
                g *= q
        h = n // g
        m = next(m for m in range(1, n + 1) if m % g == 0 and (m + 1) % h == 0)
        if best is None or m < best[0]:
            best = (m, g)
    return best


a = lambda n: gcd(n, A344005(n))
pp = lambda x: x > 1 and len(factorint(x)) == 1
N = 20000
vals = [None] + [a(n) for n in range(1, N + 1)]
assert vals[1:len(A345992) + 1] == A345992
# the split description: A344005(n) is the least split solution, and a(n) is its g
assert all(splits_min(n) == (A344005(n), vals[n]) for n in range(2, 3000))

# a(n) = 2 iff n = 2q with q > 1 an odd prime power  (A354930 row 2 = A278568 without its initial 2)
row2 = [n for n in range(1, N + 1) if vals[n] == 2]
assert row2 == [n for n in range(1, N + 1) if n % 4 == 2 and pp(n // 2)]
assert row2[:len(A278568) - 1] == A278568[1:]
# a(n) = 3 iff n = 3q with q > 1 a prime power = 1 (mod 3)  (A354930 row 3 = A354984)
row3 = [n for n in range(1, N + 1) if vals[n] == 3]
assert row3 == [n for n in range(1, N + 1) if n % 3 == 0 and (n // 3) % 3 == 1 and pp(n // 3)]
assert row3[:len(A354984)] == A354984
# a(n) <= n/3 for n >= 3
assert all(3 * vals[n] <= n for n in range(3, N + 1))
# a(n) = n/3 iff n = 3, or n = 3q with q > 1 a prime power = 2 (mod 3)
third = [n for n in range(3, N + 1) if 3 * vals[n] == n]
assert third == [n for n in range(3, N + 1) if n == 3 or (n % 3 == 0 and (n // 3) % 3 == 2 and pp(n // 3))]
# the "Empirical" comment's set 3*{2^odd, primes = -1 mod 6} misses 3, 375 = 3*5^3, 3993 = 3*11^3, ...
claim = [n for n in range(3, N + 1) if n % 3 == 0 and (
    (lambda g: g > 1 and g & (g - 1) == 0 and g.bit_length() % 2 == 0)(n // 3) or
    (len(factorint(n // 3)) == 1 and list(factorint(n // 3).values()) == [1] and (n // 3) % 6 == 5))]
assert sorted(set(third) - set(claim)) == [3, 375, 3993, 9375, 14739] and set(claim) <= set(third)
assert A344005(375) == 125 and a(375) == 125
print('all checks passed')
