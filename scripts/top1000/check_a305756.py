# Check script for the A305756 note: (q*(j(q)+b))^(1/f(b)) has integer coefficients.
from fractions import Fraction as Fr
N = 30
def sigma3(n): return sum(d**3 for d in range(1, n+1) if n % d == 0)
E4 = [1] + [240*sigma3(n) for n in range(1, N)]
def mul(a, b):
    c = [0]*N
    for i, x in enumerate(a):
        if x:
            for j in range(N-i): c[i+j] += x*b[j]
    return c
E43 = mul(mul(E4, E4), E4)
# Delta = q prod (1-q^n)^24
P = [1] + [0]*(N-1)
for n in range(1, N):
    for _ in range(24):
        P = [P[k] - (P[k-n] if k >= n else 0) for k in range(N)]
Delta = [0] + P[:N-1]
Pinv = [Fr(0)]*N; Pinv[0] = Fr(1)
for n in range(1, N): Pinv[n] = -sum(P[k]*Pinv[n-k] for k in range(1, n+1))
qj = [int(x) for x in mul([Fr(x) for x in E43], Pinv)]          # q*j(q)
assert qj[:3] == [1, 744, 196884]
def root(F, m):   # F^(1/m) with constant term 1, solved coefficient by coefficient
    R = [Fr(0)]*N; R[0] = Fr(1)
    for n in range(1, N):
        Rm = [Fr(1)] + [Fr(0)]*(N-1)
        for _ in range(m): Rm = mul(Rm, R)      # R[n] is still 0 here
        R[n] = (F[n] - Rm[n]) / m                 # coefficient n of R^m is m*R[n] + (lower terms)
    return R
def v(x, p):
    x = abs(x); c = 0
    if x == 0: return 99
    while x % p == 0: x //= p; c += 1
    return c
def f(b):
    if b == 0: return 24
    p, q = v(b, 2), v(b, 3)
    return 2**max(0, min(3, p-1)) * 3**max(0, min(1, q-1))
assert [int(x) for x in root([Fr(c) for c in [qj[0]] + [qj[k] - 720*(k == 1) for k in range(1, N)]], 24)[:7]] == [1,1,8192,707073,-754075135,-132208502783,90102565204481]
for b in list(range(-800, 801, 1)):
    F = [Fr(qj[k] + (b if k == 1 else 0)) for k in range(N)]
    m = f(b)
    if m == 1: continue
    R = root(F, m)
    assert all(c.denominator == 1 for c in R[:16]), b
# the key congruences: E4^3 == 1 (mod 16) and (mod 9)
assert all((c - (1 if k == 0 else 0)) % 144 == 0 for k, c in enumerate(E43))
print('A305756: DATA ok; (q(j+b))^(1/f(b)) integral to q^15 for all -800 <= b <= 800; E4^3 == 1 mod 144')
