#!/usr/bin/env python3
"""Short results: A121706 (power sums), A124405 (with A124403, A086787), A130072, A210695, A003499, A051831, A199397.
Write-up: notes/dec2026b/short_results_dec8e.md."""
from fractions import Fraction
from sympy import primerange


def vp(x, p):
    if x == 0:
        return 10 ** 9
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def a121706(n, m=None):
    if m:
        return sum(pow(k, n, m) for k in range(1, n)) % m
    return sum(k ** n for k in range(1, n))


assert [a121706(n) for n in range(1, 8)] == [0, 1, 9, 98, 1300, 20515, 376761]
# (1) v_p(a(p^k)) = 3k - 1 for odd p
for p, k in [(3, 1), (3, 2), (3, 3), (3, 4), (5, 1), (5, 2), (7, 1), (7, 2), (11, 1), (11, 2), (13, 2)]:
    assert vp(a121706(p ** k), p) == 3 * k - 1
# (2) p^3 | a(3p)
assert all(a121706(3 * p, p ** 3) == 0 for p in primerange(3, 500))
# (3) p | a((2j+1)p+1) for p > 2j+3, and (4) p^3 | a(2jp+1) for p > 2j+2
assert all(a121706((2 * j + 1) * p + 1, p) == 0 for j in range(8) for p in primerange(2 * j + 4, 300))
assert all(a121706(2 * j * p + 1, p ** 3) == 0 for j in range(1, 8) for p in primerange(2 * j + 3, 250))
# (5) p | a((p+1)/2) for p = 3 mod 4, p >= 7; (6) p^2 for p = 7 mod 8, never for p = 3 mod 8
assert all(a121706((p + 1) // 2, p) == 0 for p in primerange(7, 30000) if p % 4 == 3)
assert all(a121706((p + 1) // 2, p * p) == 0 for p in primerange(7, 30000) if p % 8 == 7)
assert not any(a121706((p + 1) // 2, p * p) == 0 for p in primerange(11, 30000) if p % 8 == 3)
print('A121706: (1)-(6) checked')


# A210695: a(n) = 6a(n-1) - a(n-2) + 6
def a210695(n, m):
    a0, a1 = 0, 1
    if n == 0:
        return 0
    for _ in range(n - 1):
        a0, a1 = a1, (6 * a1 - a0 + 6) % m
    return a1


assert [a210695(n, 10 ** 9) for n in range(8)] == [0, 1, 12, 77, 456, 2665, 15540, 90581]
assert all(a210695(p - 1, p) == 0 for p in primerange(3, 30000) if p % 8 in (1, 7))
assert all(a210695(p + 1, p) == 0 for p in primerange(3, 30000) if p % 8 in (3, 5))
print('A210695: p | a(p - (2/p)) for odd p < 30000')


# A003499: a(n) = 6a(n-1) - a(n-2), a(0) = 2, a(1) = 6
def a3499(n, m):
    a0, a1 = 2 % m, 6 % m
    for _ in range(n):
        a0, a1 = a1, (6 * a1 - a0) % m
    return a0


assert [a3499(n, 10 ** 9) for n in range(6)] == [2, 6, 34, 198, 1154, 6726]
assert all(a3499((p - 1) // 2, p) == (-6) % p for p in primerange(5, 30000) if p % 8 in (3, 5))
assert all((a3499((p - 1) // 2, p) + a3499((p + 1) // 2, p)) % p == 8 % p for p in primerange(3, 30000) if p % 8 in (1, 7))
assert sorted({a3499(n, 7) for n in range(50)}) == [2, 6] and (-6) % 7 == 1      # 21 = 3*7: never -6 mod 7
bad = []
for C in range(9, 400):
    if C % 8 in (3, 5) and any(C % q == 0 for q in range(2, C)):
        if not any(a3499(i, C) == (-6) % C for i in range((C - 1) // 2)):
            bad.append(C)
assert bad[:5] == [21, 27, 35, 45, 69]
print('A003499: both prime congruences hold for p < 30000; composite claim fails at', bad[:8])

# A051831: F(kp) mod p is F(k) or p - F(k) whenever p > F(k), except p = 5
F = [0, 1]
for k in range(2, 120000):
    F.append(F[-1] + F[-2])
fails = []
for p in primerange(2, 700):
    k = 1
    while F[k] < p and k * p < len(F):
        if F[k * p] % p not in (F[k] % p, (p - F[k]) % p):
            fails.append((p, k))
        k += 1
assert fails == [(5, 1), (5, 2), (5, 3), (5, 4)]
for p in primerange(7, 700):
    s = 1 if p % 5 in (1, 4) else -1
    assert all((F[k * p] - s * F[k]) % p == 0 for k in range(1, len(F) // p))
print('A051831: the general claim fails exactly at p = 5 (k = 1..4) for p < 700')


# A199397: XOR of 3^0..3^n has an integral square root
def sqrt_series(A, N):
    B = [Fraction(1)] + [Fraction(0)] * (N - 1)
    for n in range(1, N):
        B[n] = (Fraction(A[n]) - sum((B[i] * B[n - i] for i in range(1, n)), Fraction(0))) / 2
    return B


N = 800
a, acc = [], 0
for k in range(N):
    acc ^= 3 ** k
    a.append(acc)
assert a[:8] == [1, 2, 11, 16, 65, 178, 619, 2784]
assert all((a[n] - (-1) ** n * (n + 1)) % 4 == 0 for n in range(N))
assert all(x.denominator == 1 for x in sqrt_series(a, N))
print('A199397: a(n) = (-1)^n (n+1) mod 4 and the square root is integral, n <', N)


# A124405: a(p) = (p-1)! + 1 and a(p-1) = (p-1)! + 1 - p (mod p^2)
def a124405(n, m):
    s = 1
    for i in range(1, n + 1):
        x = 1
        for j in range(1, n + 1):
            x = x * i % m
            s += x
    return s % m


assert [a124405(n, 10 ** 12) for n in range(1, 6)] == [2, 9, 57, 495, 5700]
for p in primerange(5, 2000):
    m, f = p * p, 1
    for i in range(2, p):
        f = f * i % m
    assert a124405(p, m) == (f + 1) % m and a124405(p - 1, m) == (f + 1 - p) % m
assert a124405(3, 9) == 57 % 9 == 3 and a124405(2, 9) == 0      # p = 3: 3 || a(3), 9 | a(2)
assert [p for p in primerange(3, 2000) if a124405(p, p * p) == 0] == [5, 13, 563]
assert [p for p in primerange(3, 2000) if a124405(p - 1, p * p) == 0] == [3, 11, 107]
print('A124405: a(p) = (p-1)!+1 and a(p-1) = (p-1)!+1-p mod p^2 for 5 <= p < 2000')


# A130072: a(n) = 5^n - 3^n - 2^n
def a130072(n, m):
    return (pow(5, n, m) - pow(3, n, m) - pow(2, n, m)) % m


for p in primerange(7, 60):
    for k in range(3):
        for mm in range(1, 4):
            n = 1 + (p - 1) * p ** k * mm
            assert a130072(n, p ** (k + 1)) == 0
            assert (a130072(n, p ** (k + 2)) == 0) == (p == 19)
qf = lambda b, p: ((pow(b, p - 1, p * p) - 1) // p) % p
assert [p for p in primerange(7, 2 * 10 ** 6) if (5 * qf(5, p) - 3 * qf(3, p) - 2 * qf(2, p)) % p == 0] == [19]
print('A130072: p^(k+1) | a(1+(p-1)p^k m); p^(k+2) only for p = 19 below 2*10^6')


# A124403: p^k | a(p^k - 2); A086787: p | a(p+1) for p != 3
def a124403(n, m):
    return (a124405(n, m) - 2) % m


assert [(a124405(n, 10 ** 12) - 2) for n in range(1, 6)] == [0, 7, 55, 493, 5698]
assert all(a124403(p ** k - 2, p ** k) == 0 for p in primerange(3, 60) for k in (1, 2, 3) if p ** k < 3000)
assert [p for p in primerange(2, 3000) if (a124405(p + 1, p) - 1) % p != 0] == [3]
print('A124403: p^k | a(p^k - 2) for p^k < 3000; A086787: p | a(p+1) for all p < 3000 except 3')
