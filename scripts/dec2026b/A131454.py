#!/usr/bin/env python3
"""A131454: 2 up, 2 down, ..., 2 up permutations of length 4n+3.  Proofs in notes/dec2026b/A131454.md.

Checks:
  1. e.g.f. simplification (1) and cos x cosh x = sum (-4)^j x^(4j)/(4j)!  (2);
  2. recurrence (3) reproduces the data; direct count of 2-up-2-down permutations, n <= 10;
  3. Theorem 1 (the -4/D formula) on the Taylor series;
  4. C(4n+3,4) == -n (mod 4) and a(n) == 1 - 2n (mod 8);
  5. Theorem 2: a(n) == 1 + 70n + 200n(n-1) (mod 1000);
  6. Theorem 4 (5-adic polynomial structure) for k <= 6, and v5(Delta^m a(n0)) >= m for m <= 4n0+3;
  7. Theorem 3: periodicity mod p (odd p <= 23) and p^2 (p in 3, 5, 7, 13, 17) with period | p^(k-1)(q-1)/4,
     and eventual periodicity mod 2^k (k <= 8);
  8. the numbers quoted in the remarks.
"""
from math import comb, factorial
import sympy as sp

NMAX = 400
DATA = [1, 71, 45541, 120686411, 908138776681, 15611712012050351, 531909061958526321421,
        32491881630252866646683891, 3302814916156503291298772711761,
        527393971346575736206847604137659031, 126355819963625435928020023737689391659701]

# 1. symbolic identities
x = sp.symbols('x')
egf_entry = (sp.exp(2*x) - 2*sp.sin(x)*sp.exp(x) - 1) / (2*sp.exp(x) + sp.cos(x)*(sp.exp(2*x) + 1))
egf = (sp.sinh(x) - sp.sin(x)) / (1 + sp.cos(x)*sp.cosh(x))
assert sp.simplify((egf_entry - egf).rewrite(sp.exp)) == 0
ser = sp.series(sp.cos(x)*sp.cosh(x), x, 0, 41).removeO()
assert sp.expand(ser - sum(sp.Rational((-4)**j, factorial(4*j))*x**(4*j) for j in range(11))) == 0
print("(1) and (2): OK")


# 2. recurrence (3)
def a_seq(M):
    a = []
    for n in range(M):
        s = sum(comb(4*n + 3, 4*j) * (-4)**j * a[n - j] for j in range(1, n + 1))
        assert (2 - s) % 2 == 0
        a.append((2 - s) // 2)
    return a


a = a_seq(NMAX)
assert a[:len(DATA)] == DATA


def count_signature(sig):
    f = [1]
    for s in sig:
        L = len(f) + 1
        pre = [0]
        for t in f:
            pre.append(pre[-1] + t)
        f = [pre[j] if s == 'U' else pre[L - 1] - pre[j] for j in range(L)]
    return sum(f)


def pattern(length):
    pat = []
    while len(pat) < length - 1:
        pat += ['U', 'U', 'D', 'D']
    return pat[:length - 1]


assert [count_signature(pattern(4*n + 3)) for n in range(11)] == a[:11]
print("recurrence reproduces the 11 data terms; direct permutation count agrees for n <= 10: OK")

# 3. Theorem 1: compare Taylor coefficients of -4/D with a(n)/(4n+3)!
D = 2*sp.exp(x) + sp.cos(x)*(sp.exp(2*x) + 1)
NT = 164
s4 = sp.series(-4/D, x, 0, NT).removeO()
for n in range((NT - 3)//4 + 1):
    if 4*n + 3 < NT:
        assert s4.coeff(x, 4*n + 3) * factorial(4*n + 3) == a[n]
print("Theorem 1 on the series to x^%d: OK" % (NT - 1))

# 4. mod 8
assert all((comb(4*n + 3, 4) + n) % 4 == 0 for n in range(NMAX))
assert all((a[n] - (1 - 2*n)) % 8 == 0 for n in range(NMAX))
print("C(4n+3,4) == -n (mod 4), a(n) == 1 - 2n (mod 8), n < %d: OK" % NMAX)

# 5. Theorem 2
assert all((a[n] - (1 + 70*n + 200*n*(n - 1))) % 1000 == 0 for n in range(NMAX))
assert all((a[n] - (1 + 70*n + 25*comb(n, 2))) % 125 == 0 for n in range(NMAX))
assert (a[2] - 2*a[1] + a[0]) == 45400
print("Theorem 2 (mod 1000), n < %d: OK" % NMAX)


# 6. Theorem 4
def vp(t, p):
    if t == 0:
        return 10**9
    v = 0
    while t % p == 0:
        t //= p
        v += 1
    return v


def diffs(seq, n0, M):
    row = seq[n0:n0 + M + 1]
    out = []
    for _ in range(M + 1):
        out.append(row[0])
        row = [row[i + 1] - row[i] for i in range(len(row) - 1)]
    return out


for k in range(1, 7):
    n_start = max(0, -(-(k - 3)//4))                       # smallest n with 4n+3 >= k
    d = diffs(a, n_start, k - 1)                           # Newton coefficients at n_start
    assert all(vp(d[m], 5) >= m for m in range(k))
    for n in range(n_start, NMAX):
        pred = sum(d[m] * comb(n - n_start, m) for m in range(k))
        assert (a[n] - pred) % 5**k == 0, (k, n)
for n0 in range(0, 12):
    d = diffs(a, n0, 60)
    assert all(vp(d[m], 5) >= m for m in range(min(60, 4*n0 + 3) + 1))
print("Theorem 4 for k <= 6 (n < %d), and 5^m | Delta^m a(n0) for m <= 4 n0 + 3: OK" % NMAX)


# 7. Theorem 3
def is_periodic_from(seq, m, start, T):
    return all((seq[i] - seq[i + T]) % m == 0 for i in range(start, len(seq) - T))


for p in [3, 5, 7, 11, 13, 17, 19, 23]:
    q = p if p % 4 == 1 else p*p
    for k in (1, 2):
        T = p**(k - 1) * (q - 1) // 4
        start = max(0, -(-(k - 3)//4))
        if 3*T >= NMAX:                    # period too long to test on NMAX terms
            assert k == 2 and p in (11, 19, 23)
            continue
        assert is_periodic_from(a, p**k, start, T), (p, k)
for k in range(1, 9):
    # eventual periodicity mod 2^k: find a period from the tail and confirm it
    m = 2**k
    assert is_periodic_from(a, m, 0, 2**(k - 1)), k
print("Theorem 3: mod p (odd p <= 23), mod p^2 (p = 3, 5, 7, 13, 17) with the stated periods; mod 2^k periodic (k <= 8): OK")

# 8. remarks
d0 = diffs(a, 0, 60)
assert all(vp(d0[m], 5) == 3 for m in range(4, 61))
for n0 in range(1, 6):
    d = diffs(a, n0, 60)
    assert all(vp(d[m], 5) == 4*n0 + 3 for m in range(4*n0 + 4, 61))


def min_period(seq, m, start):
    for T in range(1, len(seq)//3):
        if is_periodic_from(seq, m, start, T):
            return T


table = {m: min_period(a, m, 0) for m in [2, 4, 8, 16, 32, 64, 3, 9, 27, 5, 25, 125, 7, 49, 11, 13, 17, 19, 23]}
assert table == {2: 1, 4: 2, 8: 4, 16: 8, 32: 16, 64: 32, 3: 2, 9: 6, 27: 18, 5: 1, 25: 5, 125: 25,
                 7: 12, 49: 84, 11: 30, 13: 3, 17: 4, 19: 90, 23: 132}
assert min_period(a, 625, 1) == 125 and not is_periodic_from(a, 625, 0, 125)
for n0 in (0, 1, 2, 5):
    d = diffs(a, n0, 130)
    assert all(vp(d[m], 2) == m + vp(factorial(m), 2) for m in range(1, 131))
print("remarks (5-adic obstruction, minimal periods, 2-adic observation for m <= 130): OK")
print("OK")
