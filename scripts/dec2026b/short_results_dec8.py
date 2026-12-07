#!/usr/bin/env python3
"""Six short results: A073870 and A144020 (disproved, with the true statements), A270392, A210433, A360128 and
A156302 (proved).  Write-up: notes/dec2026b/short_results_dec8.md."""
from fractions import Fraction


def is_comp(m):
    if m < 4:
        return False
    i = 2
    while i * i <= m:
        if m % i == 0:
            return True
        i += 1
    return False


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def sigma(n, k=1):
    return sum(d ** k for d in divisors(n))


# A073870: smallest composite multiple of n not used earlier
A073870_DATA = [4, 6, 9, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 15, 32, 34, 36, 38, 40, 21, 44, 46, 48, 25, 52, 27, 56, 58, 30]
N = 5000
used, a = set(), [None]
for n in range(1, N + 1):
    k = n
    while not (is_comp(k) and k not in used):
        k += n
    a.append(k)
    used.add(k)
assert a[1:31] == A073870_DATA
claimed = lambda n: n if (n % 2 and is_comp(n)) else 2 * n
bad = [n for n in range(4, N + 1) if a[n] != claimed(n)]
assert bad[:4] == [9, 30, 42, 50] and a[9] == 18 and a[30] == 30


def odd_part(n):
    while n % 2 == 0:
        n //= 2
    return n


assert all(a[n] == (n if (is_comp(odd_part(n)) and odd_part(n) != 9) else 2 * n) for n in range(4, N + 1))
print('A073870: the conjectured rule fails at n = 9 (a(9) = 18) and n = 30 (a(30) = 30), and %d times below %d; '
      'a(n) = n iff the odd part of n is composite and not 9 (n >= 4): checked to %d' % (len(bad), N, N))

# A144020: numbers 1 + i^2 + j^2 + k^2 with 1 <= i <= j <= k
B = 20000
S3 = set()
r = int(B ** 0.5) + 1
for i in range(1, r):
    for j in range(i, r):
        for k in range(j, r):
            if i * i + j * j + k * k + 1 <= B:
                S3.add(1 + i * i + j * j + k * k)
A144020 = sorted(S3)
assert A144020[:30] == [4, 7, 10, 12, 13, 15, 18, 19, 20, 22, 23, 25, 27, 28, 30, 31, 34, 35, 36, 37, 39, 42, 43, 44,
                        45, 46, 47, 49, 50, 51]
assert 49 in S3 and 49 % 16 == 1                     # 49 = 1 + 4^2 + 4^2 + 4^2 is a term
assert all(((1 + 16 * k) in S3) == ((1 + k) in S3) for k in range(1, (B - 1) // 16))
assert all(n not in S3 for n in range(8, B, 8))      # the entry's own (true) remark
print('A144020: 49 = 1 + 3*4^2 is a term and 49 == 1 (mod 16); 1 + 16k is a term iff 1 + k is: checked to %d' % B)


# A270392: digit sum of the period of 1/n; nonzero terms divisible by 3 unless 9 | n (and by 9 if 3 does not divide n)
def period_digit_sum(n):
    m = n
    while m % 2 == 0:
        m //= 2
    while m % 5 == 0:
        m //= 5
    if m == 1:
        return 0
    rem, seen, digits = 1, {}, []
    while rem and rem not in seen:                   # long division of 1/n
        seen[rem] = len(digits)
        rem *= 10
        digits.append(rem // n)
        rem %= n
    return sum(digits[seen[rem]:]) if rem else 0


A270392_DATA = [0, 0, 3, 0, 0, 6, 27, 0, 1, 0, 9, 3, 27, 27, 6, 0, 72, 5, 81, 0, 27, 9, 99, 6, 0, 27, 10, 27]
assert [period_digit_sum(n) for n in range(1, 29)] == A270392_DATA
for n in range(1, 6000):
    s = period_digit_sum(n)
    if s and n % 9:
        assert s % 3 == 0, n
    if s and n % 3:
        assert s % 9 == 0, n
print('A270392: nonzero terms are divisible by 3 when 9 does not divide n, and by 9 when 3 does not: checked to 6000')

# A210433: k with floor(v) * ceil(v)^2 = k, v = k^(1/3)
def icbrt(k):
    x = round(k ** (1 / 3))
    while x ** 3 > k:
        x -= 1
    while (x + 1) ** 3 <= k:
        x += 1
    return x


terms = []
for k in range(0, 200000):
    f = icbrt(k)
    c = f if f ** 3 == k else f + 1
    if f * c * c == k:
        terms.append(k)
assert terms[:20] == [0, 1, 4, 8, 18, 27, 48, 64, 100, 125, 180, 216, 294, 343, 448, 512, 648, 729, 900, 1000]
assert all(terms[n - 1] == (n ** 3 // 8 if n % 2 == 0 else (n - 1) * (n + 1) ** 2 // 8) for n in range(1, len(terms) + 1))
num = [0, 0, 1, 3, 1, 1]                               # Barker: x^2 (1 + 3x + x^2 + x^3) / ((x-1)^4 (x+1)^3)
den_poly = [1]                                         # (1-x)^4 (1+x)^3 = (x-1)^4 (x+1)^3
for f in ([1, -1],) * 4 + ([1, 1],) * 3:
    den_poly = [sum(den_poly[i] * f[j - i] for i in range(len(den_poly)) if 0 <= j - i < len(f)) for j in range(len(den_poly) + 1)]
ser = []
for n in range(60):
    v = (num[n] if n < len(num) else 0) - sum(den_poly[k] * ser[n - k] for k in range(1, min(n, len(den_poly) - 1) + 1))
    ser.append(v)
assert ser[1:60] == terms[:59]                        # Barker's g.f. is sum a(n) x^n with offset 1
print('A210433: the terms are the cubes and the numbers m(m+1)^2, interleaved; both formulas and the g.f. checked')

# A360128: a(n) = 0 iff some divisor d > 1 of n has d + 1 | n; then n is even
for n in range(1, 20000, 2):
    assert not any(n % d == 0 and n % (d + 1) == 0 for d in range(2, n))
print('A360128: no odd n has divisors d > 1 and d + 1: checked to 20000 (it is clear, as one of d, d+1 is even)')


# A156302: exp(sum sigma(n)^2 x^n/n) = prod_n E(x^n)^(-psi(n)), E(x) = prod (1 - x^k), psi = Dedekind psi
def psi(n):
    r, m, p = n, n, 2
    while p * p <= m:
        if m % p == 0:
            r = r // p * (p + 1)
            while m % p == 0:
                m //= p
        p += 1
    if m > 1:
        r = r // m * (m + 1)
    return r


for n in range(1, 400):                               # the Dirichlet-convolution identity behind it
    assert sum(d * psi(d) * sigma(n // d) for d in divisors(n)) == sigma(n) ** 2, n
M = 40
lhs = [Fraction(1)] + [Fraction(0)] * M               # exp of sum sigma(n)^2 x^n / n
c = [Fraction(0)] + [Fraction(sigma(n) ** 2, n) for n in range(1, M + 1)]
for n in range(1, M + 1):
    lhs[n] = sum(k * c[k] * lhs[n - k] for k in range(1, n + 1)) / n
rhs = [Fraction(1)] + [Fraction(0)] * M               # prod_{n, k} (1 - x^(nk))^(-psi(n)), via logs
lc = [Fraction(0)] * (M + 1)
for n in range(1, M + 1):
    for k in range(1, M // n + 1):
        for j in range(1, M // (n * k) + 1):          # -log(1 - x^(nk)) = sum_j x^(nkj)/j
            lc[n * k * j] += Fraction(psi(n), j)
for n in range(1, M + 1):
    rhs[n] = sum(k * lc[k] * rhs[n - k] for k in range(1, n + 1)) / n
A156302_DATA = [1, 1, 5, 10, 30, 57, 152, 289, 676, 1304, 2809, 5335, 10961, 20487, 40329, 74476]
assert lhs == rhs and [int(v) for v in lhs[:16]] == A156302_DATA
print('A156302: Arndt\'s product formula holds to x^%d, and sum_{d|n} d psi(d) sigma(n/d) = sigma(n)^2 for n < 400' % M)
print('OK')
