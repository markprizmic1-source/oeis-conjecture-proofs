#!/usr/bin/env python3
"""A185072 / A229128: checks for the note A185072.md.

1. Builds A(x) = sum a(n) x^n from a(0) = a(1) = 1 and the rule
   [x^n] A(x)^(n^2+1) = 0 for n >= 2, checking that every division is exact,
   and compares with the data in the entry.
2. Shows that the name's literal rule [x^n] A(x)^(n^2-2n+2) = 0 fails
   (n = 2, 4, 5, ...), while [x^(n-1)] A(x)^(n^2-2n+2) = 0 holds for n >= 3.
3. Checks (n+1) | [x^n] A(x)^2 (so A229128 is integral) for n < N.
4. Checks the valuation lemma v_p([y^j] A^(p^a s)) >= a - v_p(j) on small cases.
"""
import sys

N = int(sys.argv[1]) if len(sys.argv) > 1 else 160

DATA = [1, 1, -2, 6, -28, 70, -1446, -22302, -855032, -33435486,
        -1541257250, -80299386706]


def power(a, m, n):
    """Coefficients 0..n of A^m (A[0] = 1, m any integer), J.C.P. Miller."""
    p = [0] * (n + 1)
    p[0] = 1
    for k in range(1, n + 1):
        s = 0
        for j in range(1, k + 1):
            if j < len(a) and a[j]:
                s += (m * j - (k - j)) * a[j] * p[k - j]
        assert s % k == 0
        p[k] = s // k
    return p


def build(N):
    a = [1, 1]
    for n in range(2, N):
        a.append(0)
        m = n * n + 1
        c = power(a, m, n)[n]
        assert c % m == 0, ("division not exact", n)
        a[n] = -c // m
    return a


def vp(x, p):
    if x == 0:
        return 10 ** 9
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


a = build(N)
assert a[:len(DATA)] == DATA
print(f"A185072: {N} terms built with exact divisions; first {len(DATA)} match the entry")
if len(sys.argv) > 2:  # optional: path to the entry's b-file (b185072.txt)
    bf = {}
    for line in open(sys.argv[2]):
        t = line.split()
        if len(t) == 2 and not line.startswith('#'):
            bf[int(t[0])] = int(t[1])
    common = [n for n in bf if n < N]
    assert all(bf[n] == a[n] for n in common)
    print(f"matches the b-file at all {len(common)} common indices")

# literal name versus corrected rule
lit = [(n, power(a, n * n - 2 * n + 2, n)[n]) for n in range(2, 9)]
assert lit[0][1] == -3 and any(v != 0 for _, v in lit)
assert all(power(a, n * n - 2 * n + 2, n - 1)[n - 1] == 0 for n in range(3, 40))
print("name as printed fails:", lit[:4], "...; [x^(n-1)] A^(n^2-2n+2) = 0 holds for 3 <= n < 40")

sq = power(a, 2, N - 1)
assert all(sq[n] % (n + 1) == 0 for n in range(N))
b = [sq[n] // (n + 1) for n in range(N)]
assert b[:12] == [1, 1, -1, 2, -8, 10, -372, -6014, -194140, -6851310,
                  -286013372, -13629729990]
print(f"(n+1) | [x^n] A^2 for all n < {N}; A229128 starts {b[:8]}")

# valuation lemma on the actual series and a few exponents
for p in (2, 3, 5):
    for aa in range(0, 4):
        for s in (1, 2, 3):
            e = p ** aa * s
            if e > 60:
                continue
            q = power(a, e, 60)
            assert all(vp(q[j], p) >= aa - vp(j, p) for j in range(1, 61)), (p, aa, s)
print("lemma v_p([y^j] A^(p^a s)) >= a - v_p(j) checked for p in {2,3,5}, p^a s <= 60, j <= 60")
print("OK")
