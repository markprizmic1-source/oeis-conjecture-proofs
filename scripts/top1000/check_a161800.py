"""A161800 (rank 1055): A(q) = exp(Sum A002129(n)*2*A006519(n) q^n/n) = psi(q)^2 * Prod_{k>=1} psi(q^(2^k)) phi(-q^(2^k))^(2^k-1)
= phi(q) * R(q^4) with R in Z[[q]].  Hence a(n) = 0 for n == 2,3 (mod 4) and Q_1/Q_0 = 2 psi(q^2)/phi(q) = theta_2/(q^(1/4) theta_3).
All series are computed exactly with integer/rational arithmetic to order N."""
from fractions import Fraction as Fr
N = 400
def mul(a, b):
    c = [0] * N
    for i, x in enumerate(a):
        if x:
            for j in range(N - i):
                if b[j]: c[i + j] += x * b[j]
    return c
def inv(a):
    b = [Fr(0)] * N; b[0] = Fr(1, a[0])
    for n in range(1, N):
        b[n] = -sum(a[k] * b[n - k] for k in range(1, n + 1)) / a[0]
    return b
def exp_series(L):      # L[0] = 0; returns exp(L) via b' = L' b
    b = [Fr(0)] * N; b[0] = Fr(1)
    for n in range(1, N):
        b[n] = sum(k * L[k] * b[n - k] for k in range(1, n + 1)) / n
    return b
def sub(a, k, sign=1):  # a(sign * q^k)
    c = [0] * N
    for i, x in enumerate(a):
        if i * k < N: c[i * k] = x * (sign ** i)
    return c
def pw(a, e):
    r = [1] + [0] * (N - 1)
    for _ in range(e): r = mul(r, a)
    return r
psi = [0] * N
n = 0
while n * (n + 1) // 2 < N: psi[n * (n + 1) // 2] = 1; n += 1
phi = [0] * N
n = 0
while n * n < N:
    phi[n * n] += 1 if n == 0 else 2; n += 1
A002129 = lambda n: sum(d if d % 2 else -d for d in range(1, n + 1) if n % d == 0)
A006519 = lambda n: n & -n
L = [Fr(0)] + [Fr(A002129(n) * 2 * A006519(n), n) for n in range(1, N)]
A = exp_series(L)
assert all(x.denominator == 1 for x in A); A = [int(x) for x in A]
data = [1,2,0,0,-6,-16,0,0,-8,18,0,0,112,176,0,0,-86,-544,0,0,-752,-160,0,0,1360,2834,0,0,1216,-5104,0,0,-5384,3232,
        0,0,10762,18032,0,0,-8176,-68992,0,0,-59888,48400,0,0,130160,143074,0,0,47696,-343088,0,0]
assert A[:len(data)] == data
# product formula
P = pw(psi, 2); k = 1
while 2 ** k < N:
    Q = 2 ** k
    P = mul(P, mul(sub(psi, Q), pw(sub(phi, Q, -1), Q - 1)))
    k += 1
assert P == A
# classical identities (Berndt, Ramanujan's Notebooks III, Entry 25), checked to order N
assert mul(phi, sub(psi, 2)) == pw(psi, 2)                                  # phi(q) psi(q^2) = psi(q)^2
assert mul(phi, sub(phi, 1, -1)) == pw(sub(phi, 2, -1), 2)                  # phi(q) phi(-q) = phi(-q^2)^2
assert mul(psi, sub(psi, 1, -1)) == mul(sub(psi, 2), sub(phi, 2, -1))       # psi(q) psi(-q) = psi(q^2) phi(-q^2)
assert phi == [sub(phi, 4)[i] + (2 * sub(psi, 8)[i - 1] if i >= 1 else 0) for i in range(N)]   # phi(q) = phi(q^4) + 2q psi(q^8)
# conjectures
assert all(A[n] == 0 for n in range(N) if n % 4 in (2, 3))
Q0 = [A[4 * i] for i in range(N // 4)] + [0] * (N - N // 4)
Q1 = [A[4 * i + 1] for i in range(N // 4)] + [0] * (N - N // 4)
ratio = mul(Q1, [x for x in inv(Q0)])
target = mul([2 * x for x in sub(psi, 2)], inv(phi))
M = N // 4
assert ratio[:M] == target[:M]
print("A161800: product formula, identities, a(n)=0 for n==2,3 mod 4, and Q_1/Q_0 = 2psi(q^2)/phi(q) verified to order", N)
