"""Checks for A353064, A307491, A307492 (plain Python 3, no packages).

1. Each substitution turns the sequence's equation into its Weierstrass model
   (polynomial identity, tested on random integers).
2. The integral points found by integral_points.sage map back to exactly the
   listed terms.
3. A direct search over indices < LIMIT finds the same terms (sanity check only).
"""
import random
from math import isqrt

LIMIT = 3 * 10**6

# Integral points (one sign of Y) from integral_points.sage, 8 Dec 2026.
PTS = {
    'A353064': [(-30, 0), (-24, 72), (-20, 80), (-12, 72), (-9, 63), (-2, 28), (0, 0), (12, 0),
                (15, 45), (18, 72), (30, 180), (40, 280), (96, 1008), (162, 2160), (180, 2520),
                (375, 7425), (1470, 56700), (2028, 91728), (67240, 17438120)],
    'A307491': [(8, 12), (12, 36), (16, 60), (57, 429), (124, 1380), (548, 12828)],
    'A307492': [(6, 18), (9, 36), (12, 54), (117, 1314), (300, 5274), (870, 25794)],
}
TERMS = {
    'A353064': [0, 1, 196, 99225],
    'A307491': [1, 4, 10, 4960, 428536],
    'A307492': [1, 5, 42925, 1026745],
}


def issq(v):
    return v >= 0 and isqrt(v) ** 2 == v


def check_algebra(trials=2000):
    for _ in range(trials):
        n, m = random.randint(-10**6, 10**6), random.randint(-10**6, 10**6)
        X, Y = 30 * n, 180 * m
        assert Y * Y - (X**3 + 18 * X**2 - 360 * X) == 5400 * (6 * m * m - n * (n + 1) * (5 * n - 2))
        t = m + 1
        X, Y = 4 * t, 4 * (6 * n + 3)
        assert Y * Y - (X**3 - 16 * X - 240) == 16 * ((6 * n + 3)**2 + 15 - 4 * (t**3 - t))
        assert (6 * n + 3)**2 + 15 - 4 * (t**3 - t) == 12 * (3 * n * n + 3 * n + 2) - 4 * m * (m + 1) * (m + 2)
        X, Y = 6 * m, 18 * (2 * n + 1)
        assert Y * Y - (X**3 + 9 * X**2 + 18 * X - 324) == 108 * (6 * (2 * n * n + 2 * n + 1) - m * (m + 1) * (2 * m + 1))


def terms_from_points():
    out = {}
    v = set()
    for X, Y in PTS['A353064']:
        if X % 30 == 0 and Y % 180 == 0 and X >= 0:
            n, m = X // 30, Y // 180
            assert n * (n + 1) * (5 * n - 2) == 6 * m * m
            v.add(m * m)
    out['A353064'] = sorted(v)
    v = set()
    for X, Y in PTS['A307491']:
        if X % 4 == 0 and Y % 4 == 0 and (Y // 4 - 3) % 6 == 0 and X >= 4:
            m, n = X // 4 - 1, (Y // 4 - 3) // 6
            val = (3 * n * n + 3 * n + 2) // 2
            assert val == m * (m + 1) * (m + 2) // 6
            v.add(val)
    out['A307491'] = sorted(v)
    v = set()
    for X, Y in PTS['A307492']:
        if X % 6 == 0 and Y % 18 == 0 and (Y // 18) % 2 == 1 and X >= 0:
            m, n = X // 6, (Y // 18 - 1) // 2
            val = 2 * n * n + 2 * n + 1
            assert val == m * (m + 1) * (2 * m + 1) // 6
            v.add(val)
    out['A307492'] = sorted(v)
    return out


def brute(limit=LIMIT):
    a = [n * (n + 1) * (5 * n - 2) // 6 for n in range(limit) if issq(n * (n + 1) * (5 * n - 2) // 6)]
    b = []
    for m in range(limit):
        T = m * (m + 1) * (m + 2) // 6
        v = 24 * T - 15
        if issq(v) and isqrt(v) % 6 == 3:
            b.append(T)
    c = []
    for m in range(1, limit):
        S = m * (m + 1) * (2 * m + 1) // 6
        if issq(2 * S - 1):
            c.append(S)
    return {'A353064': a, 'A307491': b, 'A307492': c}


if __name__ == '__main__':
    check_algebra()
    print('substitutions: ok')
    got = terms_from_points()
    for k in TERMS:
        print(k, 'from integral points:', got[k], 'ok' if got[k] == TERMS[k] else 'MISMATCH')
    b = brute()
    for k in TERMS:
        print(k, f'direct search (index < {LIMIT}):', b[k], 'ok' if b[k] == TERMS[k] else 'MISMATCH')
