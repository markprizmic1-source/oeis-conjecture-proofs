#!/usr/bin/env python3
"""Checks for the note on Bala's supercongruence conjecture for OEIS A183069
(case k = 1: a(np) == a(n) mod p^3).  Standard library only."""
from math import comb
from fractions import Fraction as Fr
ok = True
def check(c, m):
    global ok
    if not c: ok = False; print("FAIL", m)
def vp(x, p):
    x = Fr(x)
    if x == 0: return 10**9
    a, b, c = x.numerator, x.denominator, 0
    while a % p == 0: a //= p; c += 1
    while b % p == 0: b //= p; c -= 1
    return c
def C(n, k): return comb(n, k) if 0 <= k <= n else 0
def t(N, k): return Fr((N - k) * C(N + k - 1, k) ** 2, N)
def a(N): return sum(t(N, k) for k in range(N + 1))

# data and the L.g.f. form: a(N) = N * sum_{n+k=N} Cat(n,k)^2 / n, Cat(n,k) = n C(n+2k-1,k)/(n+k)
check([a(N) for N in range(1, 9)] == [1, 3, 19, 163, 1626, 17769, 206487, 2508195], "data")
for N in range(1, 25):
    check(a(N) == N * sum(Fr(n * C(n + 2 * (N - n) - 1, N - n), N) ** 2 / n for n in range(1, N + 1)), "lgf form")
    for k in range(N + 1):
        check(t(N, k).denominator == 1, "t integral")                     # ballot * binomial
        if k: check(t(N, k) == Fr(N * (N - k), k * k) * C(N + k - 1, k - 1) ** 2, "t for k>0")
        check(t(N, k) == Fr(N * (N - k), (N + k) ** 2) * C(N + k, k) ** 2, "t via C(N+k,k)")

PR = [5, 7, 11, 13, 17, 19, 23, 29, 31]
for p in PR:
    S1 = sum(Fr(1, x) for x in range(1, p)); S2 = sum(Fr(1, x * x) for x in range(1, p))
    HH = sum(Fr(1, i * x) for x in range(1, p) for i in range(1, x))
    check(vp(S1, p) >= 2 and vp(S2, p) >= 1 and vp(HH, p) >= 1, "harmonic facts")
    for n in range(1, 9 if p < 20 else 4):
        N = n * p
        for j in range(n):            # Lemma 1: blocks of non-multiples
            check(vp(sum(t(N, p * j + x) for x in range(1, p)), p) >= 3, f"Lemma1 p={p} n={n} j={j}")
        for j in range(n + 1):        # Lemma 2: multiples, termwise
            check(vp(t(N, p * j) - t(n, j), p) >= 3, f"Lemma2 p={p} n={n} j={j}")
        check(vp(a(N) - a(n), p) >= 3, f"Theorem p={p} n={n}")
        # Jacobsthal ratio
        for j in range(n + 1):
            check(vp(Fr(C(p * (n + j), p * j), C(n + j, j)) - 1, p) >= 3, "Jacobsthal")

# bridge to A003161 / A003162 (identity recorded in the OEIS; checked, not re-proved here)
def S3(m): return sum((C(m, k) - C(m, k - 1)) ** 3 for k in range(m // 2 + 1))
for n in range(1, 60):
    check(S3(2 * n - 1) == a(n) * C(2 * n - 1, n), f"bridge n={n}")

# numerical evidence for the full conjecture (k = 2, 3)
for p, n, k in [(5, 1, 2), (5, 2, 2), (5, 3, 2), (7, 1, 2), (7, 2, 2), (11, 1, 2), (5, 1, 3)]:
    check(vp(a(n * p ** k) - a(n * p ** (k - 1)), p) >= 3 * k, f"full conj p={p} n={n} k={k}")
print("all checks passed" if ok else "SOME CHECKS FAILED")
