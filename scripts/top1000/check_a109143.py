"""A109143 = cube root of the E6 theta series.  Conjecture (Le Duy Phuc): growth constant
d = exp((2 Pi/sqrt 3) Re F(3/2) / F(-1/2)),  F(z) = 2F1(1/3, 2/3; 1; z).
Proof ingredients: Theta_E6 = a^3 + 2 c^3 (Borwein cubic theta functions), valence formula on Gamma0(3),
Schwarz triangle map of the signature-3 theory (x = c^3/a^3)."""
from fractions import Fraction as Fr
import mpmath as mp
N = 60
def mul(A, B):
    return [sum(A[i] * B[k - i] for i in range(k + 1)) for k in range(N)]
# a(q) = sum q^(m^2+mn+n^2)
a = [0] * N
R = 10
for m in range(-R, R + 1):
    for n in range(-R, R + 1):
        e = m * m + m * n + n * n
        if e < N: a[e] += 1
# c(q)^3 = 27 q prod (1-q^(3k))^9 / (1-q^k)^3
P = [1] + [0] * (N - 1)
for k in range(1, N):
    for _ in range(9):
        if 3 * k < N: P = [P[i] - (P[i - 3 * k] if i >= 3 * k else 0) for i in range(N)]
    for _ in range(3):                       # divide by (1 - q^k)
        Q = P[:]
        for i in range(k, N): Q[i] += Q[i - k]
        P = Q
c3 = [0] + [27 * P[i - 1] for i in range(1, N)]
a3 = mul(mul(a, a), a)
theta = [a3[i] + 2 * c3[i] for i in range(N)]
oeis_e6 = [1,72,270,720,936,2160,2214,3600,4590,6552,5184,10800,9360,12240,13500,17712,14760,25920,19710,26064,
           28080,36000,25920,47520,37638,43272,45900,59040,46800,75600,51840,69264,73710,88560,62208,108000,85176]
assert theta[:len(oeis_e6)] == oeis_e6
print("Theta_E6 = a^3 + 2 c^3 agrees with A004007 for %d terms" % len(oeis_e6))
# cube root (integer coefficients)
root = [Fr(1)] + [Fr(0)] * (N - 1)          # (1+T)^(1/3) via y' (theta) = (1/3) theta' y
for m in range(1, N):
    s = sum((Fr(1, 3) * j - (m - j)) * theta[j] * root[m - j] for j in range(1, m + 1))
    root[m] = s / m
assert all(r.denominator == 1 for r in root)
root = [int(r) for r in root]
a109143 = [1,24,-486,18960,-866028,43409520,-2305522278,127386486480,-7243559214894,420974335099176,
           -24888628571711040,1491922400816664432,-90454843306100805420,5536766153219810009520,
           -341663245004722577661324,21230836457057377337055600,-1327296238831338778081286796]
assert root[:len(a109143)] == a109143
print("cube root reproduces A109143 data")
mp.mp.dps = 90
F = lambda z: mp.hyp2f1(mp.mpf(1) / 3, mp.mpf(2) / 3, 1, z)
Fm = F(mp.mpf(-1) / 2)
Fp = mp.hyp2f1(mp.mpf(1) / 3, mp.mpf(2) / 3, 1, mp.mpc(1.5, 0) + mp.mpc(0, mp.mpf(10) ** -80))
d = mp.exp(2 * mp.pi / mp.sqrt(3) * mp.re(Fp) / Fm)
kot = mp.mpf('68.1926041339304593440433078460708736926328270041397481947611089811133711468')
print("d =", mp.nstr(d, 40), "; Kotesovec:", mp.nstr(kot, 40))
assert abs(d - kot) < mp.mpf(10) ** -70
print("Im F(3/2 + i0) / F(-1/2) =", mp.nstr(mp.im(Fp) / Fm, 30), " (sqrt3/2 =", mp.nstr(mp.sqrt(3) / 2, 30), ")")
assert abs(mp.im(Fp) / Fm - mp.sqrt(3) / 2) < mp.mpf(10) ** -60
# Theta_E6 at q0 = -1/d via modular product forms (exact functions, no truncation issue)
q0 = -1 / d
def a_of(q):   # a(q) = 1 + 6 sum_{n>=1} (q^n/(1-q^n)) * chi_{-3}(n)
    s = mp.mpf(0)
    for n in range(1, 4000):
        chi = 0 if n % 3 == 0 else (1 if n % 3 == 1 else -1)
        if chi: s += chi * q ** n / (1 - q ** n)
    return 1 + 6 * s
def c3_of(q):  # 27 q prod (1-q^(3k))^9/(1-q^k)^3
    p = mp.mpf(1)
    for k in range(1, 4000): p *= (1 - q ** (3 * k)) ** 9 / (1 - q ** k) ** 3
    return 27 * q * p
A0 = a_of(q0); C0 = c3_of(q0)
print("at q0 = -1/d: a^3 + 2c^3 =", mp.nstr(A0 ** 3 + 2 * C0, 10), "; x = c^3/a^3 =", mp.nstr(C0 / A0 ** 3, 30))
assert abs(A0 ** 3 + 2 * C0) < mp.mpf(10) ** -60
h = mp.mpf(10) ** -20
deriv = ((a_of(q0 + h) ** 3 + 2 * c3_of(q0 + h)) - (a_of(q0 - h) ** 3 + 2 * c3_of(q0 - h))) / (2 * h)
print("d/dq Theta_E6 at q0 =", mp.nstr(deriv, 15), "(nonzero: simple zero)")
t0 = mp.log(d) / (2 * mp.pi)
print("tau0 = 1/2 + i t0, t0 = %s > 1/(2 sqrt 3) = %s; |tau0 - 1/3|^2 = %s > 1/9" %
      (mp.nstr(t0, 15), mp.nstr(1 / (2 * mp.sqrt(3)), 15), mp.nstr(mp.mpf(1) / 36 + t0 ** 2, 15)))
r = [mp.mpf(root[n + 1]) / root[n] for n in (40, 58)]
print("a(n+1)/a(n): n=40:", mp.nstr(r[0], 12), " n=58:", mp.nstr(r[1], 12), " -> -d =", mp.nstr(-d, 12))
g = -q0 * deriv                     # Theta(q) = (1 - q/q0) g(q) near q0
cc = g ** (mp.mpf(1) / 3) / abs(mp.gamma(-mp.mpf(1) / 3))
print("c = (Theta'(q0)/d)^(1/3)/|Gamma(-1/3)| =", mp.nstr(cc, 25), "; Kotesovec c = 0.241679782171000058724170446760823")
assert abs(cc - mp.mpf('0.241679782171000058724170446760823529819630243406508395073992160578')) < mp.mpf(10) ** -15
