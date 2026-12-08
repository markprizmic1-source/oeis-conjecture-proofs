#!/usr/bin/env python3
"""A257007 (Zagier-reduced forms of discriminant n^2-4), A264597 and A264598 (SL2(N) matrices of trace n).
Write-up: notes/dec2026b/A257007_A264598.md."""
from fractions import Fraction

from sympy import divisor_count, divisors

A257007 = [0, 0, 1, 3, 4, 7, 7, 12, 8, 20, 13, 18, 18, 31, 20, 31, 24, 39, 26, 53, 20, 66, 36, 36, 50]   # n = 1..25
A264597_rows = {2: [1], 3: [1, 1], 4: [3, 2, 1], 5: [4, 2, 1, 1], 6: [7, 3, 2, 1, 1], 7: [7, 3, 1, 1, 1, 1]}
A264598 = [2, 6, 8, 14, 14, 24, 16, 40, 26, 36, 36, 62, 40, 62, 48, 78, 52, 106, 40, 132, 72, 72, 100]  # n = 3..25


def zagier_reduced(n):
    """Forms [a, b, c] with a, c > 0, b > a + c and b^2 - 4ac = n^2 - 4 (then b >= n, b = n mod 2)."""
    D, out, b = n * n - 4, [], n
    while (b - 1) ** 2 >= b * b - D:          # a + c <= b - 1 and (a + c)^2 >= 4ac = b^2 - D
        ac = (b * b - D) // 4
        out += [(a, b, ac // a) for a in divisors(ac) if a + ac // a < b]
        b += 2
    return out


def matrices(n):
    """X = [p q; r s] with nonnegative entries, determinant 1 and trace n (n >= 3)."""
    return [(p, q, (p * (n - p) - 1) // q, n - p) for p in range(1, n) for q in divisors(p * (n - p) - 1)]


for n in range(3, 90):
    D = n * n - 4
    Z = zagier_reduced(n)
    Mn = matrices(n)
    tau_sum = sum(divisor_count(k * (n - k) - 1) for k in range(1, n))
    assert len(Mn) == tau_sum and 2 * len(Z) == tau_sum                     # Oudra; A264598 = 2*A257007
    # the bijection [a, b, c] -> [a - b + c, b - 2c, c] onto forms with A < 0 < C and A + B + C > 0
    img = {(a - b + c, b - 2 * c, c) for a, b, c in Z}
    half = {(A, B, C) for B in range(-n + 2, n - 1, 2) for C in divisors((D - B * B) // 4)
            for A in [-((D - B * B) // 4) // C] if A + B + C > 0}
    assert img == half
    # t(X) = (p+q)/(r+s): 0 < t < n, t != 1, and X -> JXJ = [s r; q p] inverts t
    ts = [Fraction(p + q, r + s) for p, q, r, s in Mn]
    assert all(0 < x < n and x != 1 for x in ts)
    assert sorted(Fraction(s + r, q + p) for p, q, r, s in Mn) == sorted(1 / x for x in ts)
    assert sum(1 for x in ts if x < 1) == len(Z)                           # first column of A264597
    # Kleban-Ozluk form: sum_b #{d | b(n-b)-1 : d < b} = #{X : q < p} = half
    assert sum(1 for b in range(1, n) for d in divisors(b * (n - b) - 1) if d < b) == len(Z)
    assert all((q < p) == (p >= q and r >= s) for p, q, r, s in Mn)      # q < p iff X ends with L

assert [len(zagier_reduced(n)) for n in range(3, 26)] == A257007[2:]
assert [len(matrices(n)) for n in range(3, 26)] == A264598
for n, row in A264597_rows.items():
    if n >= 3:
        bins = [0] * n
        for p, q, r, s in matrices(n):
            bins[int(Fraction(p + q, r + s))] += 1
        assert bins[:n - 1] == row and bins[n - 1] == 0
print('all checks passed')
