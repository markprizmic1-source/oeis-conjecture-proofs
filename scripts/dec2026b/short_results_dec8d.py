#!/usr/bin/env python3
"""Short results: A338482, A341827, A336839, A342681, A302922-A302927, A295220,
A387922, A387914, A391105.
Write-up: notes/dec2026b/short_results_dec8d.md."""
from math import comb, factorial
from sympy import (bernoulli, divisor_count, isprime, n_order, nextprime,
                   primefactors, primerange)
from sympy.functions.combinatorial.numbers import stirling

# A338482: least number of centered triangular numbers summing to n
N = 20000
ct = [(3 * k * k + 3 * k + 2) // 2 for k in range(200)]
ct = [c for c in ct if c <= N]
ctset = set(ct)
best = [0] + [99] * N
for n in range(1, N + 1):
    best[n] = min(best[n - c] + 1 for c in ct if c <= n)
assert best[1:21] == [1, 2, 3, 1, 2, 3, 4, 2, 3, 1, 2, 3, 4, 2, 3, 4, 5, 3, 1, 2]
for n in range(3, N + 1):
    if n % 3 == 0:
        assert best[n] == 3
    elif n % 3 == 1:
        assert best[n] == (1 if n in ctset else 4)
    else:
        assert best[n] == (2 if any(n - c in ctset for c in ct if c <= n) else 5)
print('A338482: a(n) = 3, {1,4}, {2,5} for n = 0, 1, 2 (mod 3), exactly as described, n <=', N)

# A341827: a(n) = max(n - prevprime(n), nextprime(n) - n), offset 3
M = 300000
isp = [False, False] + [True] * (M + 200)
for i in range(2, int((M + 200) ** 0.5) + 1):
    if isp[i]:
        isp[i * i::i] = [False] * len(isp[i * i::i])
P = [i for i in range(M + 200) if isp[i]]
a = {}
j = 0
for n in range(3, M + 1):
    while P[j + 1] < n:
        j += 1
    prv = P[j]
    k = j + 1
    while P[k] <= n:
        k += 1
    a[n] = max(n - prv, P[k] - n)
assert [a[n] for n in range(3, 23)] == [2, 1, 2, 1, 4, 3, 2, 3, 4, 1, 4, 3, 2, 3, 4, 1, 4, 3, 2, 3]
rec, top = [], -1
for n in range(3, M + 1):
    if a[n] > top:
        top = a[n]
        rec.append((n, top))
gaps = [(P[i], P[i + 1] - P[i]) for i in range(len(P) - 1) if P[i + 1] <= M + 100]
maxgaps, g = [], 0
for p, d in gaps:
    if d > g:
        g = d
        maxgaps.append((p, d))
assert rec == [x for x in maxgaps if x[0] >= 3 and x[0] <= M]
assert all(isp[n] and v % 2 == 0 for n, v in rec)
print('A341827: records at', [n for n, _ in rec][:10], '... values', [v for _, v in rec][:10],
      '= maximal prime gaps; all even')


# A336839: a(p^e) = 1 iff (e+1) | (q^(e+1)-1)/(q-1), q = nextprime(p)
def crit(q, N):
    return all(r != q and N % n_order(q, r) == 0 for r in primefactors(N) if r != 2)


for q in primerange(3, 300):
    for N in range(1, 300):
        assert ((q ** N - 1) // (q - 1) % N == 0) == crit(q, N)
qs = [nextprime(p) for p in primerange(3, 3000)]
good = [e for e in range(1, 400) if all((q ** (e + 1) - 1) // (q - 1) % (e + 1) == 0 for q in qs)]


def smooth23_even(N):
    if N % 2:
        return False
    while N % 2 == 0:
        N //= 2
    while N % 3 == 0:
        N //= 3
    return N == 1


assert good == [e for e in range(1, 400) if smooth23_even(e + 1)]
print('A336839: e with a(p^e) = 1 for all odd p < 3000:', good[:16], '...  (e+1 = 2^i 3^j, i >= 1)')

# A342681: primes with an even number of digits never give a prime p + reverse(p)
cnt = 0
for p in primerange(11, 10 ** 6):
    s = str(p)
    if len(s) % 2 == 0:
        t = p + int(s[::-1])
        assert t % 11 == 0 and t > 11
        cnt += 1
print('A342681: p + rev(p) divisible by 11 and > 11 for all', cnt, 'primes with an even number of digits below 10^6')

# A302922-A302927: Fibonacci-geometric distribution p(k) = F(k-1)/2^k
K = 40
c = [1, 4]
for j in range(2, K + 2):
    c.append(4 * c[-1] + c[-2])
b = [c[j] + (2 * c[j - 1] if j >= 1 else 0) + (c[j - 2] if j >= 2 else 0) for j in range(K + 1)]
raw = [sum(b[j] * factorial(j) * int(stirling(n, j)) for j in range(n + 1)) for n in range(K)]
L = [2, 4]
for m in range(2, K + 2):
    L.append(4 * L[-1] + L[-2])
cum = [(2 if n == 1 else 0) + sum(L[m] * factorial(m - 1) * int(stirling(n, m)) for m in range(1, n + 1))
       for n in range(K)]
cen = [sum(comb(n, i) * raw[i] * (-6) ** (n - i) for i in range(n + 1)) for n in range(K)]
assert raw[:10] == [1, 6, 58, 822, 15514, 366006, 10361818, 342239862, 12918651034, 548600581686]
assert cen[:7] == [1, 0, 22, 210, 4426, 102330, 2906362]
assert cum[:10] == [0, 6, 22, 210, 2974, 56130, 1324222, 37489410, 1238235454, 46740118530]
# direct check of the definition with exact rationals
from fractions import Fraction
F = [0, 1]
for k in range(2, 2600):
    F.append(F[-1] + F[-2])
for n in range(6):
    s = sum(Fraction(k ** n * F[k - 1], 2 ** k) for k in range(1, 2500))
    assert abs(float(s) - raw[n]) < 1e-6 * max(1, raw[n])
assert all(x % 2 == 0 for x in raw[1:]) and all(x % 2 == 0 for x in cen[1:]) and all(x % 2 == 0 for x in cum)
print('A302922-A302927: raw moments, central moments and cumulants are integers; raw and central even for n >= 1,'
      ' cumulants even; n <', K)

# A295220
f = lambda n: sum((n + i) // i - (n - i - 1) // i for i in range(1, n // 2 + 1))
assert [f(n) for n in range(1, 11)] == [0, 3, 3, 6, 5, 9, 7, 11, 10, 13]
assert all(f(n) == 2 * (n // 2) + divisor_count(n) - 1 for n in range(2, 5000))
assert [n for n in range(1, 5000) if f(n) == n] == list(primerange(3, 5000))
print('A295220: a(n) = 2*floor(n/2) + d(n) - 1; fixed points are exactly the odd primes, n < 5000')

# A387922
g = lambda n: 3 * comb(2 * n + 1, n + 1) - n * n - 2 * n - 4
assert [g(n) for n in range(1, 8)] == [2, 18, 86, 350, 1347, 5096, 19238]
assert all(g(p - 1) % (p * p) == 0 for p in primerange(3, 4000))
assert all(g(p - 1) % p ** 3 == (-p * p) % p ** 3 for p in primerange(5, 4000))
print('A387922: p^2 | a(p-1) for primes 3 <= p < 4000, exactly p^2 for p >= 5')

# A387914
h = lambda n: 3 * comb(2 * n + 4, n + 3) // (n + 4) - (n + 2) * (n + 3) // 2 - 1
assert [h(n) for n in range(1, 8)] == [2, 17, 74, 275, 972, 3395, 11888]
assert all(h(p - 1) % p == 0 for p in primerange(5, 6000))
print('A387914: p | a(p-1) for primes 5 <= p < 6000')

# A391105
a391105 = lambda n: comb(4 * n, n) - comb(3 * n, n)
assert [a391105(n) for n in range(6)] == [0, 1, 13, 136, 1325, 12501]
assert all(a391105(p) % p ** 3 == 1 for p in primerange(3, 3000))
assert (comb(15, 3) - comb(12, 3)) % 81 == 73 and (comb(25, 5) - comb(20, 5)) % 625 == 126
assert (comb(8, 2) - comb(6, 2)) % 8 == 5
for p in primerange(5, 150):
    B = bernoulli(p - 3)
    Bp = B.p * pow(B.q, -1, p) % p
    for k in range(2, 9):
        D = comb((k + 1) * p, p) - comb(k * p, p) - 1
        assert D % p ** 3 == 0 and (D // p ** 3) % p == (-k * (3 * k + 1) * Bp * pow(3, -1, p)) % p
print('A391105: a(p) = 1 (mod p^3) for odd p < 3000; general claim fails at k = 4, n = 3 and n = 5; '
      'mod p^4 refinement checked for 5 <= p < 150, 2 <= k <= 8')
