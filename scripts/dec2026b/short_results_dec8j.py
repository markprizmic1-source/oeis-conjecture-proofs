#!/usr/bin/env python3
"""A249434, A249428 (the conjectured subsequence A006093) and A249151 (fixed points, one direction).
Write-up: notes/dec2026b/short_results_dec8j.md. Runs in about half a minute."""
from math import comb, prod

from sympy import primerange

A249151 = [1, 1, 2, 1, 4, 2, 6, 1, 2, 4, 10, 7, 12, 6, 4, 1, 16, 2, 18, 4, 6, 10, 22, 11, 4, 12, 2, 6, 28]   # n = 0..28
A249434 = [0, 1, 2, 4, 6, 10, 12, 16, 18, 22, 28, 30, 35, 36, 39, 40, 42, 46, 52, 58, 60, 62, 66, 70]
A249428 = [1, 2, 4, 6, 10, 11, 12, 16, 18, 22, 28, 30, 36, 40, 42, 46, 52, 58, 60, 66, 70, 72, 78, 82]


def v_rowprod(k, q):
    """v_q of prod_j C(k, j) = sum_i floor(k/q^i) * (q^i - 1 - (k mod q^i)) (Kummer, summed over j)."""
    s, qi = 0, q
    while qi <= k:
        s += (k // qi) * (qi - 1 - k % qi)
        qi *= q
    return s


def v_fact(m, q):
    s, qi = 0, q
    while qi <= m:
        s += m // qi
        qi *= q
    return s


def a249151(k):
    """Largest m with m! | prod_j C(k, j)."""
    m = 1
    while all(v_fact(m + 1, q) <= v_rowprod(k, q) for q in primerange(2, m + 2)):
        m += 1
    return m


# Kummer's formula against the actual products, and the entries' data
for k in range(60):
    P = prod(comb(k, j) for j in range(k + 1))
    for q in primerange(2, 60):
        v = 0
        while P % q == 0:
            P //= q
            v += 1
        assert v == v_rowprod(k, q)
assert [a249151(k) for k in range(1, 29)] == A249151[1:]
assert [k for k in range(0, 71) if a249151(k) >= k] == A249434
assert [n for n in range(1, 83) if a249151(2 * n + 1) == n] == A249428

# A006093 (p - 1) lies in A249434 and A249428; A249151(p - 1) = p - 1 and A249151(2p - 1) = p - 1
for p in primerange(2, 400):
    assert a249151(p - 1) == p - 1
    assert a249151(2 * p - 1) == p - 1

# The converse for A249151: no k < 2*10^6 with k + 1 composite has A249151(k) = k.
# With n = k + 1 = q^e u (q not dividing u): A249151(k) >= k iff R_q >= U_q - e for every q | n,
# and >= k + 1 iff R_q >= U_q for every q | n, where U_q = u (q^e - 1)/(q - 1) and
# R_q = sum_{i > e} floor(n/q^i) (q^i - 1 - (n mod q^i)).
def RU(n, q):
    e, u = 0, n
    while u % q == 0:
        u //= q
        e += 1
    R, qi = 0, q ** (e + 1)
    while qi <= n:
        R += (n // qi) * (qi - 1 - n % qi)
        qi *= q
    return e, R, u * (q ** e - 1) // (q - 1)

def crit(k, plus_one):
    n = k + 1
    m, qs, p = n, [], 2
    while p * p <= m:
        if m % p == 0:
            qs.append(p)
            while m % p == 0:
                m //= p
        p += 1
    if m > 1:
        qs.append(m)
    for q in qs:
        e, R, U = RU(n, q)
        if R < U - (0 if plus_one else e):
            return False
    return True

assert all((a249151(k) >= k) == crit(k, False) and (a249151(k) >= k + 1) == crit(k, True) for k in range(1, 300))

N = 2 * 10 ** 6
spf = list(range(N + 1))
for p in range(2, int(N ** 0.5) + 1):
    if spf[p] == p:
        for m in range(p * p, N + 1, p):
            if spf[m] == m:
                spf[m] = p
for n in range(4, N + 1):
    if spf[n] == n:
        continue                       # n prime: k = n - 1 is a fixed point
    qs, m = [], n
    while m > 1:
        p = spf[m]
        qs.append(p)
        while m % p == 0:
            m //= p
    ok_k, ok_k1 = True, True
    for q in qs:
        e, R, U = RU(n, q)
        if R < U - e:
            ok_k = False
            break
        if R < U:
            ok_k1 = False
    assert not (ok_k and not ok_k1), n - 1
print('all checks passed')
