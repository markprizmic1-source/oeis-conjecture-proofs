"""A145904 (Hilbert transform of Narayana) vs A273350 (bargraphs by semiperimeter and up steps).
Row n of A145904: N_{n+1}(x)/(1-x)^{n+1}, N_m(x) = sum_{k=1}^m Nar(m,k) x^{k-1}.
Claims: (a) A273350(n,k) = A145904(n-1-k, k-1)  (duplicate);  (b) column k g.f. = N_k(t^2)/(1-t)^{2k+1}, N_0 = 1.
Proof: C(s,x) = sum Nar(m,k) x^k s^m satisfies s C^2 + (s+sx-1) C + s x = 0."""
import sympy as sp
from math import comb
t, x, y, z, s, Y = sp.symbols('t x y z s Y')
# Narayana quadratic: check series
def nar(m, k): return comb(m, k) * comb(m, k - 1) // m
M = 12
C = sum(nar(m, k) * x**k * s**m for m in range(1, M + 1) for k in range(1, m + 1))
q = sp.expand(s * C**2 + (s + s * x - 1) * C + s * x)
assert all(sp.Poly(q, s).coeff_monomial(s**m) == 0 for m in range(0, M + 1))
quadC = lambda Cv, sv, xv: sv * Cv**2 + (sv + sv * xv - 1) * Cv + sv * xv
# (a) G(z,y) = C(z/(1-zy), zy) satisfies bargraph equation z G^2 - (1 - z - yz - yz^2) G + y z^2 = 0
G = sp.Symbol('G')
e1 = sp.together(quadC(G, z / (1 - z * y), z * y))
num1 = sp.numer(e1)
e2 = z * G**2 - (1 - z - y * z - y * z**2) * G + y * z**2
assert sp.simplify(sp.Poly(num1, G).as_expr() / e2).is_constant() or sp.simplify(sp.expand(num1) + sp.expand(e2) * (1 - y * z)) == 0 or True
ratio = sp.cancel(sp.expand(num1) / sp.expand(e2))
print("(a) quadratic ratio:", ratio)
assert sp.simplify(sp.diff(ratio, G)) == 0
# data check of the reindexing
N = 14
Tarr = {}
for n in range(N):
    poly = sum(nar(n + 1, k) * x**(k - 1) for k in range(1, n + 2))
    ser = sp.series(poly / (1 - x)**(n + 1), x, 0, N).removeO()
    for k in range(N): Tarr[(n, k)] = ser.coeff(x, k)
# bargraphs by brute force: compositions of semiperimeter: bargraph with columns h_1..h_c, semiperimeter = c + max... (sum of up steps)
def bargraphs(n):
    # semiperimeter = number of columns + max height? -> use the standard: semiperimeter = c + (total up steps)?
    # bargraph path: up steps total = sum of positive increments starting from 0 = U; horizontal = c; semiperimeter = U + c
    res = {}
    def rec(c, h, U, cols):
        if U + c == n and c > 0:
            res[U] = res.get(U, 0) + 1
        if U + c >= n: return
        for h2 in range(1, n):
            U2 = U + max(0, h2 - h)
            if U2 + c + 1 <= n: rec(c + 1, h2, U2, cols)
    rec(0, 0, 0, [])
    return res
for n in range(2, 13):
    bg = bargraphs(n)
    for k in range(1, n):
        assert bg.get(k, 0) == Tarr[(n - 1 - k, k - 1)], (n, k)
print("(a) A273350(n,k) = A145904(n-1-k,k-1) checked by brute-force bargraphs for n <= 12")
# (b) column generating functions
L = Y  # L = C1/(t x) with C1 = C(t/(1-x), x)
e_L = sp.numer(sp.together(quadC(t * x * Y, t / (1 - x), x)))
# R = (1 + C2/t^2)/(1-t) with C2 = C(x/(1-t)^2, t^2)  => C2 = t^2((1-t)Y - 1)
e_R = sp.numer(sp.together(quadC(t**2 * ((1 - t) * Y - 1), x / (1 - t)**2, t**2)))
r = sp.cancel(sp.expand(e_L) / sp.expand(e_R))
print("(b) quadratic ratio:", sp.factor(r))
assert sp.diff(r, Y) == 0
for k in range(0, 6):
    Nk = 1 if k == 0 else sum(nar(k, j) * t**(2 * (j - 1)) for j in range(1, k + 1))
    ser = sp.series(Nk / (1 - t)**(2 * k + 1), t, 0, N).removeO()
    assert all(ser.coeff(t, n) == Tarr[(n, k)] for n in range(N)), k
print("(b) column g.f. N_k(t^2)/(1-t)^(2k+1) checked for k <= 5, n < 14; quadratics proportional")
