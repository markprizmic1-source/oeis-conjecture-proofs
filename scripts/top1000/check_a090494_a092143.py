# A090494: a(n)=prod_{j,k<=n} lcm(j,k); Bala: v_p(a(n)) = sum_k [(2p^k-1) q_k^2 + 2 q_k r_k], q_k=floor(n/p^k), r_k=n mod p^k.
# A092143: a(n)=prod_{m<=n} prod_{d|m} d; Bala: v_p(a(n)) = sum_k b(floor(n/p^k)), b = A006218.
from math import lcm, prod
from sympy import primerange, divisors
def vp(x, p):
    c = 0
    while x % p == 0: x //= p; c += 1
    return c
ok = True
b = lambda m: sum(m//k for k in range(1, m+1))
a090494 = [1, 1, 8, 7776, 1146617856, 1289945088000000000]
for n in range(0, 61):
    A = prod(lcm(j, k) for j in range(1, n+1) for k in range(1, n+1))
    B = prod(prod(divisors(m)) for m in range(1, n+1))
    if n < len(a090494): ok &= A == a090494[n]
    for p in primerange(2, 70):
        s1 = 0; s2 = 0; pk = p
        while pk <= n:
            q, r = divmod(n, pk); s1 += (2*pk - 1)*q*q + 2*q*r; s2 += b(n//pk); pk *= p
        ok &= vp(A, p) == s1 and vp(B, p) == s2
print('A090494/A092143 checks:', ok)
