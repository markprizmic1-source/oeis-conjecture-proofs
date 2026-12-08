#!/usr/bin/env python3
"""A276456 (J((-1+sqrt(-n))/2) rational: exactly 1, 3, 7, 11, 19, 27, 43, 67, 163) and A249647 (k | concat(k+1, k-1)).
Write-up: notes/dec2026b/A276456_A249647.md."""
from fractions import Fraction
from math import gcd

import mpmath as mp


def class_number(D):
    """Number of reduced primitive positive definite forms (a, b, c) with b^2 - 4ac = D < 0."""
    h, a = 0, 1
    while 3 * a * a <= -D:
        for b in range(-a + 1, a + 1):
            if (b * b - D) % (4 * a) == 0:
                c = (b * b - D) // (4 * a)
                if c >= a and gcd(gcd(a, abs(b)), c) == 1 and not (b < 0 and a == c):
                    h += 1
        a += 1
    return h


def disc(n):
    """Discriminant of the primitive form with root (-1 + sqrt(-n))/2, from 4t^2 + 4t + (1 + n) = 0."""
    g = gcd(4, 1 + n)
    return (16 - 16 * (1 + n)) // (g * g)


A276456 = [1, 3, 7, 11, 19, 27, 43, 67, 163]
# the thirteen class-number-one discriminants (orders included), recomputed for |D| <= 4000
assert [D for D in range(-3, -4001, -1) if D % 4 in (0, 1) and class_number(D) == 1] == \
    [-3, -4, -7, -8, -11, -12, -16, -19, -27, -28, -43, -67, -163]
assert [n for n in range(1, 1001) if class_number(disc(n)) == 1] == A276456
assert {disc(n) for n in A276456} == {-4, -3, -7, -11, -19, -27, -43, -67, -163}
assert class_number(disc(2)) == 2 and disc(2) == -32               # the Heegner number 2 drops out

# the rational values in the entry's examples, numerically (q-expansion of j via mpmath's kleinj = J)
mp.mp.dps = 60
examples = {1: Fraction(1), 3: Fraction(0), 7: Fraction(-125, 64), 11: Fraction(-512, 27), 19: Fraction(-512),
            27: Fraction(-64000, 9), 43: Fraction(-512000), 67: Fraction(-85184000), 163: Fraction(-151931373056000)}
for n, v in examples.items():
    tau = (-1 + mp.sqrt(-n)) / 2
    J = mp.kleinj(tau)
    assert abs(J - mp.mpf(v.numerator) / v.denominator) < mp.mpf(10) ** -30 * max(1, abs(v)), n


# ---- A249647 ----
A249647 = [1, 3, 9, 11, 33, 99, 111, 333, 999, 1111, 3333, 9999, 11111, 33333, 99999, 111111]
ok = lambda k: int(str(k + 1) + str(k - 1)) % k == 0
block = lambda k: any(len(str(k)) % len(b) == 0 and str(k) == b * (len(str(k)) // len(b))
                      for b in ('1', '3', '9', '142857'))
assert [k for k in range(1, 111112) if ok(k)] == A249647
assert all(ok(k) == block(k) for k in range(1, 300000))
assert ok(142857) and ok(142857142857) and block(142857142857)
# (A) "n | R(length(n))" (R = repunit) fails at the second term, 3; the intended "n | 10^length(n) - 1" holds
R = lambda l: (10 ** l - 1) // 9
assert R(1) % 3 != 0
assert all((10 ** len(str(k)) - 1) % k == 0 for k in A249647 + [142857, 142857142857])
print('all checks passed')
