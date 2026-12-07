#!/usr/bin/env python3
"""A000224 (number of squares mod n): Ordowski's criterion
   n^2 == 1 (mod a(n)(a(n)-1))  <=>  n is an odd prime   (n > 1).
Checks for notes/A000224.md:
  * a(n) formula on prime powers against brute force;
  * the "if" direction and the even-n and p^e (e even) cases on a range;
  * p^e with e odd >= 3: (a-1) | n^2-1 forces a-1 <= p^2-1, impossible for e >= 3;
  * n = pq (p < q odd primes): p <= 61 and q+1 | 4(p^2-1), then a finite check of all such pairs;
  * a direct scan of the criterion for n < 200000.
"""
from math import gcd, isqrt


def is_prime(m):
    if m < 2:
        return False
    if m % 2 == 0:
        return m == 2
    f = 3
    while f * f <= m:
        if m % f == 0:
            return False
        f += 2
    return True


def a_pe(p, e):
    """number of squares mod p^e, p odd prime"""
    if e % 2 == 0:
        num = p ** (e + 1) + p + 2
    else:
        num = p ** (e + 1) + 2 * p + 1
    assert num % (2 * (p + 1)) == 0
    return num // (2 * (p + 1))


def factor(m):
    out = {}
    d = 2
    while d * d <= m:
        while m % d == 0:
            out[d] = out.get(d, 0) + 1
            m //= d
        d += 1
    if m > 1:
        out[m] = out.get(m, 0) + 1
    return out


def a_formula(n):
    r = 1
    for p, e in factor(n).items():
        if p == 2:
            r *= len({(x * x) % (2 ** e) for x in range(2 ** e)})
        else:
            r *= a_pe(p, e)
    return r


# formula against brute force
for p in (3, 5, 7, 11, 13):
    for e in range(1, 5):
        if p ** e > 30000:
            continue
        q = p ** e
        assert a_pe(p, e) == len({(x * x) % q for x in range(q)}), (p, e)
print("a(p^e) formula matches brute force")


def crit(n):
    a = a_formula(n)
    return (n * n - 1) % (a * (a - 1)) == 0


# p^e, e odd >= 3: a - 1 = (p^(e+1)-1)/(2(p+1)) must divide gcd(p^(e+1)-1, p^(2e)-1) = p^2-1
for p in [q for q in range(3, 200) if is_prime(q)]:
    for e in (3, 5, 7, 9):
        a = a_pe(p, e)
        assert a - 1 == (p ** (e + 1) - 1) // (2 * (p + 1))
        assert gcd(p ** (e + 1) - 1, p ** (2 * e) - 1) == p * p - 1
        assert a - 1 > p * p - 1
        assert (p ** (2 * e) - 1) % (a * (a - 1)) != 0
print("p^e with e odd >= 3: a-1 > p^2-1 = gcd bound, criterion fails (p < 200, e <= 9 sampled)")

# n = pq: finite check of all p <= 61, q prime, p < q, q + 1 | 4(p^2 - 1)
count = 0
for p in [q for q in range(3, 62) if is_prime(q)]:
    M = 4 * (p * p - 1)
    for d in range(1, M + 1):
        if M % d:
            continue
        q = d - 1
        if q <= p or not is_prime(q):
            continue
        count += 1
        n = p * q
        a = (p + 1) * (q + 1) // 4
        assert a == a_formula(n)
        assert (n * n - 1) % (a * (a - 1)) != 0, (p, q)
print("n = pq: all", count, "candidate pairs (p <= 61, q+1 | 4(p^2-1)) fail the criterion")

# the two reductions used for n = pq, tested on many pairs
primes = [q for q in range(3, 3000) if is_prime(q)]
for i, p in enumerate(primes[:60]):
    for q in primes[i + 1:i + 200]:
        n = p * q
        a = (p + 1) * (q + 1) // 4
        if (n * n - 1) % a == 0:
            assert (4 * (p * p - 1)) % (q + 1) == 0
        X, Y = (p + 1) * (q + 1), p + q + 1
        assert 16 * a * (a - 1) == X * (X - 4) and X * (X - 4) > (X - Y) ** 2 - 1   # so c < 16
print("pq reductions (a | n^2-1 => q+1 | 4(p^2-1);  c < 16) hold on tested pairs")

# direct scan
N = 200000
bad = [n for n in range(2, N) if crit(n) != (n % 2 == 1 and is_prime(n))]
assert bad == []
print("criterion <=> odd prime for 2 <= n <", N)
print("OK")
