#!/usr/bin/env python3
"""A380544: the terms are 0 and the numbers 1^m 0^d 1^m; bit lengths A000267 and zero counts A082375 (shifted by one).
Write-up: notes/dec2026b/A380544.md."""
from math import isqrt

A380544 = [0, 3, 5, 9, 15, 17, 27, 33, 51, 63, 65, 99, 119, 129, 195, 231, 255, 257, 387, 455, 495, 513, 771, 903,
           975, 1023, 1025, 1539, 1799, 1935]
A000267 = [1, 2, 3, 3, 4, 4, 5, 5, 5, 6, 6, 6, 7, 7, 7, 7, 8, 8, 8, 8, 9, 9, 9, 9, 9, 10, 10, 10, 10, 10]   # offset 0
A082375 = [0, 1, 2, 0, 3, 1, 4, 2, 0, 5, 3, 1, 6, 4, 2, 0, 7, 5, 3, 1, 8, 6, 4, 2, 0, 9, 7, 5, 3, 1]       # offset 0


def a073138(k):          # largest number with the same numbers of 0's and 1's as k
    if k == 0:
        return 0
    L, w = k.bit_length(), bin(k).count('1')
    return ((1 << w) - 1) << (L - w)


a038573 = lambda k: (1 << bin(k).count('1')) - 1
values = sorted({a073138(k) ^ a038573(k) for k in range(1 << 18)})
pal = sorted({0} | {(((1 << m) - 1) << (m + d)) | ((1 << m) - 1) for L in range(2, 19) for m in range(1, L // 2 + 1)
                    for d in [L - 2 * m]})
assert values[:len(A380544)] == A380544
assert [v for v in values if v < 1 << 17] == [v for v in pal if v < 1 << 17]
assert all(sum(l // 2 for l in range(1, L + 1)) == L * L // 4 for L in range(1, 200))
assert all(min(L for L in range(1, 400) if L * L // 4 >= j) == isqrt(4 * j - 3) + 1 for j in range(1, 5000))
# the entry's a(n+1) is values[n] (offset 1); the claims hold for a(n+2), i.e. with the index shifted by one
for n in range(len(A000267)):
    t = pal[n + 1]                                 # = a(n+2)
    assert t.bit_length() == A000267[n] + 1
    assert t.bit_length() - bin(t).count('1') == A082375[n]
assert pal[1].bit_length() != A000267[1] + 1      # as written (a(n+1) with n = 1) the bit-length claim fails
print('all checks passed')
