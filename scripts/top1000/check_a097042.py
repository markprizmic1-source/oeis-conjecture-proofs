# Exact power-series checks (integers / Fractions mod q^N) for the A097042 note.
from fractions import Fraction as Fr
N = 160
def mul(a, b):
    c = [0]*N
    for i, x in enumerate(a):
        if x:
            for j in range(N - i):
                if b[j]: c[i+j] += x*b[j]
    return c
def inv(a):
    b = [Fr(0)]*N; b[0] = Fr(1, 1)/a[0]
    for n in range(1, N):
        b[n] = -sum(a[k]*b[n-k] for k in range(1, n+1))/a[0]
    return b
def mono(e, c=1):
    v = [0]*N
    if e < N: v[e] = c
    return v
def one_plus(e, s=1):   # 1 + s q^e
    v = mono(0); 
    if e < N: v[e] += s
    return v
def poch(sign, upto):   # prod_{k=1..upto} (1 + sign*q^k)
    v = mono(0)
    for k in range(1, upto+1):
        if k >= N: break
        v = mul(v, one_plus(k, sign))
    return v
qq = poch(-1, N)            # (q;q)_inf
D = poch(+1, N)             # (-q;q)_inf
phi = [0]*N; phi[0] = 1     # phi(-q)
m = 1
while m*m < N: phi[m*m] += 2*(-1)**m; m += 1
J = [Fr(0)]*N               # sum_{n>=1} (-1)^n q^{n(3n+1)/2}/(1+q^n)
n = 1
while n*(3*n+1)//2 < N:
    J = [x+y for x, y in zip(J, mul(mono(n*(3*n+1)//2, (-1)**n), inv(one_plus(n))))]; n += 1
# Bala's LHS: 1 + 2 sum_{n>=1} q^{n(n+1)/2}/((1+q^n)(q;q)_n)
B = [Fr(0)]*N; B[0] = Fr(1)
n = 1
while n*(n+1)//2 < N:
    t = mul(mono(n*(n+1)//2, 2), inv(mul(one_plus(n), poch(-1, n))))
    B = [x+y for x, y in zip(B, t)]; n += 1
# W = sum (-q)^n/(-q;q)_n,  f = sum q^{n^2}/(-q;q)_n^2,  RF = sum q^{n^2+n}/((-q;q)_n(-q;q)_{n+1})
W = [Fr(0)]*N; f = [Fr(0)]*N; RF = [Fr(0)]*N
for n in range(N):
    W = [x+y for x, y in zip(W, mul(mono(n, (-1)**n), inv(poch(1, n))))]
    if n*n < N:
        f = [x+y for x, y in zip(f, mul(mono(n*n), inv(mul(poch(1, n), poch(1, n)))))]
    if n*n+n < N:
        RF = [x+y for x, y in zip(RF, mul(mono(n*n+n), inv(mul(poch(1, n), poch(1, n+1)))))]
two = mono(0, 2)
oneplus4J = [Fr(1 if i == 0 else 0) + 4*J[i] for i in range(N)]
print('Rogers-Fine specialisation  W == RF        :', W == RF)
print('telescoping                 f + W == 2      :', [x+y for x, y in zip(f, W)] == two)
print('Watson                      (q;q)f == 1+4J  :', mul(qq, f) == oneplus4J)
print('Bala LHS == (-q;q)_inf f                    :', B == mul(D, f))
print('Bala LHS * phi(-q) == 1+4J (the conjecture) :', mul(B, phi) == oneplus4J)
# OEIS data of A097042 and A026832
a097042 = [1,2,0,4,2,4,4,8,8,10,12,16,20,24,28,36,42,48,60,72,84,100,116,136,160,186,216,252,292,336,388,448,512,588,672,768,878,1000,1136,1292,1464,1656,1876,2120,2388,2696,3032,3408,3832,4298,4816,5396,6036,6744,7532,8404]
print('matches A097042 data (56 terms)             :', [int(x) for x in B[:56]] == a097042)
# distinct partitions with odd least part: sum_k q^(2k-1) prod_{j>=2k}(1+q^j)
F = [0]*N
for k in range(1, (N+1)//2+1):
    if 2*k-1 >= N: break
    t = mono(2*k-1)
    for j in range(2*k, N): t = mul(t, one_plus(j))
    F = [x+y for x, y in zip(F, t)]
print('Bala LHS == 1 + 2*(g.f. of A026832)         :', B == [Fr(1 if i == 0 else 0) + 2*F[i] for i in range(N)])
# The [Fine] formula as printed in A026832: (1 + sum a(n) q^n)*phi(-q) = J  -> false (constant terms 1 vs 0)
lhs = mul([1]+F[1:], phi)
print('A026832 printed Fine formula holds?          :', lhs == J, '(constant terms', lhs[0], 'vs', J[0], ')')
print('corrected: (1 + 2 sum a(n)q^n) phi(-q) == 1+4J:', mul([1]+[2*x for x in F[1:]], phi) == oneplus4J)
print('N =', N)
