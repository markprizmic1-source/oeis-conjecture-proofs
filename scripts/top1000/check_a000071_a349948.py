"""Bala's conjectures in A000071 and A349948: {a(k^n)} is a strong divisibility sequence.
Lemma: for f in Z[x] and c_n = f^(n)(0), gcd(c_n, c_m) = |c_gcd(n,m)|.
A000071: a(N) = F(N) - 1; for odd k and odd N, F(kN) = P_k(F(N)) with P_k in Z[x]; so a(k^n) = Q^(n)(0), Q(y) = P_k(y+1) - 1.
A349948: a(N) = V(N) - 4, V(N) = (2+sqrt3)^N + (2-sqrt3)^N; V(kN) = D_k(V(N)) (Dickson); a(k^n) = R^(n)(0), R(y) = D_k(y+4) - 4."""
from math import gcd, comb
import random
def fib(n):                      # fast doubling, returns F(n)
    def fd(n):
        if n == 0: return (0, 1)
        a, b = fd(n >> 1); c = a * (2 * b - a); d = a * a + b * b
        return (d, c + d) if n & 1 else (c, d)
    return fd(n)[0]
def P(k, x):                      # F(kN) for odd k, odd N, as a polynomial in x = F(N)
    return sum((-1) ** j * (k * comb(k - j, j) // (k - j)) * 5 ** ((k - 1) // 2 - j) * x ** (k - 2 * j) for j in range((k - 1) // 2 + 1))
def V(n):                         # (2+sqrt3)^n + (2-sqrt3)^n
    a, b = 2, 4
    for _ in range(n): a, b = b, 4 * b - a
    return a
def D(k, s):                      # Dickson D_k(s, 1): u^k + u^-k where s = u + 1/u
    a, b = 2, s
    for _ in range(k): a, b = b, s * b - a
    return a
# polynomial identities
for k in range(1, 16, 2):
    for N in range(1, 60, 2): assert fib(k * N) == P(k, fib(N)), (k, N)
for k in range(1, 12):
    for N in range(0, 40): assert V(k * N) == D(k, V(N)), (k, N)
print("F(kN) = P_k(F(N)) (odd k <= 15, odd N < 60); V(kN) = D_k(V(N)) (k <= 11, N < 40)")
# OEIS data
assert [fib(n) - 1 for n in range(1, 12)] == [0, 0, 1, 2, 4, 7, 12, 20, 33, 54, 88]
assert [V(n) - 4 for n in range(1, 8)] == [0, 10, 48, 190, 720, 2698, 10080]
# the strong divisibility property itself
a71 = lambda n: fib(n) - 1
a48 = lambda n: V(n) - 4
for k in (3, 5, 7, 9, 11, 13):
    top = max(e for e in range(1, 20) if k ** e <= 600000)
    for n in range(1, top + 1):
        for m in range(1, top + 1):
            assert gcd(a71(k ** n), a71(k ** m)) == a71(k ** gcd(n, m)), (k, n, m)
for k in (2, 3, 4, 5, 6, 7, 10):
    top = max(e for e in range(1, 30) if k ** e <= 20000)
    for n in range(1, top + 1):
        for m in range(1, top + 1):
            assert gcd(a48(k ** n), a48(k ** m)) == a48(k ** gcd(n, m)), (k, n, m)
print("A000071: gcd(a(k^n), a(k^m)) = a(k^gcd(n,m)) checked for odd k <= 13, k^n <= 6e5")
print("A349948: same checked for k in {2,3,4,5,6,7,10}, k^n <= 2e4")
# even k fails for A000071 (why Bala restricts to odd k): k = 2, n = 1, m = 2
print("A000071, k=2: gcd(a(2), a(4)) =", gcd(a71(2), a71(4)), "but a(2) =", a71(2))
