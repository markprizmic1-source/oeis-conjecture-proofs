#!/usr/bin/env python3
"""Detlefs's characterizations: A013929, A036234, A033199, A084865, A191059, A191060, A045468,
A072502, A171126, A050229, A067793. Write-up: notes/dec2026b/detlefs_short.md."""
from math import comb, prod
from sympy import divisor_count, factorint, isprime, n_order, prime, primepi, primerange, totient

F = [0, 1]
for _ in range(5000):
    F.append(F[-1] + F[-2])
sqfree = lambda m: all(e == 1 for e in factorint(m).values())
P = list(primerange(2, 4000))

# A013929
assert all(((prod(prime(k) for k in range(1, m + 1)) % m) != 0) == (m > 1 and not sqfree(m)) for m in range(1, 500))
# A036234
assert all(min(i for i in range(1, 300) if comb(k * prime(i), prime(i)) % prime(i) == k) == primepi(k) + 1
           for k in range(1, 200))
assert all((comb(k * prime(primepi(k)), prime(primepi(k))) % prime(primepi(k)) == 0) == isprime(k) for k in range(2, 400))
# A033199, A084865: discriminant -24 genera
assert [p for p in P if p % 6 == 1 and F[p] % 6 == 1] == [p for p in P if p % 24 in (1, 7)]
assert [p for p in P if (p % 6) * (F[p] % 6) == 25] == [p for p in P if p % 24 in (5, 11)]
assert [2, 3, 5, 11, 29, 53][:2] == [p for p in (2, 3) if any(2 * x * x + 3 * y * y == p for x in range(3) for y in range(3))]
# check the genus criteria by brute force below 4000
rep = lambda a, c, p: any(a * x * x + c * y * y == p for x in range(70) for y in range(70))
assert [p for p in P if rep(1, 6, p)] == [p for p in P if p % 24 in (1, 7)]
assert [p for p in P if rep(2, 3, p)] == [2, 3] + [p for p in P if p % 24 in (5, 11)]
# A191059
kron2 = lambda p: 1 if p % 8 in (1, 7) else -1
kron3 = lambda p: 1 if p % 3 == 1 else -1
assert all(((p % 6) * (F[p] % 6) == 5) == (kron2(p) * kron3(p) == -1) for p in P if p > 3)
# A191060
assert all((pow(p, 5, 11) == 10) == (pow(p, 5, 11) != 1 and p != 11) for p in P if p != 11)
# A045468
assert [p for p in P if pow(p, 6, 210) == 1] == [p for p in P if p % 5 in (1, 4)]
# A072502: runs of consecutive positive integers summing to n (length >= 1)
def runs(n):
    c = 0
    for L in range(1, n + 1):
        s = n - L * (L - 1) // 2
        if s <= 0:
            break
        if s % L == 0:
            c += 1
    return c
assert all((runs(n) == 3) == (divisor_count(2 * n) == divisor_count(n) + 3) for n in range(1, 3000))
# A171126
v = lambda n, p: (lambda f: f.get(p, 0))(factorint(n))
assert all((v(k, 2) + v(k, 3) == 1) == (divisor_count(36 * k) == 2 * divisor_count(6 * k)) for k in range(1, 3000))
# A050229
data = [1, 2, 3, 5, 11, 13, 19, 29, 37, 53, 59, 61, 67, 83, 101, 107, 131, 139, 149, 163, 173]
lin = lambda k: all(x % k in {pow(2, y, k) for y in range(max(k - 1, 1))} for x in range(1, k))
sq = lambda k: all((x * x) % k in {pow(2, y, k) for y in range(max(k - 1, 1))} for x in range(1, k))
assert [k for k in range(1, 174) if lin(k)] == data
assert [k for k in range(1, 30) if sq(k)] == [1, 2, 3, 4, 5, 7, 8, 11, 13, 17, 19, 23, 29]
assert all((k == 2 or (isprime(k) and n_order(2, k) == k - 1)) == lin(k) for k in range(2, 400))
# A067793
terms = [n for n in range(1, 2000) if not isprime(n) and 3 * totient(n) > 2 * n]
claim = [n for n in range(2, 2000) if not isprime(n) and (n * (n + 1) * (2 * n + 1) // 6) % n == 0]
assert claim == [n for n in range(2, 2000) if not isprime(n) and n % 2 and (n * n + 8) % 3 == 0]
bad = [n for n in claim if n not in terms]
assert bad[0] == 385 and 3 * totient(385) < 2 * 385
print('all Detlefs checks pass; A067793 counterexamples:', bad[:6])
