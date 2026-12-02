"""A015134: number of cycles (orbits) of v -> M v, M = [[0,1],[1,1]], on (Z/N)^2.
Orbit structure: (Z/N)^2 = Z[alpha]/N (alpha^2 = alpha + 1), M = multiplication by alpha.
Prime powers: inert p (p = +-2 mod 5), split p (p = +-1 mod 5), ramified p = 5; CRT: an orbit pair of
lengths (L1, L2) gives gcd(L1, L2) orbits of length lcm(L1, L2)."""
from math import gcd
from collections import Counter
from sympy import factorint, isprime, primerange
def brute(N):
    seen = bytearray(N * N); cnt = 0
    for s in range(N * N):
        if seen[s]: continue
        cnt += 1; x, y = divmod(s, N)
        while not seen[x * N + y]:
            seen[x * N + y] = 1; x, y = y, (x + y) % N
    return cnt
def pisano(n):
    if n == 1: return 1
    a, b, k = 0, 1, 0
    while True:
        a, b = b, (a + b) % n; k += 1
        if a == 0 and b == 1: return k
def order_mod(alpha_pair, p, k):        # order of (alpha mod p^k) in Z/p^k for split primes
    a = alpha_pair % p ** k; x, e = a, 1
    while x != 1: x = x * a % p ** k; e += 1
    return e
def lengths_prime_power(p, n):
    """Counter {orbit length: number of orbits} on (Z/p^n)^2, from the structure lemma (assumes non-WSS)."""
    C = Counter({1: 1})
    if n == 0: return C
    if p == 5:
        for m in range(1, n + 1):
            C[4 * 5 ** m] += 5 ** (m - 1); C[4 * 5 ** (m - 1)] += 5 ** (m - 1)
        return C
    P = pisano(p)
    if p == 2 or p % 5 in (2, 3):                     # inert (2 is inert: x^2+x+1 irreducible mod 2)
        for m in range(1, n + 1):
            C[P * p ** (m - 1)] += p ** (m - 1) * (p * p - 1) // P
        return C
    # split: eigenvalues r1, r2 of M in F_p
    roots = [r for r in range(p) if (r * r - r - 1) % p == 0]
    ra, rb = (order_mod(r, p, 1) for r in roots)
    for m in range(1, n + 1):
        C[P * p ** (m - 1)] += (p - 1) * (p ** m + p ** (m - 1) - 2) // P
        C[ra * p ** (m - 1)] += (p - 1) // ra
        C[rb * p ** (m - 1)] += (p - 1) // rb
    return C
def combine(A, B):
    C = Counter()
    for L1, c1 in A.items():
        for L2, c2 in B.items(): C[L1 * L2 // gcd(L1, L2)] += c1 * c2 * gcd(L1, L2)
    return C
def theory(N):
    C = Counter({1: 1})
    for p, e in factorint(N).items(): C = combine(C, lengths_prime_power(p, e))
    return sum(C.values())
# non-Wall-Sun-Sun check for the primes used: pi(p^2) = p*pi(p)
for p in primerange(2, 400):
    assert pisano(p * p) == p * pisano(p), p
print("pi(p^2) = p*pi(p) for all primes p < 400 (no Wall-Sun-Sun prime there)")
data = [1,2,2,4,3,4,4,8,5,6,14,10,7,8,12,16,9,16,22,16,29,28,12,30,13,14,14]
assert [brute(N) for N in range(1, len(data) + 1)] == data
for N in range(1, 401):
    assert brute(N) == theory(N), N
print("structure lemma + CRT rule reproduce the brute-force orbit count for all N <= 400")
F = {
 'a(3*2^n) = 3(3*2^n-14), n>=3': (lambda n: 3 * 2 ** n, lambda n: 3 * (3 * 2 ** n - 14), range(3, 40)),
 'a(3^n) = (3^n+1)/2': (lambda n: 3 ** n, lambda n: (3 ** n + 1) // 2, range(0, 30)),
 'a(2*3^n) = 2(3^n-1), n>=1': (lambda n: 2 * 3 ** n, lambda n: 2 * (3 ** n - 1), range(1, 30)),
 'a(5*3^n) = (3^(n+2)-3)/2': (lambda n: 5 * 3 ** n, lambda n: (3 ** (n + 2) - 3) // 2, range(0, 30)),
 'a(10*3^n) = 6(3^(n+1)-5), n>=1': (lambda n: 10 * 3 ** n, lambda n: 6 * (3 ** (n + 1) - 5), range(1, 30)),
 'a(5^n) = (5^n+1)/2': (lambda n: 5 ** n, lambda n: (5 ** n + 1) // 2, range(0, 25)),
 'a(2*5^n) = 5^n+1': (lambda n: 2 * 5 ** n, lambda n: 5 ** n + 1, range(0, 25)),
 'a(3*5^n) = (5^(n+1)-1)/2': (lambda n: 3 * 5 ** n, lambda n: (5 ** (n + 1) - 1) // 2, range(0, 25)),
 'a(4*5^n) = 3*5^n+1': (lambda n: 4 * 5 ** n, lambda n: 3 * 5 ** n + 1, range(0, 25)),
 'a(6*5^n) = 5^(n+1)-1': (lambda n: 6 * 5 ** n, lambda n: 5 ** (n + 1) - 1, range(0, 25)),
 'a(7^n) = (7^n+1)/2': (lambda n: 7 ** n, lambda n: (7 ** n + 1) // 2, range(0, 20)),
 'a(2*7^n) = 7^n+1': (lambda n: 2 * 7 ** n, lambda n: 7 ** n + 1, range(0, 20)),
 'a(11^n) = (6*11^n-1)/5+n': (lambda n: 11 ** n, lambda n: (6 * 11 ** n - 1) // 5 + n, range(0, 15)),
 'a(13^n) = (13^n+1)/2': (lambda n: 13 ** n, lambda n: (13 ** n + 1) // 2, range(0, 15)),
 'a(17^n) = (17^n+1)/2': (lambda n: 17 ** n, lambda n: (17 ** n + 1) // 2, range(0, 15)),
 'a(19^n) = (10*19^n-1)/9+n': (lambda n: 19 ** n, lambda n: (10 * 19 ** n - 1) // 9 + n, range(0, 15)),
 'a(23^n) = (23^n+1)/2': (lambda n: 23 ** n, lambda n: (23 ** n + 1) // 2, range(0, 15)),
 'a(29^n) = (15*29^n-8)/7+2n': (lambda n: 29 ** n, lambda n: (15 * 29 ** n - 8) // 7 + 2 * n, range(0, 15)),
}
for name, (Nf, af, rng) in F.items():
    for n in rng:
        N = Nf(n)
        assert theory(N) == af(n), (name, n)
        if N <= 700: assert brute(N) == af(n), (name, n, 'brute')
print("all %d specific Bartell formulas agree with the structure count (and brute force where N <= 700)" % len(F))
# general Bartell formulas for primes p != 5 (non-WSS): extra n(p-1)/pi(p) exactly for p in A053032 (one zero mod p)
def zeros_in_period(p):
    P = pisano(p); a, b, z = 0, 1, 0
    for _ in range(P):
        if a == 0: z += 1
        a, b = b, (a + b) % p
    return z
for p in primerange(3, 400):
    if p == 5: continue
    P = pisano(p); one = zeros_in_period(p) == 1
    for n in range(0, 6):
        f = 1 + ((p + 1) * (p ** n - 1) + (n * (p - 1) if one else 0)) // P
        assert theory(p ** n) == f, (p, n)
    assert (P % 4 == 2) == one
print("general formulas a(p^n) = 1 + ((p+1)(p^n-1) + [p in A053032] n(p-1))/pi(p) hold for all primes 3 <= p < 400, p != 5 (n <= 5)")
print("and p in A053032 <=> pi(p) == 2 (mod 4), checked for p < 400")
# Nutt's lower bound (not proved here): numerical check
print("Nutt a(N) >= (N+1)/2 holds for N <= 400:", all(brute(N) >= (N + 1) / 2 for N in range(1, 401)))
