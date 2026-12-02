"""A005411 (rank 1313): the conjectured continued fraction
A(x) = 1 + x/(1 - 4x - 3^2 x^2/(1 - 8x - 5^2 x^2/(1 - 12x - 7^2 x^2/(1 - ...)))) is the odd contraction of the
S-fraction 1/(1 - c1 x/(1 - c2 x/...)), c = 1,3,3,5,5,7,7,..., which follows from the Riccati equation
2x^2 A' = -1 + A - x A^2 by the substitution B = 1/(1 - (p+q) x C): (p,q) -> (2-p, p+q).  Exact check to order N."""
from fractions import Fraction as Fr
N = 120
# a(n) from Somos's recurrence: u(1)=1, u(n) = (2n-4) u(n-1) + sum u(k)u(n-k); a(0)=1, a(n)=u(n+1)
u = [0, 1]
for n in range(2, N + 2):
    u.append((2*n - 4) * u[n - 1] + sum(u[k] * u[n - k] for k in range(1, n)))
a = [1] + [u[n + 1] for n in range(1, N)]
assert a[:12] == [1,1,4,25,208,2146,26368,375733,6092032,110769550,2232792064,49426061818]
# Riccati equation 2x^2 A' = -1 + A - x A^2
A2 = [sum(a[i] * a[n - i] for i in range(n + 1)) for n in range(N)]
for n in range(N):
    lhs = 2 * (n - 1) * a[n - 1] if n >= 1 else 0
    rhs = (-1 if n == 0 else 0) + a[n] - (A2[n - 1] if n >= 1 else 0)
    assert lhs == rhs, n
# S-fraction coefficients from the (p,q) map
p, q = 0, 1; c = []
for k in range(N):
    c.append(p + q); p, q = 2 - p, p + q
assert c[:7] == [1, 3, 3, 5, 5, 7, 7]
def series_inv(b):            # 1/b for power series b with b[0] = 1
    r = [Fr(0)] * N; r[0] = Fr(1)
    for n in range(1, N):
        r[n] = -sum(b[k] * r[n - k] for k in range(1, n + 1))
    return r
def mulx(b, k=1): return [Fr(0)] * k + b[:N - k]
# evaluate the conjectured J-fraction bottom-up with depth D (enough for N coefficients)
D = N + 2
T = [Fr(1)] + [Fr(0)] * (N - 1)           # tail approximated by 1
for m in range(D, 0, -1):                   # level m: 1 - 4m x - (2m+1)^2 x^2 * (1/T)
    invT = series_inv(T)
    T = [Fr(1) if i == 0 else Fr(0) for i in range(N)]
    T[1] -= 4 * m
    tail = mulx(invT, 2)
    T = [t - (2*m + 1) ** 2 * s for t, s in zip(T, tail)]
J = [Fr(1)] + [Fr(0)] * (N - 1)
inv = series_inv(T)
J = [j + s for j, s in zip(J, mulx(inv, 1))]
assert J == [Fr(v) for v in a], "J-fraction mismatch"
print("A005411: Riccati equation and the conjectured J-fraction agree with a(n) for n <", N)
