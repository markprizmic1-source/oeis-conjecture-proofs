"""A063863 / A063864: theta series of the A15 packing (8 translates of 4Z^3) w.r.t. origin and (0,1,2).
Proof: with S_r = sum_x q^{(4x+r)^2}: S_0 = phi(q^16), S_1 = S_3 = q psi(q^8), S_2 = 2 q^4 psi(q^32),
 origin:  S_0^3 + S_2^3 + 6 S_0 S_1 S_2          = A004013(q^4) + 12 q^5 phi(q^16)psi(q^8)psi(q^32)
 (0,1,2): S_0^3 + S_0^2 S_2 + 2 S_0 S_1 S_2 + 4 S_1^2 S_2
        = phi(q^4)phi(q^16)^2 + 4 q^5 phi(q^16)psi(q^8)psi(q^32) + 8 q^6 psi(q^8)^2 psi(q^32)
 and phi(q^2)psi(q)psi(q^4) = f4^4/f1 (4-cores, A045831), psi(q)^2 psi(q^4) = A213624, phi(q)phi(q^4)^2 = A329290."""
import itertools
N = 600
B = int((2 * N) ** 0.5) + 6
T = [(0,0,0),(2,2,2),(0,1,2),(2,0,1),(1,2,0),(0,-1,2),(2,0,-1),(-1,2,0)]
def theta(center):
    a = [0] * (N + 1)
    rng = range(-B // 4 - 2, B // 4 + 3)
    for t in T:
        for x, y, z in itertools.product(rng, repeat=3):
            v = (4*x + t[0] - center[0], 4*y + t[1] - center[1], 4*z + t[2] - center[2])
            m = v[0]**2 + v[1]**2 + v[2]**2
            if m <= N: a[m] += 1
    return a
def mul(a, b):
    c = [0] * (N + 1)
    for i, x in enumerate(a):
        if x:
            for j in range(N + 1 - i): c[i + j] += x * b[j]
    return c
def phi(k):
    a = [0] * (N + 1)
    for x in range(-B, B + 1):
        if k * x * x <= N: a[k * x * x] += 1
    return a
def psi(k):
    a = [0] * (N + 1)
    for x in range(0, B + 1):
        if k * x * (x + 1) // 2 <= N: a[k * x * (x + 1) // 2] += 1
    return a
# A004013 = phi(q)^3 + 8 q^3 psi(q^8)^3 ... use its definition phi(q^4)^3 + 8 q^3 psi(q^8)^3, bcc theta
def shift(a, s): return [0] * s + a[:N + 1 - s]
bcc = [x + 8 * y for x, y in zip(mul(mul(phi(4), phi(4)), phi(4)), shift(mul(mul(psi(8), psi(8)), psi(8)), 3))]
# A045831 g.f. prod (1-q^{4k})^4/(1-q^k)
def eta_quot():
    a = [0] * (N + 1); a[0] = 1
    for k in range(1, N + 1):
        # multiply by 1/(1-q^k)
        for i in range(k, N + 1): a[i] += a[i - k]
    for k in range(4, N + 1, 4):
        for _ in range(4):
            for i in range(N, k - 1, -1): a[i] -= a[i - k]
    return a
core4 = eta_quot()
A213624 = mul(mul(psi(1), psi(1)), psi(4))
A329290 = mul(phi(1), mul(phi(4), phi(4)))
# check the q-series lemma phi(q^2)psi(q)psi(q^4) = f4^4/f1
assert mul(mul(phi(2), psi(1)), psi(4)) == core4
th0 = theta((0, 0, 0)); th1 = theta((0, 1, 2))
data0 = [1,0,0,0,0,12,0,0,0,0,0,0,8,12,0,0,6,0,0,0,0,24,0,0,0,0,0,0,0,36,0,0]
data1 = [1,0,0,0,2,4,8,0,0,0,0,0,0,4,16,0,6,0,0,0,8,8,8,0,0,0,0,0,0,12,16,0]
assert th0[:32] == data0 and th1[:32] == data1
for n in range(N + 1):
    f0 = (bcc[n // 4] if n % 4 == 0 else 0) + (12 * core4[(n - 5) // 8] if n >= 5 and (n - 5) % 8 == 0 else 0)
    f1 = (A329290[n // 4] if n % 4 == 0 else 0) + (4 * core4[(n - 5) // 8] if n >= 5 and (n - 5) % 8 == 0 else 0) \
         + (8 * A213624[(n - 6) // 8] if n >= 6 and (n - 6) % 8 == 0 else 0)
    assert th0[n] == f0, n
    assert th1[n] == f1, n
print("A063863/A063864 formulas verified to n =", N, "(and the eta-product lemma)")
