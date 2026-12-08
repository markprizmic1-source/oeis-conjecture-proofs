#!/usr/bin/env python3
"""Eight short results: A072823, A047229, A070179, A065296, A328961, A291166, A069040, A182103.
Write-up: notes/dec2026b/short_results_dec8g.md. Runs in about 20 seconds."""
from fractions import Fraction
from math import factorial, gcd, prod

from sympy import Poly, bernoulli, cyclotomic_poly, factorint, fraction, isprime, primefactors, primerange, symbols
from sympy.functions.combinatorial.numbers import partition

DATA = {
    'A072823': [1, 7, 11, 13, 14, 15, 19, 21, 22, 23, 25, 26, 27, 28, 29, 30, 31, 35, 37, 38, 39, 41, 42, 43, 44, 45,
                46, 47, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 67, 69, 70, 71, 73, 74, 75, 76, 77,
                78, 79, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 97],
    'A047229': [0, 2, 3, 4, 6, 8, 9, 10, 12, 14, 15, 16, 18, 20, 21, 22, 24, 26, 27, 28, 30, 32, 33, 34, 36, 38, 39,
                40, 42, 44, 45, 46, 48, 50, 51, 52, 54, 56, 57, 58, 60, 62, 63, 64, 66, 68, 69, 70, 72, 74, 75, 76, 78,
                80, 81, 82, 84],
    'A070179': [17, 41, 97, 137, 193, 241, 313, 401, 409, 433, 449, 457, 521, 569, 641, 673, 761, 769, 809, 857, 929,
                953, 977, 1009, 1129, 1297, 1321, 1361, 1409, 1489, 1657, 1697, 1873, 1993, 2017, 2081, 2137, 2153,
                2161, 2297, 2377, 2417, 2521, 2609, 2617, 2633, 2713],
    'A065296': [2, 3, 5, 11, 53, 59, 83, 107, 179, 227, 269, 293, 317, 347, 389, 467, 557, 563, 587, 797, 1019, 1109,
                1187, 1259, 1283, 1307, 1523, 1579, 1619, 1733, 1907, 2027, 2099, 2459, 2477, 2579, 2693, 2819, 2909,
                2957, 2963, 3203, 3413, 3467, 3779, 3803, 3947, 4139],
    'A328961': [36, 60, 84, 90, 100, 126, 132, 140, 150, 156, 196, 198, 204, 220, 225, 228, 234, 260, 276, 294, 306,
                308, 315, 340, 342, 348, 350, 364, 372, 380, 414, 441, 444, 460, 476, 484, 490, 492, 495, 516, 522,
                525, 532, 550, 558, 564, 572, 580, 585, 620, 636, 644, 650],
    'A291166': [1, 3, 5, 6, 7, 9, 11, 12, 13, 14, 15, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 33,
                35, 37, 38, 39, 41, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63,
                65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81],
    'A069040': [1, 5, 7, 11, 13, 17, 19, 23, 25, 29, 31, 35, 37, 41, 43, 47, 49, 53, 59, 61, 65, 67, 71, 73, 77, 79,
                83, 85, 89, 91, 95, 97, 101, 103, 107, 109, 113, 115, 119, 121, 125, 127, 131, 133, 137, 139, 143, 145,
                149, 151, 155, 157, 161, 163, 167, 169, 173, 175, 179, 181],
    'A182103': [0, 2, 4, 3, 34, 2, 874, 25, 727, 20, 4037914, 23, 522956314, 620, 35382, 40321, 22324392524314, 715,
                6780385526348314, 39623, 439408062, 3301820, 1177652997443428940314, 40297, 2432903315854636921,
                442386620, 6402373706090881, 475412423],
}
upto = lambda a: max(DATA[a])
popcount = lambda k: bin(k).count('1')

# ---- A072823: Detlefs's bitwise characterization (k > 1) ----
def detlefs(k):
    for x in range(k):
        if x | k != k:
            continue
        for y in range(x):
            if x | y == k and x + y != k:
                return True
    return False
assert [k for k in range(2, upto('A072823') + 1) if detlefs(k)] == DATA['A072823'][1:]
assert all(detlefs(k) == (popcount(k) >= 3) for k in range(2, 1 << 11))
assert all(not any(k == (1 << i) + (1 << j) for i in range(12) for j in range(12)) == (k == 1 or popcount(k) >= 3)
           for k in range(1, 1 << 11))

# ---- A047229: n never divides 3^x - 2^x for x >= 1 (with x >= 0 every n divides 3^0 - 2^0 = 0) ----
def never(n):
    return n == 0 or not any((pow(3, x, n) - pow(2, x, n)) % n == 0 for x in range(1, n + 1))
assert [n for n in range(upto('A047229') + 1) if never(n)] == DATA['A047229']
assert all(never(n) == (gcd(n, 6) > 1) for n in range(1, 3001))

# ---- A070179: 2 a square but not a fourth power mod p  <=>  p = 1 (mod 8) and 4^((p-1)/8) = -1 ----
solv = lambda p, e: any(pow(x, e, p) == 2 % p for x in range(p))
P = list(primerange(2, upto('A070179') + 1))
assert [p for p in P if solv(p, 2) and not solv(p, 4)] == DATA['A070179']
D = [p for p in P if p % 8 == 1 and pow(4, (p - 1) // 8, p) == p - 1]
assert D == DATA['A070179']
assert all([pow(4, (p - 1) * n // 8, p) for n in range(1, 9)] == [(p - 2) * (n % 2) + 1 for n in range(1, 9)] for p in D)
for p in primerange(3, 200000):        # fast form of "square but not fourth power"
    term = p % 8 in (1, 7) and pow(2, (p - 1) // gcd(4, p - 1), p) != 1
    assert term == (p % 8 == 1 and pow(4, (p - 1) // 8, p) == p - 1)

# ---- A065296: A065295(n) = 1 only for primes; explicit second solution for composite n ----
a65295 = lambda n: sum(1 for s in range(1, n) if pow(s, s, n) == s % n)
assert [n for n in range(1, upto('A065296') + 1) if a65295(n) == 1] == DATA['A065296']
for n in range(4, 20001):
    if isprime(n):
        continue
    f = factorint(n)
    if len(f) > 1:
        p = min(f); a = p ** f[p]; b = n // a
        s = a * ((pow(a, -1, b)) % b)          # s = 0 mod a, s = 1 mod b, 0 < s < n
    else:
        (p, k), = f.items(); s = 1 + p ** (k - 1)
    assert 1 < s < n and pow(s, s, n) == s

# ---- A328961: sigma0(n) - 3 = (Omega(n) - 1) * omega(n)  <=>  signature {2,2} or {2,1,1} ----
def cond(n):
    f = factorint(n)
    return prod(e + 1 for e in f.values()) - 3 == (sum(f.values()) - 1) * len(f)
sig = lambda n: sorted(factorint(n).values()) in ([2, 2], [1, 1, 2])
assert [n for n in range(1, upto('A328961') + 1) if cond(n)] == DATA['A328961']
assert all(cond(n) == sig(n) for n in range(1, 100001))
for k in range(4, 40):                 # g(1,...,1) > 0 for k >= 4
    assert 2 ** k - 3 - k * (k - 1) > 0

# ---- A291166: Haar graph H(n) connected  <=>  gcd of the 1-based positions of 1's is 1 ----
def haar_connected(n, from_left=False):
    m = n.bit_length()
    J = [j for j in range(m) if n >> j & 1]
    if from_left:
        J = [m - 1 - j for j in J]
    par = list(range(2 * m))
    def find(v):
        while par[v] != v:
            par[v] = par[par[v]]; v = par[v]
        return v
    for i in range(m):
        for j in J:
            par[find(i)] = find(m + (i + j) % m)
    return len({find(v) for v in range(2 * m)}) == 1
def gcd_positions(n):
    g = 0
    for j in range(n.bit_length()):
        if n >> j & 1:
            g = gcd(g, j + 1)
    return g
assert [n for n in range(1, upto('A291166') + 1) if haar_connected(n)] == DATA['A291166']
assert all(haar_connected(n) == haar_connected(n, True) == (gcd_positions(n) == 1) for n in range(1, 1 << 12))

# ---- A069040: sum_{j<=2k} j^(2k) = k^2 (mod 2k)  <=>  no prime p | k with (p-1) | 2k  <=>  k | num(B_2k) ----
S = lambda k: sum(pow(j, 2 * k, 2 * k) for j in range(1, 2 * k + 1)) % (2 * k)
crit = lambda k: all((2 * k) % (p - 1) for p in primefactors(k))
assert [k for k in range(1, upto('A069040') + 1) if fraction(bernoulli(2 * k))[0] % k == 0] == DATA['A069040']
assert all((S(k) == k * k % (2 * k)) == crit(k) for k in range(1, 1501))
for p in (3, 5, 7, 11, 13):            # Lemma (a)
    for a in range(1, 4):
        q = p ** a
        for m in range(1, 40):
            s = sum(pow(i, m, q) for i in range(1, q + 1)) % q
            assert s == ((-p ** (a - 1)) % q if m % (p - 1) == 0 else 0)
assert all(sum(pow(i, m, 2 ** a) for i in range(1, 2 ** a + 1)) % 2 ** a == 2 ** (a - 1)
           for a in range(1, 7) for m in range(2, 40, 2))   # Lemma (b)

# ---- A182103: a(n) = sum_j c_j j! > 0 for n > 1, via |c_j| <= p(min(j, phi(n) - j)) ----
x = symbols('x')
vals = []
for n in range(1, 301):
    c = [int(t) for t in Poly(cyclotomic_poly(n, x), x).all_coeffs()[::-1]]
    N = len(c) - 1
    vals.append(sum(c[j] * factorial(j) for j in range(N + 1)))
    if n > 1:
        assert all(abs(c[j]) <= partition(min(j, N - j)) for j in range(N + 1))
        assert c == c[::-1]
assert vals[:len(DATA['A182103'])] == DATA['A182103']
assert all(v > 0 for v in vals[1:])
B = lambda N: sum(partition(min(j, N - j)) * factorial(j) for j in range(N))
assert all(B(N) < factorial(N) for N in range(3, 200))
assert all(partition(i) <= 2 ** (i - 1) for i in range(1, 200))
assert all(Fraction((h + 1) * h * 2 ** h, h ** h) <= Fraction(58, 1000) for h in range(6, 200))
print('all checks passed')
