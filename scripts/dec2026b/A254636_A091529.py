#!/usr/bin/env python3
"""A254636 versus A091529: they differ at n = 1092 and 3510 (Wieferich primes 1093, 3511).
Write-up: notes/dec2026b/A254636_A091529.md. Runs in a few seconds."""
from fractions import Fraction
from math import factorial

from sympy import isprime, primerange

A091529 = [1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 16, 18, 21, 22, 25, 28, 30, 33, 36, 37, 40, 42, 45, 46, 52, 57, 58, 60, 61,
           66, 70, 72, 73, 78, 81, 82, 85, 88, 93, 96, 100, 102, 105, 106, 108, 112, 117, 121, 126, 130, 133, 136, 138,
           141, 145, 148, 150, 156, 157, 162, 165, 166, 172, 177]
A254636 = [0, 1, 2, 3, 4, 5, 6, 7, 9, 10, 12, 13, 16, 18, 21, 22, 25, 28, 30, 33, 36, 37, 40, 42, 45, 46, 52, 57, 58,
           60, 61, 66, 70, 72, 73, 78, 81, 82, 85, 88, 93, 96, 100, 102, 105, 106, 108, 112, 117, 121, 126, 130, 133,
           136, 138, 141, 145, 148, 150, 156, 157, 162, 165, 166, 172]


def S_mod(n):
    """sum_{k=1..n} H(k) k! (n-k)! mod n+1, with H(k) k! = |s(k+1, 2)| computed by c(k) = k c(k-1) + (k-1)!."""
    M = n + 1
    fact = [1] * (n + 1)
    for i in range(1, n + 1):
        fact[i] = fact[i - 1] * i % M
    s = c = 0
    for k in range(1, n + 1):
        c = (k * c + fact[k - 1]) % M
        s = (s + c * fact[n - k]) % M
    return s


def S_exact(n):
    H, s = Fraction(0), Fraction(0)
    for k in range(1, n + 1):
        H += Fraction(1, k)
        s += H * factorial(k) * factorial(n - k)
    assert s.denominator == 1
    return int(s) % (n + 1)


def not_xy(n):
    """n is not x*y + x + y with x >= y > 1, i.e. n + 1 has no factorization a*b with a, b >= 3."""
    N = n + 1
    return not any(N % a == 0 and N // a >= 3 for a in range(3, int(N ** 0.5) + 1))


assert all(S_mod(n) == S_exact(n) for n in range(1, 80))
assert [n for n in range(1, 178) if S_mod(n)] == A091529
assert [n for n in range(0, 173) if not_xy(n)] == A254636

# for a prime p = n + 1: S(p - 1) = q_p(2) = (2^(p-1) - 1)/p (mod p)
for p in primerange(3, 4000):
    assert S_mod(p - 1) == ((pow(2, p - 1, p * p) - 1) // p) % p

# the two sequences differ only at n = 3, 7, 8 and at n = p - 1 for the Wieferich primes p = 1093, 3511
diff = [n for n in range(1, 4000) if bool(S_mod(n)) != not_xy(n)]
assert diff == [3, 7, 8, 1092, 3510]
assert isprime(1093) and isprime(3511) and not_xy(1092) and not_xy(3510)
assert S_mod(1092) == 0 and S_mod(3510) == 0
print('all checks passed')
