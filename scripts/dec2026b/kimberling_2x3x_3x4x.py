#!/usr/bin/env python3
"""Gaps in two of Kimberling's 'disallowed 2x,3x' and '3x,4x' sequences and their complements:
A325498 (gaps of A036668), A325499 (gaps of A325424), A325524 (gaps of A325431), A325525 (gaps of A325432).
Write-up: notes/dec2026b/kimberling_2x3x_3x4x.md.

Membership depends only on (v2(k), v3(k)):  A036668 = {v2 + v3 even} (Hati numbers);  A325431 = {v3 + floor(v2/2) even}.
A window of fewer than 27 consecutive integers holds at most one multiple of 32 and at most one of 27, so the
membership of every element is fixed by k mod 864 except for those (at most two) elements, whose parity bits are
free.  Enumerating k mod 864 and the free bits decides every gap statement exactly."""
from itertools import product


def v(n, p):
    c = 0
    while n % p == 0:
        n //= p
        c += 1
    return c


HATI = lambda a2, a3: (a2 + a3) % 2 == 0
T34 = lambda a2, a3: (a3 + a2 // 2) % 2 == 0


def greedy(maps, N):
    S, bad = [], set()
    for k in range(1, N + 1):
        if k not in bad:
            S.append(k)
            for m in maps:
                bad.add(m * k)
    return S


N = 20000
S23 = greedy((2, 3), N)
S34 = greedy((3, 4), N)
assert S23 == [k for k in range(1, N + 1) if HATI(v(k, 2), v(k, 3))]            # A036668 = greedy for 2x, 3x
assert S34 == [k for k in range(1, N + 1) if T34(v(k, 2), v(k, 3))]             # A325431 = {v3 + [v2/2] even}
assert S34[:24] == [1, 2, 5, 7, 9, 10, 11, 12, 13, 14, 16, 17, 18, 19, 22, 23, 24, 25, 26, 29, 31, 32, 34, 35]


def gap_values(member_rule, complement, Lw=12):
    """The exact set of gaps between consecutive elements, over all k >= 1, by the residue/wildcard argument."""
    M = 32 * 27
    gaps = set()
    for r in range(M):
        idx = [r + i for i in range(Lw)]
        w2 = [i for i, j in enumerate(idx) if j % 32 == 0]
        w3 = [i for i, j in enumerate(idx) if j % 27 == 0]
        assert len(w2) <= 1 and len(w3) <= 1
        for b2, b3 in product((0, 1), repeat=2):            # free parity bits for v2 >= 5 and v3 >= 3
            mem = []
            for i, j in enumerate(idx):                   # j = 0 stands for k = 864t: both of its bits are free
                a2 = v(j, 2) if i not in w2 else 6 + (b2 if member_rule is HATI else 2 * b2)
                a3 = v(j, 3) if i not in w3 else 3 + b3
                m = member_rule(a2, a3)
                mem.append((not m) if complement else m)
            if not mem[0]:
                continue
            nxt = next((i for i in range(1, Lw) if mem[i]), None)
            gaps.add(nxt if nxt is not None else ('>=', Lw))
    return gaps


res = {
    'A325498 (gaps of A036668)': gap_values(HATI, False),
    'A325499 (gaps of A325424)': gap_values(HATI, True),
    'A325524 (gaps of A325431)': gap_values(T34, False),
    'A325525 (gaps of A325432)': gap_values(T34, True),
}
for name, g in res.items():
    print(name, sorted(g, key=str))
assert res['A325498 (gaps of A036668)'] == {1, 2, 3, 4}
assert res['A325499 (gaps of A325424)'] == {1, 2, 3, 4, 5, 6, 7}
assert res['A325524 (gaps of A325431)'] == {1, 2, 3}
assert res['A325525 (gaps of A325432)'] == {1, 2, 3, 4, 5, 6, 7, 9}
# the same sets from the actual sequences up to N
def gaps_of(seq):
    return {b - a for a, b in zip(seq, seq[1:])}
C23 = [k for k in range(1, N + 1) if k not in set(S23)]
C34 = [k for k in range(1, N + 1) if k not in set(S34)]
assert gaps_of(S23) == {1, 2, 3, 4} and gaps_of(C23) == set(range(1, 8))
assert gaps_of(S34) == {1, 2, 3} and gaps_of(C34) == {1, 2, 3, 4, 5, 6, 7, 9}
print('OK')
