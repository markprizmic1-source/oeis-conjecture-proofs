# A398189: T(n,k) = v2(S), S = A398187(n,k) = sum_{j=0}^{m} (m!/j!) n^j, m = n-k.
from math import factorial
def v2(x):
    c = 0
    while x % 2 == 0: x //= 2; c += 1
    return c
def S(n, k):
    m = n - k
    return sum(factorial(m)//factorial(j) * n**j for j in range(m+1))
data = [0,1,0,1,0,0,1,0,2,0,3,1,1,0,0,1,0,2,0,1,0,4,3,3,1,1,0,0,1,0,2,0,1,0,3,0,7,4,4,3,3,1,1,0,0,1,0,2,0,1,0,3,0,1,0,8,7,7,4,4,3,3,1,1,0,0,1,0,2,0,1,0,3,0,1,0,2,0,10,8,8,7,7,4,4,3,3,1,1,0,0]
flat = [v2(S(n, k)) for n in range(0, 13) for k in range(n+1)]
ok = flat[:len(data)] == data
def conj(n, k):
    if n % 2 == 0: return v2(factorial(n-k)) if n - k > 0 else 0
    if k == 0: return 1
    if k % 2 == 1: return 0
    if k % 16 == 14: return None
    return v2(k+2)
for n in range(0, 260):
    for k in range(n+1):
        c = conj(n, k)
        if c is not None: ok &= v2(S(n, k)) == c
# the finite mod-16 reduction for odd n, even k (m odd): S = n^m * sum_{j<=5} m^(j falling) n^(-j) mod 16
def ff(m, j):
    r = 1
    for i in range(j): r *= (m - i)
    return r
for m16 in range(1, 16, 2):
    for n16 in range(1, 16, 2):
        k16 = (n16 - m16) % 16
        if (k16 + 2) % 16 == 0: continue
        val = sum(ff(m16, j) * pow(n16, -j, 16) for j in range(6)) % 16
        ok &= val != 0 and v2(val) == v2(k16 + 2) if val else False
print('A398189 checks:', ok)
