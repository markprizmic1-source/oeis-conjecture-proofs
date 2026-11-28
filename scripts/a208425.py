#!/usr/bin/env python3
"""Checks for the partial proof of Z.-W. Sun's conjecture on OEIS A208425.

a(n) = sum_k T(n,k),  T(n,k) = (n+k)! / ((n-2k)! k!^3) = C(n+k,2k) C(2k,k) C(n-k,k).
Standard library only.
"""
from fractions import Fraction as Fr
from math import comb, factorial as F

PRIMES = [5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43]

def T(n, k):
    return F(n + k) // (F(n - 2 * k) * F(k) ** 3) if 0 <= 2 * k <= n else 0

def a(n):
    return sum(T(n, k) for k in range(n // 2 + 1))

def vp(x, p):
    x = Fr(x)
    if x == 0:
        return 10**9
    a_, b_, c = x.numerator, x.denominator, 0
    while a_ % p == 0: a_ //= p; c += 1
    while b_ % p == 0: b_ //= p; c -= 1
    return c

ok = True
def check(cond, msg):
    global ok
    if not cond:
        ok = False
        print("FAIL:", msg)

for p in PRIMES:
    n0 = (p - 1) // 2
    # Lemma 2 ingredients
    check(sum((-1)**r * Fr(comb(p - r, r), p - r) for r in range(1, n0 + 1)) == 0, f"Lucas identity p={p}")
    for r in range(1, n0 + 1):
        lhs = Fr(comb(p + r, 2 * r) * comb(2 * r, r))
        rhs = p * (-1)**(r - 1) * (1 + Fr(p, r)) / r
        check(vp(lhs - rhs, p) >= 3, f"C(p+r,2r)C(2r,r) expansion p={p} r={r}")
    check((a(p) - 1) % p**3 == 0, f"a(p)=1 mod p^3, p={p}")
    # Sun-Tauraso input
    check(vp(sum(Fr(comb(2 * r, r), r) for r in range(1, p)), p) >= 2, f"Sun-Tauraso p={p}")

# Lemma 1 (blocks) and Lemma 3 (Jacobsthal) and the theorem, for small p
for p in PRIMES[:6]:
    for n in range(1, 3 * p if p < 13 else 2 * p):
        for j in range(0, n // 2 + 1):
            blk = sum(T(p * n, p * j + r) for r in range(1, p))
            check(blk % p**3 == 0, f"block p={p} n={n} j={j}")
            check((T(p * n, p * j) - T(n, j)) % p**3 == 0, f"Jacobsthal p={p} n={n} j={j}")
        check((a(p * n) - a(n)) % p**3 == 0, f"a(pn)=a(n) mod p^3 p={p} n={n}")
        if n % p:
            check(vp(Fr(a(p * n) - a(n), (p * n) ** 3), p) >= 0, f"Sun's conjecture p={p} n={n}")

print("all checks passed" if ok else "SOME CHECKS FAILED")
