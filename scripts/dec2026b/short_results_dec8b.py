#!/usr/bin/env python3
"""Four more short results: A225294 (terms even for n > 1), A320917 (sigma_3(p^k) divisible by p+1 for odd k),
A237604 (terms are 5 mod 8), A195040 (first differences of the columns).
Write-up: notes/dec2026b/short_results_dec8b.md."""
from fractions import Fraction


# A225294: A = sum_n x^n / prod_{k=1..n} (1 - k x A)
M = 30
A = [1] + [0] * M
for m in range(1, M + 1):                      # coefficient m from the defining equation (uses A[0..m-1] only)
    # compute RHS to order m with the current A (A[m] still 0: it does not enter [x^m] of the RHS)
    rhs = [0] * (M + 1)
    for n in range(0, m + 1):
        # x^n / prod_{k=1..n} (1 - k x A)
        s = [0] * (M + 1)
        s[n] = 1
        for k in range(1, n + 1):
            f = [0] + [k * c for c in A[:M]]   # k x A
            inv = [1] + [0] * M                # 1/(1 - f)
            for i in range(1, M + 1):
                inv[i] = sum(f[j] * inv[i - j] for j in range(1, i + 1))
            s = [sum(s[j] * inv[i - j] for j in range(i + 1)) for i in range(M + 1)]
        rhs = [r + t for r, t in zip(rhs, s)]
    A[m] = rhs[m]
DATA = [1, 1, 2, 6, 22, 92, 424, 2112, 11236, 63360, 376800, 2355016, 15430784, 105797968]
assert A[:len(DATA)] == DATA
assert all(a % 2 == 0 for a in A[2:])
# the mod-2 fixed point: with B = 1 + x, sum_n x^n (1 - x B)^(-ceil(n/2)) = 1 + x over GF(2)
L = 60
def mul2(p, q):
    r = [0] * (L + 1)
    for i, a in enumerate(p[:L + 1]):
        if a:
            for j, b in enumerate(q[:L + 1 - i]):
                r[i + j] ^= b
    return r
inv = [1] + [0] * L                            # 1/(1 + x + x^2) over GF(2)
for i in range(1, L + 1):
    inv[i] = (inv[i - 1] + (inv[i - 2] if i >= 2 else 0)) % 2
tot, powr = [1] + [0] * L, [1] + [0] * L
for n in range(1, L + 1):
    if n % 2 == 1:
        powr = mul2(powr, inv)                 # (1 + x + x^2)^(-ceil(n/2))
    term = [0] * n + powr[:L + 1 - n]
    tot = [(a + b) % 2 for a, b in zip(tot, term)]
assert tot == [1, 1] + [0] * (L - 1)
print('A225294: a(n) even for 2 <= n <= %d; and B = 1 + x solves the equation over GF(2) to x^%d' % (M, L))

# A320917: sigma_3(p^k) divisible by p + 1 for odd k
for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 97):
    for k in range(1, 40, 2):
        assert sum(p ** (3 * i) for i in range(k + 1)) % (p + 1) == 0
print('A320917: sigma_3(p^k) == 0 (mod p + 1) for odd k: checked for 12 primes and k < 40')

# A237604: D^2 + 4d with D odd, d | D, 1 < d < D is 5 (mod 8)
vals = sorted({D * D + 4 * d for D in range(3, 400, 2) for d in range(2, D) if D % d == 0})
assert vals[:15] == [93, 237, 245, 453, 469, 645, 741, 765, 1101, 1133, 1245, 1253, 1533, 1573, 2037]
assert all(v % 8 == 5 for v in vals)
print('A237604: all values D^2 + 4d (D < 400) are 5 (mod 8)')

# A195040: T(n,k) = k n^2/4 + (k-4)((-1)^n - 1)/8; first differences of column k
for k in range(3, 40):
    col = [Fraction(k * n * n, 4) + Fraction((k - 4) * ((-1) ** n - 1), 8) for n in range(0, 200)]
    diff = [col[n + 1] - col[n] for n in range(199)]
    want = [m for m in range(1, 10 ** 6) if m % k in (1 % k, (k - 1) % k)][:199]
    assert diff == want, k
print('A195040: for 3 <= k < 40 the first differences of column k are the numbers == 1 or k-1 (mod k), in order')
print('OK')
