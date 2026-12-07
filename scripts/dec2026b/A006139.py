#!/usr/bin/env python3
"""A006139: Bala's series Pi/2 = Sum_{n>=1} (-1)^(n-1) 4^n / (n a(n-1) a(n)).  Proof in notes/dec2026b/A006139.md."""
from fractions import Fraction as Fr
import mpmath as mp

DATA = [1, 2, 8, 32, 136, 592, 2624, 11776, 53344, 243392, 1116928, 5149696, 23835904, 110690816,
        515483648, 2406449152, 11258054144, 52767312896, 247736643584, 1164829376512, 5484233814016,
        25852072517632, 121997903495168]
N = 300
a = [1, 2]
for n in range(2, N + 1):
    t = 2 * (2 * n - 1) * a[n - 1] + 4 * (n - 1) * a[n - 2]
    assert t % n == 0
    a.append(t // n)
assert a[:len(DATA)] == DATA

# series of A = (1-4x-4x^2)^(-1/2) and of h = (1-4x-4x^2)^(-1/2) again; g = integral of h
# A satisfies (1-4x-4x^2) A' = (2+4x) A  ->  recurrence above; h = A
g = [Fr(0)] + [Fr(a[n - 1], n) for n in range(1, N + 1)]          # g' = A, g(0) = 0
v = [sum(Fr(a[k]) * g[n - k] for k in range(n + 1)) for n in range(N + 1)]
assert v[0] == 0 and v[1] == 1
for n in range(2, N + 1):
    assert n * v[n] == 2 * (2 * n - 1) * v[n - 1] + 4 * (n - 1) * v[n - 2]
print("V = A g satisfies the recurrence, v(0) = 0, v(1) = 1: OK")
partial = Fr(0)
for n in range(1, N + 1):
    W = a[n - 1] * v[n] - a[n] * v[n - 1]
    assert W == Fr((-4)**(n - 1), n)
    partial += Fr((-1)**(n - 1) * 4**n, n * a[n - 1] * a[n])
    assert partial == 4 * v[n] / a[n]
print("Casoratian W(n) = (-4)^(n-1)/n and partial sums = 4 v(N)/a(N), N <= %d: OK" % N)
mp.mp.dps = 110
s = mp.mpf(partial.numerator) / partial.denominator
assert abs(s - mp.pi / 2) < mp.mpf(10)**(-100)
print("sum to N = %d equals pi/2 to 100 digits: OK" % N)
print("OK")
