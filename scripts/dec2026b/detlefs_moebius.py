#!/usr/bin/env python3
"""Detlefs's first-order rational sequences: six Moebius iterations.
Write-up: notes/dec2026b/detlefs_moebius.md."""
from fractions import Fraction as F

CASES = {  # entry: (alpha, beta, (u0, v0)), start index, a(n), claimed s(n) in terms of a(n), n
    'A003462': ((2, 1), 0, 0, lambda n: F(3 ** n - 1, 2), lambda a, n: a / (a + 1)),
    'A052919': ((2, 1), 3, 1, lambda n: F(1 + 2 * 3 ** (n - 1)), lambda a, n: a / (a - 2)),
    'A168607': ((2, 1), 5, 1, lambda n: F(3 ** n + 2), lambda a, n: a / (a - 4)),
    'A057198': ((2, 1), 4, 0, lambda n: F(5 * 3 ** (n - 1) + 1, 2), lambda a, n: a / (a - 1)),
    'A083065': ((3, 2), 2, 0, lambda n: F(3 * 5 ** n + 1, 4), lambda a, n: 2 * a / (2 * a - 1)),
    'A152011': ((1, 2), 2, 1, lambda n: F(3 ** n - (-1) ** n, 2), lambda a, n: a / (a + (-1) ** n)),
}
FIRST = {'A003462': [0, 1, 4, 13, 40, 121], 'A052919': [2, 3, 7, 19, 55, 163], 'A168607': [3, 5, 11, 29, 83, 245],
         'A057198': [3, 8, 23, 68, 203, 608], 'A083065': [1, 4, 19, 94, 469, 2344], 'A152011': [1, 2, 4, 14, 40, 122]}
OFFSET = {'A057198': 1}           # all others have offset 0
FORMULA_FROM = {'A052919': 1, 'A152011': 1, 'A057198': 1}   # a(0) is given separately in these entries
for name, ((al, be), s0, start, a, claim) in CASES.items():
    off = OFFSET.get(name, 0)
    lo = FORMULA_FROM.get(name, off)
    assert [a(n) for n in range(lo, off + 6)] == FIRST[name][lo - off:], name
    s = F(s0)
    for n in range(start, start + 60):
        if n >= lo:
            assert claim(a(n), n) == s, (name, n)
        s = (al * s + be) / (be * s + al)
    print(name, 'claim holds for 60 steps')
