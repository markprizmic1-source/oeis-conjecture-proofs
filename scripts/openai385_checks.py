"""Independent numerical checks of two claims in OpenAI's family-385 preprints (14 Dec 2026).

1. "Beal's conjecture and primes of order three", Theorem 8.1:
   for integers x >= 2 and n >= 12, some prime divides N_n(x) = (x^n - 1)/(x - 1)
   exactly once or twice.  Checked here for 2 <= x <= 100 and 12 <= n <= 36.
   Also lists the 3-full N_n(x) with 3 <= n <= 11, 2 <= x <= 100 (context: why n >= 12).

2. "The Erdos-Mollin-Walsh conjecture and gaps in powerful progressions", Theorem 1.1
   (cases d = 1, 2): no powerful n - d, n, n + d.  Checked for all powerful numbers <= 1e14.

Method for 1.  Strip primes <= B = 1e5 from N via a gcd with their product and test their
exponents.  Otherwise use N = prod_{d | n, d > 1} Phi_d(x); a prime p > B > n divides exactly
one Phi_d(x), so it suffices that some cofactor Phi_d(x) / (its primes <= B) is a prime, is
< B^3 (then all its prime exponents are <= 2), or factors (sympy.factorint) with a prime of
exponent 1 or 2.  Primality is gmpy2/sympy BPSW (probable primes above 2^64).

Usage: python openai385_checks.py OUTDIR
"""
import csv
import math
import sys
from collections import Counter
from pathlib import Path

import gmpy2
import numpy as np
import sympy
from gmpy2 import mpz
from sympy import Poly, Symbol, cyclotomic_poly, divisors

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
OUT.mkdir(parents=True, exist_ok=True)

# ---------- Check 1: Theorem 8.1 ----------
B = 10**5
P = mpz(1)
for p in sympy.primerange(2, B + 1):
    P *= p
B3 = mpz(B) ** 3
X_ = Symbol("X")
_cyc = {}


def phi(d, x):
    if d not in _cyc:
        _cyc[d] = [int(c) for c in Poly(cyclotomic_poly(d, X_), X_).all_coeffs()]
    v = mpz(0)
    for c in _cyc[d]:
        v = v * x + c
    return v


def strip_small(c):
    g = gmpy2.gcd(c, P)
    while g > 1:
        c //= g
        g = gmpy2.gcd(c, g)
    return c


def witness(x, n):
    """How a prime of exponent 1 or 2 in N_n(x) was found; 'NONE' if N_n(x) is 3-full."""
    N = (mpz(x) ** n - 1) // (x - 1)
    for p in sympy.factorint(int(gmpy2.gcd(N, P))):
        if gmpy2.remove(N, p)[1] in (1, 2):
            return "small_prime"
    hard = []
    for d in divisors(n)[1:]:
        c = strip_small(phi(d, mpz(x)))
        if c == 1:
            continue
        if gmpy2.is_prime(c) or c < B3:
            return "large_prime"
        hard.append(c)
    for c in hard:
        if any(e in (1, 2) for e in sympy.factorint(int(c)).values()):
            return "factored_cofactor"
    return "NONE"


rows = [(x, n, witness(x, n)) for x in range(2, 101) for n in range(12, 37)]
with open(OUT / "thm81_cases.csv", "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["x", "n", "how_a_prime_of_order_1_or_2_was_found"])
    w.writerows(rows)
counts = Counter(r[2] for r in rows)
print("Theorem 8.1, 2<=x<=100, 12<=n<=36:", dict(counts), "cases:", len(rows))

small_3full = []
for n in range(3, 12):
    for x in range(2, 101):
        N = (x**n - 1) // (x - 1)
        if min(sympy.factorint(N).values()) >= 3:
            small_3full.append((x, n, N))
print("3-full N_n(x) with 3<=n<=11, 2<=x<=100:", small_3full)

# ---------- Check 2: Erdos-Mollin-Walsh, d = 1, 2 ----------
X = 10**14
bmax = int(round(X ** (1 / 3))) + 2
sf = np.ones(bmax + 1, bool)
sf[0] = False
for p in range(2, math.isqrt(bmax) + 1):
    sf[p * p :: p * p] = False
chunks = []
for b in range(1, bmax + 1):
    if sf[b] and b**3 <= X:
        a = np.arange(1, math.isqrt(X // b**3) + 1, dtype=np.int64)
        chunks.append(a * a * (b**3))
pw = np.unique(np.concatenate(chunks))  # every powerful number <= X is a^2 b^3, b squarefree


def member(v):
    i = np.minimum(np.searchsorted(pw, v), len(pw) - 1)
    return pw[i] == v


p1, p2 = member(pw + 1), member(pw + 2)
t1 = int((p1 & member(pw + 2)).sum())
t2 = int((p2 & member(pw + 4)).sum())
emw = (
    f"Powerful numbers <= 1e14: {len(pw)}\n"
    f"Pairs (n, n+1), n+1 <= 1e14: {int(p1.sum())}\n"
    f"Triples (n, n+1, n+2): {t1}\n"
    f"Pairs (n, n+2), n+2 <= 1e14: {int(p2.sum())} (smaller terms: {pw[p2].tolist()})\n"
    f"Triples (n, n+2, n+4): {t2}\n"
)
(OUT / "emw_check.txt").write_text(emw)
print(emw)
