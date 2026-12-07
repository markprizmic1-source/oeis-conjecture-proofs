#!/usr/bin/env python3
"""A250656 (and A250652-A250655, A250657-A250661): T(n,k) = (k+1)(k+4) 2^(n-1) - k.
Proof in notes/dec2026b/A250656.md.

Checks:
  1. brute-force enumeration of all arrays with at most 20 cells;
  2. the edge description (Step 1) against the definition for all pairs of words, C <= 10;
  3. transfer-matrix counts for C <= 10, n <= 40;
  4. the listed terms of the ten entries.
"""
import itertools
import os
import re


def T(n, k):
    return (k + 1) * (k + 4) * 2**(n - 1) - k


def ok_pair(r, s):
    C = len(r)
    for j in range(1, C):                                   # (A)
        if r[j] - r[j - 1] > s[j] - s[j - 1]:
            return False
    m = [min(r[j], s[j]) for j in range(C)]                 # (B)
    return all(m[j] <= m[j + 1] for j in range(C - 1))


def brute(n, k):
    R, C = n + 1, k + 1
    words = list(itertools.product((0, 1), repeat=C))
    cnt = 0
    for arr in itertools.product(words, repeat=R):
        if all(ok_pair(arr[i - 1], arr[i]) for i in range(1, R)):
            cnt += 1
    return cnt


for n in range(1, 10):
    for k in range(0, 10):
        if (n + 1) * (k + 1) <= 20:
            assert brute(n, k) == T(n, k), (n, k)
print("brute force (<= 20 cells): OK")


def predicted_edge(r, s):
    C = len(r)
    w = ''.join(map(str, r)); t = ''.join(map(str, s))
    # (i): r = 1^p 0^(C-p), s = 0^q 1^(C-q), p <= q <= C-1
    for p in range(C + 1):
        for q in range(p, C):
            if w == '1'*p + '0'*(C - p) and t == '0'*q + '1'*(C - q):
                return True
    # (ii): r = 1^p w', s = 0^p w', w' in 0*1*
    for p in range(C + 1):
        if w[:p] == '1'*p and re.fullmatch(r'0*1*', w[p:]) and t == '0'*p + w[p:]:
            return True
    return False


for C in range(1, 11):
    words = list(itertools.product((0, 1), repeat=C))
    for r in words:
        for s in words:
            assert ok_pair(r, s) == predicted_edge(r, s), (r, s)
print("edge description = definition for C <= 10: OK")

for C in range(1, 11):
    words = list(itertools.product((0, 1), repeat=C))
    succ = [[j for j, s in enumerate(words) if ok_pair(r, s)] for r in words]
    v = [1] * len(words)
    for n in range(1, 41):
        v = [sum(v[j] for j in succ[i]) for i in range(len(words))]
        assert sum(v) == T(n, C - 1), (n, C)
print("transfer-matrix counts for C <= 10, n <= 40: OK")

DATA = {
    'A250652': [9, 34, 109, 316, 859, 2234, 5625, 13816, 33271, 78838, 184309, 425972, 974835],
    'A250653': [49, 103, 211, 427, 859, 1723, 3451, 6907, 13819, 27643, 55291, 110587, 221179],
    'A250654': [64, 134, 274, 554, 1114, 2234, 4474, 8954, 17914, 35834, 71674, 143354, 286714],
    'A250655': [81, 169, 345, 697, 1401, 2809, 5625, 11257, 22521, 45049, 90105, 180217, 360441],
    'A250656': [9, 16, 19, 25, 34, 39, 36, 53, 70, 79, 49, 76, 109, 142, 159, 64, 103, 156, 221, 286],
    'A250657': [39, 70, 109, 156, 211, 274, 345, 424, 511, 606, 709, 820, 939, 1066, 1201],
    'A250658': [79, 142, 221, 316, 427, 554, 697, 856, 1031, 1222, 1429, 1652, 1891, 2146],
    'A250659': [159, 286, 445, 636, 859, 1114, 1401, 1720, 2071, 2454, 2869, 3316, 3795],
    'A250660': [319, 574, 893, 1276, 1723, 2234, 2809, 3448, 4151, 4918, 5749, 6644, 7603],
    'A250661': [639, 1150, 1789, 2556, 3451, 4474, 5625, 6904, 8311, 9846, 11509, 13300, 15219],
}
assert DATA['A250652'] == [T(n, n) for n in range(1, 14)]
for a, k in (('A250653', 5), ('A250654', 6), ('A250655', 7)):
    assert DATA[a] == [T(n, k) for n in range(1, len(DATA[a]) + 1)]
    assert all(T(n, k) == 3*T(n - 1, k) - 2*T(n - 2, k) for n in range(3, 60))
assert all(T(n, 5) == 27 * 2**n - 5 for n in range(1, 200))
anti = [T(i, d - i) for d in range(2, 8) for i in range(1, d)]
assert DATA['A250656'] == anti[:len(DATA['A250656'])]
for a, n in (('A250657', 3), ('A250658', 4), ('A250659', 5), ('A250660', 6), ('A250661', 7)):
    assert DATA[a] == [T(n, k) for k in range(1, len(DATA[a]) + 1)]
    assert all(T(n, k) == 2**(n - 1) * k * k + (5 * 2**(n - 1) - 1) * k + 2**(n + 1) for k in range(100))
print("listed terms of A250652-A250661: OK")
print("OK")
