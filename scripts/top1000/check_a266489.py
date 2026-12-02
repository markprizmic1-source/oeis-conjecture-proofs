# Check script for the A266489 note: [x^n] A(x/A(x)^n) = 0 (n > 1); n | a(n) and 2 | a(n) for n >= 2.
N = 60
def mul(a, b):
    c = [0]*N
    for i, x in enumerate(a):
        if x:
            for j in range(N - i): c[i+j] += x*b[j]
    return c
def inv(a):  # a[0] = 1, integer series
    b = [0]*N; b[0] = 1
    for n in range(1, N): b[n] = -sum(a[k]*b[n-k] for k in range(1, n+1))
    return b
def pw(a, e):
    r = [1] + [0]*(N-1); base = a
    while e:
        if e & 1: r = mul(r, base)
        base = mul(base, base); e >>= 1
    return r
A = [1, 1] + [0]*(N-2)
for n in range(2, N):
    Ainv = inv(A)
    s = 0
    for k in range(1, n):
        s += A[k] * pw(Ainv, n*k)[n-k]    # a(k) [x^(n-k)] A^(-nk)
    A[n] = -s
data = [1,1,2,12,132,2180,49098,1428602,51861128,2290563882,120711239660]
assert A[:11] == data
for n in range(1, N):
    assert A[n] % n == 0, n
    if n >= 2: assert A[n] % 2 == 0, n
# the lemma: v_p([x^r] G^(p^e m)) >= e - v_p(r) for G in Z[[x]], G(0) = 1 (spot check with G = A^(-k))
def vp(x, p):
    if x == 0: return 99
    c = 0
    while x % p == 0: x //= p; c += 1
    return c
Ainv = inv(A)
for p, e, m in ((2, 3, 1), (2, 2, 3), (3, 2, 1), (3, 1, 5), (5, 1, 2), (2, 4, 1)):
    n = p**e * m
    for k in (1, 2, 3):
        G = pw(Ainv, k); Gn = pw(G, n)
        for r in range(1, N):
            if vp(r, p) <= e: assert vp(Gn[r], p) >= e - vp(r, p), (p, e, m, k, r)
print('A266489: n | a(n) and 2 | a(n) (n >= 2) verified for n < %d; lemma spot-checked' % N)
