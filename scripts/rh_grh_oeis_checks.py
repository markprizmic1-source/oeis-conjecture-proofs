"""Finite checks for notes/rh_grh_oeis_consequences.md (Mark Vladimir Prizmic, 8-9 December 2026).

Run:  python3 rh_grh_oeis_checks.py        (needs mpmath; about two minutes)

Checks:
  A091901  a(n) - n = 28 for every term above 5040 (up to 20000)
  A211385  the terms up to 10^6 are 2, 3, 4, 5, 6, 8, 10, 12, 18, 30
  A306348  the terms up to 10^6 are 1, 2, 3, 4, 6, 12, 24, 60
  A139826  the squarefree members of the 65 idoneal numbers are the 37 listed
  A140411  among them exactly 1, 2, 5, 10, 13, 37, 58, 85, 130 are sums of at most two positive
           squares and not sums of three positive squares (also the only squarefree ones up to 10^5)
  A003644  the fundamental discriminants -d, d <= 60000, with one class per genus are the 65 listed
  A025051  a(n) - n = 18 for n > 444
"""
import math
import mpmath as mp

mp.mp.dps = 40
EG = mp.e ** mp.euler

N = 10**6
sigma = [0] * (N + 1)
for d in range(1, N + 1):
    for m in range(d, N + 1, d):
        sigma[m] += d
spf = list(range(N + 1))
for i in range(2, int(N ** 0.5) + 1):
    if spf[i] == i:
        for j in range(i * i, N + 1, i):
            if spf[j] == j:
                spf[j] = i


def prime_factors(n):
    s = set()
    while n > 1:
        p = spf[n]
        s.add(p)
        while n % p == 0:
            n //= p
    return s


# A091901 (complement of Robin's A067698 in n >= 3)
a091901 = [n for n in range(3, 20001) if sigma[n] < EG * n * mp.log(mp.log(n))]
assert {a091901[i] - (i + 1) for i in range(len(a091901)) if a091901[i] > 5040} == {28}
assert next(i + 1 for i, v in enumerate(a091901) if v > 5040) == 5013

# A211385 (Dedekind psi)
a211385 = []
for n in range(2, N + 1):
    prod = mp.mpf(1)
    for p in prime_factors(n):
        prod *= 1 + mp.mpf(1) / p
    if prod > EG * mp.log(mp.log(n)):
        a211385.append(n)
assert a211385 == [2, 3, 4, 5, 6, 8, 10, 12, 18, 30]

# A306348
a306348, H = [], mp.mpf(0)
for k in range(1, N + 1):
    H += mp.mpf(1) / k
    if mp.exp(H) * mp.log(H) <= sigma[k]:
        a306348.append(k)
assert a306348 == [1, 2, 3, 4, 6, 12, 24, 60]

IDONEAL = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 15, 16, 18, 21, 22, 24, 25, 28, 30, 33, 37, 40, 42, 45, 48, 57,
           58, 60, 70, 72, 78, 85, 88, 93, 102, 105, 112, 120, 130, 133, 165, 168, 177, 190, 210, 232, 240, 253, 273,
           280, 312, 330, 345, 357, 385, 408, 462, 520, 760, 840, 1320, 1365, 1848]


def squarefree(n):
    d = 2
    while d * d <= n:
        if n % (d * d) == 0:
            return False
        d += 1
    return True


sqf = [n for n in IDONEAL if squarefree(n)]
assert sqf == [1, 2, 3, 5, 6, 7, 10, 13, 15, 21, 22, 30, 33, 37, 42, 57, 58, 70, 78, 85, 93, 102, 105, 130, 133,
               165, 177, 190, 210, 253, 273, 330, 345, 357, 385, 462, 1365]


def is_sq(n):
    r = math.isqrt(n)
    return r * r == n


def le2_pos_squares(n):
    return is_sq(n) or any(is_sq(n - a * a) for a in range(1, math.isqrt(n) + 1) if n - a * a > 0)


def three_pos_squares(n):
    a = 1
    while 3 * a * a <= n:
        b = a
        while a * a + 2 * b * b <= n:
            r = n - a * a - b * b
            if r >= b * b and is_sq(r):
                return True
            b += 1
        a += 1
    return False


A140411 = [1, 2, 5, 10, 13, 37, 58, 85, 130]
assert [n for n in sqf if le2_pos_squares(n) and not three_pos_squares(n)] == A140411
assert [n for n in range(1, 100001) if squarefree(n) and le2_pos_squares(n) and not three_pos_squares(n)] == A140411


def is_fundamental(d):  # is -d a fundamental discriminant?
    if d % 4 == 3:
        return squarefree(d)
    if d % 4 == 0:
        m = d // 4
        return m % 4 in (1, 2) and squarefree(m)
    return False


def class_number(d):  # h(-d), counting reduced primitive forms
    D, h, a = -d, 0, 1
    while 3 * a * a <= d:
        for b in range(-a + 1, a + 1):
            if (b * b - D) % (4 * a) == 0:
                c = (b * b - D) // (4 * a)
                if c < a or (c == a and b < 0) or math.gcd(math.gcd(a, abs(b)), c) != 1:
                    continue
                h += 1
        a += 1
    return h


def omega(d):
    n, t, p = d, 0, 2
    while p * p <= n:
        if n % p == 0:
            t += 1
            while n % p == 0:
                n //= p
        p += 1
    return t + (1 if n > 1 else 0)


A003644 = [3, 4, 7, 8, 11, 15, 19, 20, 24, 35, 40, 43, 51, 52, 67, 84, 88, 91, 115, 120, 123, 132, 148, 163, 168, 187,
           195, 228, 232, 235, 267, 280, 312, 340, 372, 403, 408, 420, 427, 435, 483, 520, 532, 555, 595, 627, 660, 708,
           715, 760, 795, 840, 1012, 1092, 1155, 1320, 1380, 1428, 1435, 1540, 1848, 1995, 3003, 3315, 5460]
assert [d for d in range(3, 60001) if is_fundamental(d) and class_number(d) == 2 ** (omega(d) - 1)] == A003644

A025052 = {1, 2, 4, 6, 10, 18, 22, 30, 42, 58, 70, 78, 102, 130, 190, 210, 330, 462}
a025051 = [n for n in range(1, 3001) if n not in A025052]
assert a025051[443] == 461 and {a025051[i] - (i + 1) for i in range(444, len(a025051))} == {18}

print("all checks passed")
