"""A001523 (stacks) vs A342528: a(n) - a(n-1) = A342528(n-1), plus the two theta-quotient formulas used in the proof."""
from ps import mul, inv
N = 160
def ok(n, c): print(('PASS ' if c else 'FAIL ') + n)
def poch(k):
    r = [1] + [0]*(N-1)
    for j in range(1, k+1):
        f = [0]*N; f[0] = 1
        if j < N: f[j] = -1
        r = mul(r, f, N)
    return r
P = [poch(k) for k in range(N)]; Pi = [inv(p, N) for p in P]
U = [0]*N; U[0] = 1
for m in range(1, N):
    t = mul(Pi[m-1], Pi[m], N)
    for i in range(N-m): U[i+m] += t[i]
F0 = [0]*N; F1 = [0]*N
for k in range(N):
    if 2*k < N:
        t = mul(Pi[k], Pi[k], N)
        for i in range(N-2*k): F0[i+2*k] += t[i]
    if 2*k+1 < N:
        t = mul(Pi[k+1], Pi[k], N)
        for i in range(N-2*k-1): F1[i+2*k+1] += t[i]
G = [F0[i] + F1[i] for i in range(N)]
ok('A001523 data', [int(v) for v in U[:12]] == [1, 1, 2, 4, 8, 15, 27, 47, 79, 130, 209, 330])
ok('A342528 data', [int(v) for v in G[:12]] == [1, 1, 2, 4, 7, 12, 20, 32, 51, 79, 121, 182])
ok('conjecture a(n)-a(n-1) = A342528(n-1), 2 <= n < 160', all(U[n] - U[n-1] == G[n-1] for n in range(2, N)))
E2 = mul(P[N-1], P[N-1], N)
S = [0]*N
for n in range(1, 30):
    if n*(n+1)//2 < N: S[n*(n+1)//2] += (-1)**n
ok('(x;x)^2 F0 = 1 + 2 sum_{n>=1} (-1)^n x^{n(n+1)/2}', [int(v) for v in mul(F0, E2, N)] == [1 if i == 0 else 2*S[i] for i in range(N)])
T1 = [0]*N
for n in range(1, 30):
    for e, s in ((n*(n+3)//2, 1), (n*(n+1)//2, -1)):
        if e < N: T1[e] += s*(-1)**n
ok('(x;x)^2 F1 = sum_{n>=1} (-1)^n (x^{n(n+3)/2} - x^{n(n+1)/2})', [int(v) for v in mul(F1, E2, N)] == T1)
ok('stacks: (x;x)^2 (U-1) = -sum_{n>=1} (-1)^n x^{n(n+1)/2}', [int(v) for v in mul([U[0]-1] + U[1:], E2, N)] == [-v for v in S])
