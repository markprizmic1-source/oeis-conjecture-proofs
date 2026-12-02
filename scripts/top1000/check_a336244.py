"""A336244 (rank 1352): coefficients T(n,k) of Q_n(m), where A(m,n) = 2^(m-2)/(n-1)! * Q_n(m) counts
subdivisions of the 2-row grid, A(m,n) = U(m-1,n-1), U = A059576 (summatory Pascal triangle).
1. sum U(a,b) x^a y^b = (1-x)(1-y)/(1-2x-2y+2xy): checked against the parallelogram definition and data.
2. Hence Q_n(m) = 2^(n-1) sum_j C(n-1,j) (-1/2)^j prod_{u=-j}^{n-2-j} (m+u)   (n >= 1, m >= 1, (m,n) != (1,1)).
3. Conjectures (a)-(c) follow symbolically from 2^(n-1) sum_j C(n-1,j)(-1/2)^j j^(r falling) = (-1)^r (n-1)^(r falling);
   (d) T(n,n-1) = (n-1)! sum_{k<n} (2^k-1)/k = (n-1)! sum_{k<n} C(n-1,k)/k."""
import sympy as sp
from fractions import Fraction as Fr
from math import comb, factorial

# 1. U from the parallelogram definition vs g.f.
M = 26
# parallelogram: T(n,k) = sum of T(i,j) over {(i,j) = a(1,0)+b(1,1), 0<=a<=n-k, 0<=b<=k} minus (n,k)
T = {}
for n in range(M):
    for k in range(n + 1):
        if n == 0: T[0, 0] = 1; continue
        T[n, k] = sum(T[a + b, b] for a in range(n - k + 1) for b in range(k + 1) if (a + b, b) != (n, k))
x, y = sp.symbols('x y')
G = sp.series(sp.series((1 - x) * (1 - y) / (1 - 2*x - 2*y + 2*x*y), x, 0, M).removeO(), y, 0, M).removeO()
G = sp.Poly(sp.expand(G), x, y)
for n in range(M):
    for k in range(n + 1):
        assert G.coeff_monomial(x**(n - k) * y**k) == T[n, k], (n, k)      # T(n,k) = U(n-k,k)
data = [1,1,1,2,3,2,4,8,8,4,8,20,26,20,8,16,48,76,76,48,16,32,112,208,252,208,112,32,64,256,544,768,768,544,256,64,
        128,576,1376,2208,2568,2208,1376,576,128,256,1280,3392,6080,8016,8016,6080,3392,1280,256]
assert [T[n, k] for n in range(10) for k in range(n + 1)] == data
print("1. g.f. (1-x)(1-y)/(1-2x-2y+2xy) = parallelogram definition of A059576 (n < 26) = data")

# 2. Q_n(m) from the g.f.: [x^(m-1)] 2^(n-2) (1-x)^(n-1) (1-2x)^(-n)
m = sp.symbols('m')
def Qpoly(n):
    if n == 1: return sp.Integer(1)
    return sp.expand(2**(n - 1) * sum(sp.binomial(n - 1, j) * sp.Rational(-1, 2)**j *
                     sp.prod([m + u for u in range(-j, n - 1 - j)]) for j in range(n)))
def A(mm, n): return T[mm - 1 + n - 1, n - 1]        # A(m,n) = U(m-1,n-1) = T(m+n-2, n-1)
for n in range(1, 12):
    Q = Qpoly(n)
    for mm in range(1, M - n + 1):
        if (mm, n) == (1, 1): continue
        assert Fr(2) ** (mm - 2) / factorial(n - 1) * int(Q.subs(m, mm)) == A(mm, n), (mm, n)
tri = [1,1,1,1,5,2,1,12,29,6,1,22,131,206,24,1,35,385,1525,1774,120,1,51,895,6585,19624,18204,720,1,70,1792,21070,
       117019,281260,218868,5040,1,92,3234,55496,492849,2210348,4483436,3036144,40320]
got = [c for n in range(1, 10) for c in sp.Poly(Qpoly(n), m).all_coeffs()]
assert got == tri
print("2. Q_n(m) formula reproduces A(m,n) (n <= 11) and the triangle data")

# 3. symbolic proofs of (a)-(c): T(n,s+1) = sum_r (-1)^r (n-1)^(r falling) * [coeff of j^(r falling) in e_s(-j..n-2-j)]
N, J = sp.symbols('n j')
def powersum(k):  # sum_{u=-j}^{n-2-j} u^k as polynomial in n, j  (Faulhaber via sympy summation)
    u = sp.symbols('u')
    return sp.expand(sp.summation(u**k, (u, -J, N - 2 - J)))
p = {k: powersum(k) for k in range(1, 5)}
e = {0: sp.Integer(1)}
for s in range(1, 4):   # Newton's identities
    e[s] = sp.expand(sum((-1)**(i - 1) * e[s - i] * p[i] for i in range(1, s + 1)) / s)
def to_falling(poly, var, deg):
    """coefficients c_r with poly = sum c_r var^(r falling)"""
    out = {}; P = sp.expand(poly)
    for r in range(deg, -1, -1):
        c = sp.Poly(P, var).coeff_monomial(var**r) if P != 0 else 0
        out[r] = sp.simplify(c)
        P = sp.expand(P - c * sp.ff(var, r))
    assert P == 0
    return out
claims = {2: (N - 1) * (3*N - 4) / 2,
          3: (N - 2) * (N - 1) * (27*N**2 - 97*N + 72) / 24,
          4: (N - 3) * (N - 2) * (N - 1)**2 * (27*N**2 - 156*N + 208) / 48}
for s in (1, 2, 3):
    c = to_falling(e[s], J, 2 * s)
    val = sp.expand(sum((-1)**r * sp.ff(N - 1, r) * c[r] for r in c))
    assert sp.expand(val - claims[s + 1]) == 0, s
    for n in range(s + 1, 10):
        assert sp.Poly(Qpoly(n), m).all_coeffs()[s] == claims[s + 1].subs(N, n)
print("3. (a), (b), (c) proved symbolically (and checked on the data)")
# the falling-factorial identity used above, checked symbolically for r <= 6
z = sp.Rational(-1, 2)
for r in range(7):
    for n in range(1, 14):
        lhs = 2**(n - 1) * sum(comb(n - 1, jj) * z**jj * sp.ff(jj, r) for jj in range(n))
        assert lhs == (-1)**r * sp.ff(n - 1, r)
for n in range(2, 14):
    t = sp.Poly(Qpoly(n), m).all_coeffs()[n - 2]
    assert t == factorial(n - 1) * sum(sp.Rational(2**k - 1, k) for k in range(1, n)) \
             == factorial(n - 1) * sum(sp.Rational(comb(n - 1, k), k) for k in range(1, n))
print("(d) T(n,n-1) = (n-1)! sum (2^k-1)/k = (n-1)! sum C(n-1,k)/k checked for n < 14 (proof in note)")
