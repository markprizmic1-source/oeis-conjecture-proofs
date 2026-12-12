"""Completeness of OEIS A003171 and A330165 (orders of imaginary quadratic fields
with one class per genus), given Weinberger's bound for fundamental discriminants.

Plain Python 3, no dependencies. Runs in about 15 s.
See notes/dec2026/A003171_A330165_complete.md for the argument.
"""
import math


def factor(n):
    f, d = {}, 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def h_forms(D):
    """Number of reduced primitive positive definite forms of discriminant D < 0."""
    n, cnt, a = -D, 0, 1
    while 3 * a * a <= n:
        for b in range(-a + 1, a + 1):
            if (b * b + n) % (4 * a):
                continue
            c = (b * b + n) // (4 * a)
            if c < a or (c == a and b < 0):
                continue
            if math.gcd(math.gcd(a, abs(b)), c) != 1:
                continue
            cnt += 1
        a += 1
    return cnt


def is_fund(D):
    n = -D
    if D % 4 == 1:
        return all(e == 1 for e in factor(n).values())
    if n % 4:
        return False
    m = n // 4
    return m % 4 in (1, 2) and all(e == 1 for e in factor(m).values())


def mu(D):
    """Number of assigned genus characters; there are 2^(mu-1) genera."""
    n = -D
    r = len([p for p in factor(n) if p % 2])
    if n % 4 == 3:
        return r
    m = n // 4
    if m % 4 == 3:
        return r
    if m % 4 in (1, 2):
        return r + 1
    if m % 8 == 4:
        return r + 1
    return r + 2


def kron(d, p):
    if p == 2:
        if d % 2 == 0:
            return 0
        return 1 if d % 8 in (1, 7) else -1
    v = pow(d % p, (p - 1) // 2, p)
    return 0 if v == 0 else (1 if v == 1 else -1)


def one_class_per_genus(D):
    return h_forms(D) == 2 ** (mu(D) - 1)


# Step 1: fundamental discriminants with one class per genus. Weinberger (1973,
# Thm 1) + GRH for L(s, (d|.)) gives |d| <= 5460; we scan to 20000 as a check.
fund = [-n for n in range(3, 20001)
        if (-n) % 4 in (0, 1) and is_fund(-n) and one_class_per_genus(-n)]
print("fundamental:", len(fund), "largest |d|:", -min(fund))

# Step 2: conductor bound. h(f^2 d) >= h(d) phi(f) / u with u <= 3, h(d) = 2^(mu(d)-1)
# >= 2^(r(d)-1), and 2^(mu(D)-1) <= 2^(r(D)+1) (r = number of odd prime factors),
# so phi(f) / 2^r(f) <= 12. phi(f)/2^r(f) >= 0.365 sqrt(f), so f <= 1083.
def phi_over(f):
    ph = 1
    fa = factor(f) if f > 1 else {}
    for p, e in fa.items():
        ph *= (p - 1) * p ** (e - 1)
    return ph / 2 ** len([p for p in fa if p % 2])


FMAX = max(f for f in range(1, 2001) if phi_over(f) <= 12)
print("largest admissible conductor:", FMAX)

# Step 3: class number formula for orders.
res = set()
for d in fund:
    hd = h_forms(d)
    w = 6 if d == -3 else (4 if d == -4 else 2)
    for f in range(1, FMAX + 1):
        fa = factor(f) if f > 1 else {}
        num, den = hd * f, 1
        for p in fa:
            num *= p - kron(d, p)
            den *= p
        u = 1 if f == 1 else w // 2
        D = f * f * d
        if num // (den * u) == 2 ** (mu(D) - 1):
            res.add(-D)
res = sorted(res)

A000926 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 12, 13, 15, 16, 18, 21, 22, 24, 25, 28, 30, 33,
           37, 40, 42, 45, 48, 57, 58, 60, 70, 72, 78, 85, 88, 93, 102, 105, 112, 120,
           130, 133, 165, 168, 177, 190, 210, 232, 240, 253, 273, 280, 312, 330, 345,
           357, 385, 408, 462, 520, 760, 840, 1320, 1365, 1848]
A330165 = [3, 7, 11, 15, 19, 27, 35, 43, 51, 67, 75, 91, 99, 115, 123, 147, 163, 187,
           195, 235, 267, 315, 403, 427, 435, 483, 555, 595, 627, 715, 795, 1155, 1435,
           1995, 3003, 3315]
A003171 = sorted([4 * x for x in A000926] + A330165)
print("orders found:", len(res), "max:", max(res))
print("equals A003171:", res == A003171)
print("odd terms equal A330165:", [x for x in res if x % 2] == A330165)
print("direct form count of every hit:", all(one_class_per_genus(-D) for D in res))
print("direct scan |D| <= 20000 agrees:",
      [n for n in range(3, 20001) if (-n) % 4 in (0, 1) and one_class_per_genus(-n)] == res)
