#!/usr/bin/env python3
"""A258936: g.f. Sum_{n in Z} x^n (1 - 2^n x^n)^n; a(p) = 1 - 2^(p+1) for primes p >= 3 (Bala).
Proof in notes/dec2026b/A258936.md."""
from math import comb
from sympy import isprime

DATA = [-1, -3, 7, -15, 89, -63, 121, -255, 3521, -13119, 18273, -4095, -40319, -16383, 425089, -2676735,
        6141953, -262143, -22487551, -1048575, 173791233, -356171775, 176138241, -16777215, 2378907649,
        -5430575103, 3355336705, -38913703935, 164745740289, -1073741823, -770681831423]
M = 200


def binom(a, b):
    return comb(a, b) if 0 <= b <= a else 0


# direct expansion of the bilateral sum to x^M
coef = [0] * (M + 1)
coef[0] += 1                                             # n = 0
for n in range(1, M + 1):                                # n >= 1: x^n (1 - 2^n x^n)^n
    for j in range(0, n + 1):
        e = n * (1 + j)
        if e > M:
            break
        coef[e] += comb(n, j) * (-(2**n))**j
for N in range(1, M + 2):                                # n = -N: (-1)^N 2^(N^2) x^(N^2-N) (1 - 2^N x^N)^(-N)
    if N * N - N > M:
        break
    j = 0
    while N * N - N + N * j <= M:
        coef[N * N - N + N * j] += (-1)**N * 2**(N * N) * comb(N + j - 1, j) * 2**(N * j)
        j += 1
assert coef[:len(DATA)] == DATA
print("direct expansion reproduces the %d listed terms: OK" % len(DATA))


def formula(m):
    s = 0
    for n in range(1, m + 1):
        if m % n == 0:
            s += binom(n, m // n - 1) * (-(2**n))**(m // n - 1)
    for N in range(1, m + 1):
        if m % N == 0 and m // N - N + 1 >= 0:
            s += (-1)**N * 2**(N * N) * binom(m // N, m // N - N + 1) * 2**(m - N * N + N)
    return s


assert all(formula(m) == coef[m] for m in range(1, M + 1))
assert all(coef[p] == 1 - 2**(p + 1) for p in range(3, M + 1) if isprime(p))
assert coef[2] == 7
print("divisor formula for 1 <= m <= %d and a(p) = 1 - 2^(p+1) for primes 3 <= p <= %d: OK" % (M, M))
print("OK")
