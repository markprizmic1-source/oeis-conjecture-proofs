#!/usr/bin/env python3
"""A007412 (432 is a noncube with 3-torsion on y^2 = x^3 - 432) and the A145609 index.
Write-up: notes/dec2026b/short_results_dec8f.md."""
from fractions import Fraction as F

x, y = F(12), F(36)
assert y * y == x ** 3 - 432
lam = 3 * x * x / (2 * y)
x2 = lam * lam - 2 * x
y2 = lam * (x - x2) - y
assert (x2, y2) == (x, -y)                       # 2P = -P, so P has order 3
assert round(432 ** (1 / 3)) ** 3 != 432          # 432 is not a cube
H = lambda m: sum(F(1, j) for j in range(1, m + 1))
num = [3, 25, 49, 761, 7381, 86021, 1171733, 2436559, 14274301, 55835135, 19093197]
den = [2, 12, 20, 280, 2520, 27720, 360360, 720720, 4084080, 15519504, 5173168]
assert all(H(2 * n) == F(num[n - 1], den[n - 1]) for n in range(1, 12))
assert H(4) != F(num[0], den[0])
print('A007412: (12, 36) has order 3 on y^2 = x^3 - 432; A145609/A145610 = H(2n)')
