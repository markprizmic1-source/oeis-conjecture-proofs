"""Checks for top1000 batch 2 (exact arithmetic unless noted)."""
from fractions import Fraction as Fr
from math import comb, factorial, prod
import sympy as sp
def ok(n, c): print(('PASS ' if c else 'FAIL ') + n)
# A259557: sum_{j=-n..n} C(2n,n+j)^2 j (H(n+j)-H(n-j)) = C(4n-1,2n)
H = [Fr(0)]
for i in range(1, 200): H.append(H[-1] + Fr(1, i))
ok('A259557 n=1..60', all(sum(comb(2*n, n+j)**2 * j * (H[n+j] - H[n-j]) for j in range(-n, n+1)) == comb(4*n-1, 2*n) for n in range(1, 61)))
# A376628: G = sum_k q^{k(k+1)}/(q;q^2)_k ; (1+q nu(-q))/(1+q) ; 1+sum_k q^{k+2} prod_{j=1..k}(1+q^{2j+1})
q = sp.symbols('q'); N = 60
def ser(e): return sp.Poly(sp.series(e, q, 0, N).removeO(), q).all_coeffs()[::-1]
from sympy import Rational
def trunc_poly_mul(a, b):
    r = [0]*N
    for i, x in enumerate(a):
        if x == 0: continue
        for j, y in enumerate(b[:N-i]): r[i+j] += x*y
    return r
def inv_series(a):
    r = [Fr(0)]*N; r[0] = Fr(1)/a[0]
    for n in range(1, N): r[n] = -sum(a[i]*r[n-i] for i in range(1, n+1))/a[0]
    return r
def poch_q2_inv(k):  # 1/(q;q^2)_k
    r = [Fr(1)] + [Fr(0)]*(N-1)
    for j in range(k):
        d = [Fr(0)]*N; d[0] = 1
        if 2*j+1 < N: d[2*j+1] = -1
        r = trunc_poly_mul(r, inv_series(d))
    return r
G = [Fr(0)]*N; NU = [Fr(0)]*N; R = [Fr(0)]*N; R[0] = 1
for k in range(0, 9):
    e = k*(k+1)
    if e < N:
        t = poch_q2_inv(k)
        for i in range(N-e): G[i+e] += t[i]
    e2 = k*(k+1)  # nu(-q) = sum q^{k(k+1)}/(q;q^2)_{k+1}
    if e2 < N:
        t = poch_q2_inv(k+1)
        for i in range(N-e2): NU[i+e2] += t[i]
for k in range(0, N):
    p = [Fr(0)]*N; p[0] = 1
    for j in range(1, k+1):
        f = [Fr(0)]*N; f[0] = 1
        if 2*j+1 < N: f[2*j+1] = 1
        p = trunc_poly_mul(p, f)
    if k+2 < N:
        for i in range(N-k-2): R[i+k+2] += p[i]
lhs2 = inv_series([Fr(1), Fr(1)] + [Fr(0)]*(N-2))
qnu = [Fr(1)] + [NU[i-1] if i >= 1 else 0 for i in range(1, N)]
mid = trunc_poly_mul(qnu, lhs2)
ok('A376628 G = (1+q nu(-q))/(1+q) to q^59', G == mid)
ok('A376628 = 1+sum q^(k+2)prod(1+q^(2j+1)) to q^59', G == R)
# A171814: T(n,k)=C(n,k)*C(2(n-k)+1,n-k+1); g.f. (1/(2t))(sqrt((1-xt)/(1-(4+x)t))-1)
x, t = sp.symbols('x t')
g = (sp.sqrt((1 - x*t)/(1 - (4 + x)*t)) - 1)/(2*t)
s = sp.expand(sp.series(g, t, 0, 9).removeO())
ok('A171814 g.f. rows 0..8', all(sp.expand(s.coeff(t, n) - sum(comb(n, k)*comb(2*(n-k)+1, n-k+1)*x**k for k in range(n+1))) == 0 for n in range(9)))
# A163945: T(n,k)=(-1)^(n-k)C(n,k)(2k+1)!/k!^2 ; g.f. sqrt(1+t)/(1+(1-4x)t)^(3/2)
g = sp.sqrt(1 + t)/(1 + (1 - 4*x)*t)**sp.Rational(3, 2)
s = sp.expand(sp.series(g, t, 0, 9).removeO())
ok('A163945 g.f. rows 0..8', all(sp.expand(s.coeff(t, n) - sum((-1)**(n-k)*comb(n, k)*factorial(2*k+1)//factorial(k)**2*x**k for k in range(n+1))) == 0 for n in range(9)))
# A320591: prod_{k>=1}(1+y^k) = (1/2) sum_n y^{n(n-1)/2}/(y;y)_n, y = x/(1+x); exact series to x^29
M = 30
def smul(a, b):
    r = [Fr(0)]*M
    for i, u in enumerate(a):
        if u:
            for j in range(M-i): r[i+j] += u*b[j]
    return r
def sinv(a):
    r = [Fr(0)]*M; r[0] = 1/Fr(a[0])
    for n in range(1, M): r[n] = -sum(a[i]*r[n-i] for i in range(1, n+1))/a[0]
    return r
one = [Fr(1)] + [Fr(0)]*(M-1)
Y = smul([Fr(0), Fr(1)] + [Fr(0)]*(M-2), sinv([Fr(1), Fr(1)] + [Fr(0)]*(M-2)))   # y = x/(1+x)
Yp = [one]
for k in range(1, M+1): Yp.append(smul(Yp[-1], Y))
lhs = one
for k in range(1, M): lhs = smul(lhs, [one[i] + Yp[k][i] for i in range(M)])
rhs = [Fr(0)]*M; poch = one
for n in range(0, 12):
    if n > 0: poch = smul(poch, [one[i] - Yp[n][i] for i in range(M)])
    e = n*(n-1)//2
    if e < M:
        term = smul(Yp[e], sinv(poch))
        rhs = [rhs[i] + term[i]/2 for i in range(M)]
# original form: (1/2) sum x^{n(n-1)/2}(1+x)^n / prod_{k=1..n}((1+x)^k - x^k)
def binom_series(k):  # (1+x)^k truncated
    return [Fr(comb(k, i)) if i <= k else Fr(0) for i in range(M)]
orig = [Fr(0)]*M
for n in range(0, 12):
    den = one
    for k in range(1, n+1):
        b = binom_series(k); b[k] -= 1 if k < M else 0
        den = smul(den, b)
    num = binom_series(n); e = n*(n-1)//2
    if e < M:
        term = smul(num, sinv(den)); term = [Fr(0)]*e + term[:M-e]
        orig = [orig[i] + term[i]/2 for i in range(M)]
ok('A320591 Euler form = product, to x^29', lhs == rhs)
ok('A320591 Bala form = product, to x^29', lhs == orig)
# A325173: values n^2(n^2+2)^2 and e.g.f.
vals = sorted({m + (m+1)**2 + (m+2)**3 for m in range(0, 5000) if sp.sqrt(m + (m+1)**2 + (m+2)**3).is_integer})[:30]
ok('A325173 first 30 squares = n^2(n^2+2)^2', vals == [n*n*(n*n+2)**2 for n in range(1, 31)])
eg = sp.series(sp.exp(x)*x*(9 + 63*x + 114*x**2 + 69*x**3 + 15*x**4 + x**5), x, 0, 20).removeO()
ok('A325173 e.g.f.', all(eg.coeff(x, n)*factorial(n) == n*n*(n*n+2)**2 for n in range(1, 20)))
# A062747 recurrence from a(n)=2*sum_j (-1)^j C3(n-j) 4^(n-j) - (-1)^n
C3 = lambda m: comb(3*m, m)//(2*m+1)
a = [2*sum((-1)**j*C3(n-j)*4**(n-j) for j in range(n+1)) - (-1)**n for n in range(80)]
ok('A062747 data', a[:6] == [1, 7, 89, 1447, 26713, 532391])
ok('A062747 recurrence n=2..79', all(n*(2*n+1)*a[n] == (4*n-3)*(13*n-4)*a[n-1] + 6*(3*n-1)*(3*n-2)*a[n-2] for n in range(2, 80)))
# A203246: e2 of first n terms of 1,1,2,2,3,3,...; o.g.f. x^2(1+3x+x^2+x^3)/((1-x^2)^3(1-x)^2)
b = [(i+1)//2 for i in range(1, 200)]
e2 = [0]
for n in range(1, 150):
    s1 = sum(b[:n]); s2 = sum(v*v for v in b[:n]); e2.append((s1*s1 - s2)//2)
gs = sp.series(x**2*(1+3*x+x**2+x**3)/((1-x**2)**3*(1-x)**2), x, 0, 60).removeO()
ok('A203246 o.g.f. to x^59 (quasi-polynomial, period 2, degree<=4)', all(gs.coeff(x, n) == e2[n] for n in range(60)))
# A204021: det(M_n - x I), M_n=min(2i-1,2j-1)
def qn(n):
    Mx = sp.Matrix(n, n, lambda i, j: min(2*i+1, 2*j+1)) - x*sp.eye(n)
    return sp.expand(Mx.det())
Q = [sp.Integer(1)] + [qn(n) for n in range(1, 9)]
ok('A204021 q_n = 2(1-x)q_{n-1} - x^2 q_{n-2}, n=2..8', all(sp.expand(Q[n] - 2*(1-x)*Q[n-1] + x**2*Q[n-2]) == 0 for n in range(2, 9)))
ok('A204021 reversed poly = (-1)^n T_n(1-x)', all(sp.expand(x**n*Q[n].subs(x, 1/x) - (-1)**n*sp.chebyshevt(n, 1-x)) == 0 for n in range(1, 9)))
ok('A204021 Bala explicit T(n,k), k<n', all(sp.expand(Q[n]).coeff(x, k) == (-1)**k*Fr(n, n-k)*2**(n-k-1)*comb(2*n-k-1, k) for n in range(1, 9) for k in range(n)))
