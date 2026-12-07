#!/usr/bin/env python3
"""A211100: number of Lyndon factors of the binary expansion of n.
The comment's 'first time a(n) = k at n = 2^(k-1)+1' is off by one: it is n = 2^(k-1).  See notes/dec2026b/A211100.md.
"""
DATA = [1, 1, 2, 2, 3, 2, 3, 3, 4, 2, 3, 2, 4, 3, 4, 4, 5, 2, 3, 2, 4, 3, 3, 2, 5, 3, 4, 3, 5, 4, 5, 5, 6, 2,
        3, 2, 4, 2, 3, 2, 5, 3, 4, 2, 4, 3, 3, 2, 6, 3, 4, 3, 5, 4, 4, 3, 6, 4, 5, 4, 6, 5, 6, 6, 7, 2, 3, 2,
        4, 2, 3, 2, 5, 3, 3, 2, 4, 2, 3, 2, 6, 3, 4, 3, 5, 4, 3, 2, 5, 3, 4, 3, 4, 3, 3, 2, 7, 3, 4, 3, 5, 3,
        4, 3, 6, 4, 5, 3, 5, 4, 4, 3, 7, 4, 5, 4, 6, 5, 5, 4, 7]


def duval(s):
    """Lyndon factorization (Duval's algorithm), returns the list of factors."""
    out, i, n = [], 0, len(s)
    while i < n:
        j, k = i + 1, i
        while j < n and s[k] <= s[j]:
            k = i if s[k] < s[j] else k + 1
            j += 1
        while i <= k:
            out.append(s[i:i + j - k])
            i += j - k
    return out


def a(n):
    return len(duval(bin(n)[2:]))


assert [a(n) for n in range(len(DATA))] == DATA
print("listed terms: OK")
first = {}
for n in range(0, 2**20 + 1):
    first.setdefault(a(n), n)
for k in range(2, 21):
    assert first[k] == 2**(k - 1), k
assert first[1] == 0
print("least n with a(n) = k is 2^(k-1), 2 <= k <= 20: OK")
for k in range(3, 61):
    assert a(2**(k - 1) + 1) == 2 and a(2**(k - 1)) == k
print("a(2^(k-1)+1) = 2 and a(2^(k-1)) = k for 3 <= k <= 60: OK")
print("OK")
