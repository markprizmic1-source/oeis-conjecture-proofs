#!/usr/bin/env python3
"""A209083: the largest C(n,x) + C(n,y) + C(n,z) with x + y + z = n is attained at {n mod 2, [n/2], [n/2]} for
n >= 7, and only there for n >= 8 (n = 7 also has {2, 2, 3}); so a(n) = 2*C(n,[n/2]) + C(n, n mod 2) for n >= 7.
Write-up: notes/dec2026b/A209083.md."""
from math import comb, log2

DATA = [3, 3, 5, 9, 14, 25, 45, 77, 141, 261, 505, 935, 1849, 3445, 6865, 12885, 25741, 48637]


def best(n):
    vals = {}
    for x in range(n + 1):
        for y in range(x, n + 1 - x):
            z = n - x - y
            if z < y:
                break
            vals[(x, y, z)] = comb(n, x) + comb(n, y) + comb(n, z)
    m = max(vals.values())
    return m, sorted(k for k, v in vals.items() if v == m)


assert [best(n)[0] for n in range(len(DATA))] == DATA
N0 = 200
assert best(7) == (77, [(1, 3, 3), (2, 2, 3)])
for n in range(7, N0 + 1):
    m, arg = best(n)
    h = n // 2
    assert (n % 2, h, h) in arg and m == 2 * comb(n, h) + comb(n, n % 2), n
    if n >= 8:
        assert arg == [(n % 2, h, h)], (n, arg)
print('exact maximization for 7 <= n <= %d: maximizer {n mod 2, [n/2], [n/2]}, unique for n >= 8 '
      '(n = 7 also has {2, 2, 3})' % N0)
print('n <= 6 maximizers:', [(n, best(n)[1]) for n in range(1, 7)])

# the analytic step for n > N0 (x >= 2): with H(1/3) the binary entropy,
#   C(n,x) <= C(n,[n/3]) <= 2^(n H(1/3)) < 2^(n+1)/((n+1)(n+2)) <= 2M/(n+2),  M = C(n,[n/2]) >= 2^n/(n+1)
H = -(1 / 3) * log2(1 / 3) - (2 / 3) * log2(2 / 3)
for n in range(N0 + 1, 5000):
    assert n * H + log2((n + 1) * (n + 2)) < n + 1 - 1e-9, n
# and the inequality is monotone beyond: d/dn [n(1-H) + 1 - log2((n+1)(n+2))] = (1-H) - (1/(n+1)+1/(n+2))/ln 2 > 0
from math import log
assert (1 - H) - (1 / (N0 + 2) + 1 / (N0 + 3)) / log(2) > 0
for n in range(8, 5000, 2):                    # x = 1 for even n: (n-1)(n+2) < 2M
    assert (n - 1) * (n + 2) < 2 * comb(n, n // 2)
print('analytic bounds checked (entropy bound for n > %d, x = 1 case for even n >= 8)' % N0)
print('OK')
