#!/usr/bin/env python3
"""A184632, A184635, A184636: floor(1/frac((n^4+delta)^(1/4))) = floor(n^3/2), 4n^2, 2n^2 for n >= 2.
Proof in notes/dec2026b/A184632_A184635_A184636.md."""
import mpmath as mp

mp.mp.dps = 60
DATA = {
    'A184632': [1, 4, 13, 32, 62, 108, 171, 256, 364, 500, 665, 864, 1098, 1372, 1687, 2048, 2456],
    'A184635': [5, 16, 36, 64, 100, 144, 196, 256, 324, 400, 484, 576, 676, 784, 900, 1024, 1156],
    'A184636': [3, 8, 18, 32, 50, 72, 98, 128, 162, 200, 242, 288, 338, 392, 450, 512, 578, 648, 722],
}
DELTA = {'A184632': lambda n: 8, 'A184635': lambda n: n, 'A184636': lambda n: 2 * n}
CLOSED = {'A184632': lambda n: n**3 // 2, 'A184635': lambda n: 4 * n * n, 'A184636': lambda n: 2 * n * n}
N = 3000
for a, data in DATA.items():
    seq = []
    for n in range(1, N + 1):
        x = mp.root(mp.mpf(n)**4 + DELTA[a](n), 4)
        frac = x - mp.floor(x)
        v = 1 / frac
        fl = int(mp.floor(v))
        assert min(v - fl, fl + 1 - v) > mp.mpf(10)**-30      # safely away from an integer
        seq.append(fl)
    assert seq[:len(data)] == data
    assert all(seq[n - 1] == CLOSED[a](n) for n in range(2, N + 1))
    if a == 'A184632':
        assert all(seq[n - 1] == 3*seq[n - 2] - 2*seq[n - 3] - 2*seq[n - 4] + 3*seq[n - 5] - seq[n - 6]
                   for n in range(7, N + 1))
    else:
        assert all(seq[n - 1] == 3*seq[n - 2] - 3*seq[n - 3] + seq[n - 4] for n in range(5, N + 1))
    print("%s: closed form for 2 <= n <= %d, recurrence, listed terms: OK" % (a, N))
print("OK")
