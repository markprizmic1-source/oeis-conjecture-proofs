#!/usr/bin/env python3
"""A098056: row n has 2*round(n/4)-1 terms (n/2-1 if n == 2 mod 4), n >= 3.  Proof in notes/dec2026b/A098056.md.

Checks:
  1. enumeration of peakless Motzkin paths (n <= 18) with the factor count reproduces the listed terms;
  2. row lengths equal the formula for 3 <= n <= 18;
  3. the explicit constructions are peakless Motzkin paths reaching K(n), n <= 200.
"""
import re

DATA = [1, 1, 1, 2, 4, 8, 15, 2, 27, 9, 1, 48, 29, 5, 84, 80, 21, 147, 198, 74, 4, 257, 463, 230, 27, 1,
        451, 1033, 667, 125, 7, 796, 2235, 1811, 488, 43, 1413, 4727, 4694, 1676, 219, 6, 2526, 9828,
        11700, 5317, 946, 54, 1, 4544, 20192, 28252, 15813, 3696, 326, 9, 8226, 41100]


def paths(n):
    out = []

    def rec(p, ht):
        if len(p) == n:
            if ht == 0:
                out.append(p)
            return
        if n - len(p) < ht:
            return
        rec(p + 'u', ht + 1)
        rec(p + 'h', ht)
        if ht > 0 and not p.endswith('u'):
            rec(p + 'd', ht - 1)
    rec('', 0)
    return out


def k_of(p):
    c = 0
    for m in re.finditer(r'h+', p):
        i, j = m.start(), m.end()
        if i > 0 and j < len(p) and (p[i - 1], p[j]) in (('u', 'u'), ('d', 'd'), ('d', 'u')):
            c += 1
    return c


def is_peakless_motzkin(p):
    ht = 0
    for s in p:
        ht += {'u': 1, 'd': -1, 'h': 0}[s]
        if ht < 0:
            return False
    return ht == 0 and 'ud' not in p


def K(n):
    m, r = divmod(n, 4)
    return {0: 2*m - 2, 1: 2*m - 2, 2: 2*m - 1, 3: 2*m}[r]


def r_formula(n):
    return n//2 - 1 if n % 4 == 2 else 2*round(n/4) - 1


def construction(n):
    m, r = divmod(n, 4)
    if r == 3:
        return 'u' + 'hu'*m + 'h' + 'dh'*m + 'd'
    if r == 2:
        return 'u' + 'hu'*m + 'h' + 'dh'*(m - 1) + 'dd'
    base = construction(4*(m - 1) + 3)
    return base + ('h' if r == 0 else 'hh')


rows = []
for n in range(19):
    ps = paths(n)
    mx = max(k_of(p) for p in ps)
    rows.append([sum(1 for p in ps if k_of(p) == k) for k in range(mx + 1)])
assert [t for r in rows for t in r][:len(DATA)] == DATA
print("factor count reproduces the %d listed terms: OK" % len(DATA))
for n in range(3, 19):
    assert len(rows[n]) == r_formula(n) == K(n) + 1, n
print("row lengths = formula for 3 <= n <= 18: OK")
for n in range(3, 201):
    p = construction(n)
    assert len(p) == n and is_peakless_motzkin(p) and k_of(p) == K(n), n
    # upper bound min(n - 2U, 2U - 1) - 1 maximised over U >= 1
    assert max(min(n - 2*U, 2*U - 1) - 1 for U in range(1, n//2 + 1)) == K(n)
print("constructions reach K(n) and match the upper bound, n <= 200: OK")
print("OK")
