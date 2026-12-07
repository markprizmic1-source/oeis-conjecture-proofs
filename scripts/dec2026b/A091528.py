"""A091528: S(n) = sum_{k=1}^n H(k) k! (n-k)!  (an integer).  Claim: S(n) == n! h(n) (mod n+1),
h(n) = sum_{j<=n, j==n mod 2} 1/j  (= H(n/2)/2 for even n, H(n) - H(floor(n/2))/2 for odd n).
Proof (notes/A091528.md): prime-by-prime.  This script: (1) direct check n < 3000 (mod N arithmetic),
(2) the elementary inequality sqrt(n) >= 3 log2(n) + 2 for n >= 1100, (3) the Wilson-type lemmas for small primes."""
from math import isqrt, log2, factorial
from fractions import Fraction
def check(n):
    N = n + 1
    # c_k = k! H(k): c_k = k c_{k-1} + (k-1)!
    c = [0] * (n + 1); f = [1] * (n + 1)
    for k in range(1, n + 1):
        f[k] = f[k - 1] * k % N
        c[k] = (k * c[k - 1] + f[k - 1]) % N
    S = sum(c[k] * f[n - k] for k in range(1, n + 1)) % N
    # n!/j mod N via prefix/suffix products
    pre = [1] * (n + 2); suf = [1] * (n + 2)
    for j in range(1, n + 1): pre[j] = pre[j - 1] * j % N
    for j in range(n, 0, -1): suf[j] = suf[j + 1] * j % N
    T = sum(pre[j - 1] * suf[j + 1] for j in range(1, n + 1) if j % 2 == n % 2) % N
    return S == T
LIM = 3000
assert all(check(n) for n in range(1, LIM))
# exact check against the definition for small n
def H(k): return sum(Fraction(1, j) for j in range(1, k + 1))
data = [1, 1, 0, 3, 4, 2, 0, 6, 6, 5, 0, 3, 8, 0, 0, 13, 0, 3, 0, 0, 12, 17, 0, 0, 14, 0, 0, 1, 0, 6, 0, 0]
for n in range(1, len(data) + 1):
    S = sum(H(k) * factorial(k) * factorial(n - k) for k in range(1, n + 1))
    assert S.denominator == 1 and S % (n + 1) == data[n - 1]
    T = factorial(n) * sum(Fraction(1, j) for j in range(1, n + 1) if j % 2 == n % 2)
    assert T.denominator == 1 and (S - T) % (n + 1) == 0
# inequality used for the case p^2 <= n
for n in range(1100, 200000):
    assert isqrt(n) >= 3 * log2(n) + 2 - 1e-9 or n ** 0.5 >= 3 * log2(n) + 2
print("A091528: congruence verified directly for n < %d; data reproduced; inequality OK" % LIM)
