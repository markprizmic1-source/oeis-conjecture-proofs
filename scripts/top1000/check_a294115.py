# Check script for the A294115 note: conjectures (C1) and (C2).
from fractions import Fraction as Fr
from math import factorial, comb
import random
N = 14
def mul(a, b):
    c = [Fr(0)]*N
    for i, x in enumerate(a):
        if x:
            for j in range(N - i): c[i+j] += x*b[j]
    return c
def compose(A, B):  # A(B), B[0] = 0
    r = [Fr(0)]*N; p = [Fr(1)] + [Fr(0)]*(N-1)
    for k in range(N):
        if A[k]: r = [x + A[k]*y for x, y in zip(r, p)]
        p = mul(p, B)
    return r
def log1p(g):  # log(1+g), g[0]=0
    r = [Fr(0)]*N; p = [Fr(1)] + [Fr(0)]*(N-1)
    for k in range(1, N):
        p = mul(p, g); r = [x + Fr((-1)**(k+1), k)*y for x, y in zip(r, p)]
    return r
def exp_(a):  # exp(a), a[0]=0
    r = [Fr(0)]*N; r[0] = Fr(1)
    for n in range(1, N): r[n] = sum(k*a[k]*r[n-k] for k in range(1, n+1))/n
    return r
def revert(f):  # compositional inverse of f = x + ...
    h = [Fr(0), Fr(1)] + [Fr(0)]*(N-2)
    for n in range(2, N):
        h[n] = Fr(0); h[n] = -compose(f, h)[n]
    return h
def output_from_G(G):
    g = G[:]; g[0] = Fr(0)
    H = revert(log1p(g))                              # sum L(n) x^n / n!
    L = [H[n]*factorial(n) for n in range(N)]
    assert all(x.denominator == 1 for x in L)
    a = [Fr(0)] + [L[n]/n for n in range(1, N)]       # sum L(n) x^n / n
    return L, exp_(a)
# (C1) random integer series G with G(0) = G'(0) = 1
random.seed(1)
for trial in range(30):
    G = [Fr(1), Fr(1)] + [Fr(random.randint(-5, 5)) for _ in range(N-2)]
    L, out = output_from_G(G)
    assert all(c.denominator == 1 for c in out), trial
    # L(n) = sum_k h_k k! S(n,k) with h = g^{-1}
    g = G[:]; g[0] = Fr(0); h = revert(g)
    S = lambda n, k: sum((-1)**(k-j)*comb(k, j)*j**n for j in range(k+1))   # = k! S(n,k)
    for n in range(1, N): assert L[n] == sum(h[k]*S(n, k) for k in range(1, n+1))
# (C2) G = 1 + x G^m
for m in range(0, 7):
    G = [Fr(1)] + [Fr(0)]*(N-1)
    for it in range(N + 2):
        Gm = [Fr(1)] + [Fr(0)]*(N-1)
        for _ in range(m): Gm = mul(Gm, G)
        G = [Fr(1)] + [Fr(0)]*(N-1); G = [x + y for x, y in zip(G, [Fr(0)] + Gm[:N-1])]
    L, out = output_from_G(G)
    assert all(L[n] == (1-m)**n - (-m)**n for n in range(1, N))
    target = mul([Fr(1), Fr(m)] + [Fr(0)]*(N-2), [Fr((-(m-1))**k) for k in range(N)])   # (1+mx)/(1+(m-1)x)
    assert out == target, m
# A294115 data: A = exp(sum L(n) x^n/n) with sum L(n) x^n/n! = reversion(log(1 + x/A(x)))
A = [Fr(1)] + [Fr(0)]*(N-1)
for it in range(N + 2):
    Ainv = [Fr(0)]*N; Ainv[0] = Fr(1)
    for n in range(1, N): Ainv[n] = -sum(A[k]*Ainv[n-k] for k in range(1, n+1))
    G = [Fr(1)] + Ainv[:N-1]                          # 1 + x/A(x)
    L, A = output_from_G(G)
assert [int(c) for c in A[:10]] == [1,1,2,10,143,5959,904224,696895088,3563009122225,144004257475683137]
print('A294115: (C1) integrality on 30 random G, (C2) for m = 0..6, and the DATA verified to x^%d' % (N-1))
