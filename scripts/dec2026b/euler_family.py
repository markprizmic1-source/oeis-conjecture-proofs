"""Peter Bala's Euler-polynomial integrality conjectures (A188514; A255881-A255884).
(1) exp(sum_{n>=1} (4k)^n E(n,h/(4k)) x^n/n) in Z[[x]] for integers h, k != 0.
(2) exp(sum_{n>=1} k^(2n) E(2n,1/k) (-x)^n/n) in Z[[x]] for k != 0; coefficients positive iff k >= 2 (k = 1 gives 1).
Proof: Dold criterion.  Odd p: c_n = int_{Z_p} (h + K y)^n d mu_{-1}(y) (fermionic measure).
p = 2, (1): 2e^{ht}/(e^{Kt}+1) = e^{ht}(1 - tanh(Kt/2)), K/2 = 2k even  =>  c_{2^s m} == h^{2^s m} (mod 2^{s+1}).
p = 2, (2): even part of 2e^{t}/(e^{kt}+1) is e^{t} Phi_{k-2}(e^t)/Phi_k(e^t) (k odd) = Amice transform of a Z_2-measure;
            k even: d_N == 1 (mod 2^{v2(N)}).  Positivity: (-1)^n E(2n,x) > 0 on (0,1)."""
from fractions import Fraction
from math import comb
import sympy as sp
def hurwitz_F(h, K, M):
    # Hurwitz coefficients of 2 e^{ht}/(e^{Kt}+1)
    den = [Fraction(2)] + [Fraction(K) ** m for m in range(1, M + 1)]
    a = [Fraction(0)] * (M + 1)
    for m in range(M + 1):
        a[m] = (Fraction(2 if m == 0 else 0) - sum(comb(m, i) * den[i] * a[m - i] for i in range(1, m + 1))) / den[0]
    return [sum(comb(m, i) * Fraction(h) ** i * a[m - i] for i in range(m + 1)) for m in range(M + 1)]
def exp_coeffs(c, M):
    # B = exp(sum c_n x^n / n):  n b_n = sum_{j=1}^n c_j b_{n-j}
    b = [Fraction(1)] + [Fraction(0)] * M
    for n in range(1, M + 1):
        b[n] = sum(c[j] * b[n - j] for j in range(1, n + 1)) / n
    return b
M = 40
for k in [1, -1, 2, -3, 5]:
    for h in range(-4, 5):
        d = hurwitz_F(h, 4 * k, M)
        c = [None] + d[1:]
        b = exp_coeffs(c, M)
        assert all(x.denominator == 1 for x in b), (h, k)
print("(1) integrality checked for k in {1,-1,2,-3,5}, |h|<=4, to x^%d" % M)
for k in range(-6, 8):
    if k == 0: continue
    d = hurwitz_F(1, k, 2 * M)
    c = [None] + [(-1) ** n * d[2 * n] for n in range(1, M + 1)]
    assert all(x.denominator == 1 for x in c[1:]), k
    b = exp_coeffs(c, M)
    assert all(x.denominator == 1 for x in b), k
    assert c[1] == k - 1
    if k >= 2: assert all(x > 0 for x in b)
    if k <= -1: assert b[1] < 0
    if k % 2:   # Amice transform check: R(1+T) = (1+T) Phi_{k-2}(1+T)/Phi_k(1+T) has integer T-coefficients
        T = sp.symbols('T'); a = 1 + T
        def Phi(m):  # (a^m + 1)/(a + 1) for odd m >= 1 ; m = -1 -> 1/a... handle |k|
            return sp.cancel((a ** m + 1) / (a + 1))
        if k >= 3:
            R = sp.series(a * Phi(k - 2) / Phi(k), T, 0, 25).removeO()
            assert all(sp.Rational(R.coeff(T, j)).q == 1 for j in range(25))
print("(2) integrality for -6<=k<=7, positivity iff k>=2 (c_1 = k-1), Amice integrality for odd k>=3")
