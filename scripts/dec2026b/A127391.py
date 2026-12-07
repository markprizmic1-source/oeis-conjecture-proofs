"""A127391: sqrt(k) = theta_2/theta_3 in powers of x = q^(1/4)  (offset 0: a(1)=2, a(5)=-4, ...).
(1) Baruchel: a(n) = 2*A208933(n) - A212318(n), n>0.  Equivalent to 2 phi(y^4)^2 - phi(y^2)^2 = phi(y)phi(-y).
(2) Plouffe: sum_{n>=1} a(n) e^{-pi n} = sqrt(k_16) = 3 + 2 sqrt2 - 2 sqrt(4+3 sqrt2)   [true with e^{-pi n};
    with e^{-pi (n-1)} as printed in the entry the sum is e^pi times larger, ~ 2.0000 ].  Algebraic check via sympy."""
import sympy as sp
import mpmath as mp
N = 400
def phi(k, sign=1):
    a = [0] * (N + 1)
    for x in range(-40, 41):
        if k * x * x <= N: a[k * x * x] += sign ** (x * x % 2)
    return a
def psi(k):
    a = [0] * (N + 1)
    for x in range(0, 60):
        if k * x * (x + 1) // 2 <= N: a[k * x * (x + 1) // 2] += 1
    return a
def mul(a, b):
    c = [0] * (N + 1)
    for i, x in enumerate(a):
        if x:
            for j in range(N + 1 - i): c[i + j] += x * b[j]
    return c
def inv(a):
    b = [0] * (N + 1); b[0] = 1 // a[0]
    for n in range(1, N + 1):
        b[n] = -sum(a[k] * b[n - k] for k in range(1, n + 1)) // a[0]
    return b
# sqrt(k) = 2 x psi(x^8) / phi(x^4)
sk = [0] + [2 * c for c in mul(psi(8), inv(phi(4)))][:N]
assert sk[:14] == [0, 2, 0, 0, 0, -4, 0, 0, 0, 10, 0, 0, 0, -20]
A208933 = mul(phi(4), inv(phi(1, -1)))
A212318 = mul(mul(phi(2), phi(2)), inv(mul(phi(1, -1), phi(4))))
assert A208933[:10] == [1, 2, 4, 8, 16, 28, 48, 80, 128, 202] and A212318[:10] == [1, 2, 8, 16, 32, 60, 96, 160, 256, 394]
assert all(sk[n] == 2 * A208933[n] - A212318[n] for n in range(1, N + 1))
# the two classical identities used
lhs = [2 * u - v for u, v in zip(mul(phi(4), phi(4)), mul(phi(2), phi(2)))]
assert lhs == mul(phi(1), phi(1, -1)) == mul(phi(2, -1), phi(2, -1))
print("(1) Baruchel identity verified to n =", N)
# (2) singular value
mp.mp.dps = 60
x = mp.e ** (-mp.pi)
val = mp.fsum(sk[n] * x ** n for n in range(1, N + 1))
s = 3 + 2 * mp.sqrt(2) - 2 * mp.sqrt(4 + 3 * mp.sqrt(2))
assert abs(val - s) < mp.mpf(10) ** -55
print("(2) sum a(n) e^{-pi n} =", mp.nstr(val, 30), " ; printed version sum a(n) e^{-pi(n-1)} =", mp.nstr(val * mp.e ** mp.pi, 20))
r2 = sp.sqrt(2)
u = sp.sqrt(3 * r2 - 4)          # k'_4 = 2u,  k_4 = 3 - 2 sqrt2
assert sp.simplify((2 * u) ** 2 + (3 - 2 * r2) ** 2 - 1) == 0
k16 = (1 - 2 * u) / (1 + 2 * u)  # Landen: k(q^2) = (1-k'(q))/(1+k'(q)), q = e^{-2 pi}
S = 3 + 2 * r2 - 2 * sp.sqrt(4 + 3 * r2)
mpoly = sp.minimal_polynomial(sp.expand(S ** 2) - k16, sp.Symbol('t'))
print("minimal polynomial of S^2 - k_16:", mpoly)
assert mpoly == sp.Symbol('t')
assert S.evalf(50) > 0
print("(2) sqrt(k_16) = 3 + 2 sqrt2 - 2 sqrt(4 + 3 sqrt2) proved (exact algebraic identity)")
