# Rigorous verification for the A215594 note: CF of A(1/(2m)), A(q) = f(-q,-q^4)/f(q,q^4).
# (1) A's coefficients a_k (exact, k < K) and the bound |a_k| <= 4*2^k (Cauchy at radius 1/2).
# (2) For each prefix (partial quotients as polynomials in m): exact interval check of the complete
#     quotient y for all m up to M0, using exact rationals; (3) for m > M0 a series argument with
#     explicit tail bounds.
import sympy as sp
from fractions import Fraction as Fr
import mpmath as mp
K = 80
def f_series(sign):
    c = [0]*K
    for k in range(-60, 61):
        e = k*(k+1)//2 + 2*k*(k-1)
        if 0 <= e < K: c[e] += sign**(k*k)
    return c
num, den = f_series(-1), f_series(1)
inv = [Fr(0)]*K; inv[0] = Fr(1)
for n in range(1, K): inv[n] = -sum(den[i]*inv[n-i] for i in range(1, n+1))
A = [int(sum(num[i]*inv[n-i] for i in range(n+1))) for n in range(K)]
data = [1,-2,2,-2,0,2,-4,6,-4,0,6,-12,14,-10,0,14,-26,30,-22,0,28,-52,60,-42]
print('A matches data:', A[:24] == data)
# Cauchy bound: A = prod (1-q^{5k+1})(1-q^{5k+4})/((1+q^{5k+1})(1+q^{5k+4})); on |q|=1/2, |A| <= prod (1+r^a)/(1-r^a)
mp.mp.dps = 30
Mb = mp.mpf(1)
for k in range(0, 60):
    for a in (5*k+1, 5*k+4):
        r = mp.mpf(2)**(-a); Mb *= (1+r)/(1-r)
print('max |A| on |q|=1/2 <=', mp.nstr(Mb, 8), '< 4 :', Mb < 4)
print('|a_k| <= 4*2^k for k < K:', all(abs(A[k]) <= 4*2**k for k in range(K)))
m, t = sp.symbols('m t')
def convergents(pre):
    p = [sp.Integer(1), sp.sympify(pre[0])]; q = [sp.Integer(0), sp.Integer(1)]
    for a in pre[1:]:
        p.append(sp.expand(a*p[-1] + p[-2])); q.append(sp.expand(a*q[-1] + q[-2]))
    return p[1:], q[1:]
def ev(poly, mv): return Fr(sp.Rational(sp.sympify(poly).subs(m, mv)))
def Abounds(mv):
    tt = Fr(1, 2*mv); s = sum(A[k]*tt**k for k in range(K)); err = 8*Fr(1, mv)**K
    return s - err, s + err
def analyse(pre, mvals, lo, hi, M0, c0, label):
    n = len(pre) - 1
    P, Q = convergents(pre)
    bad = []
    for mv in mvals:
        if mv > M0: break
        if any(ev(a, mv) < 1 or ev(a, mv).denominator != 1 for a in pre[1:]): bad.append(('pq', mv)); continue
        L, U = Abounds(mv)
        pn, qn, pn1, qn1 = ev(P[n], mv), ev(Q[n], mv), ev(P[n-1], mv), ev(Q[n-1], mv)
        ys = [(pn1 - qn1*x)/(qn*x - pn) for x in (L, U)]
        if not all(lo < y and (hi is None or y < hi) for y in ys): bad.append(mv)
    # series: N = p_{n-1} - q_{n-1} A, D = q_n A - p_n ; E = N - c0 D ; all times t^deg
    deg = int(max(sp.degree(e, m) for e in (P[n], Q[n], P[n-1], Q[n-1])))
    def poly_t(e): return sp.Poly(sp.expand(sp.expand(e.subs(m, 1/(2*t)))*t**deg), t)
    def lin(pp, qq, s):   # s*(pp - qq*A): exact coefficients for k < K, plus sum|coeffs of qq|
        pc = [pp.coeff_monomial(t**k) for k in range(K)]; qc = [qq.coeff_monomial(t**k) for k in range(deg+1)]
        return [s*(pc[k] - sum(qc[i]*A[k-i] for i in range(min(k, deg)+1))) for k in range(K)], sum(abs(x) for x in qc)
    Nc, CN = lin(poly_t(P[n-1]), poly_t(Q[n-1]), 1)
    Dc, CD = lin(poly_t(P[n]), poly_t(Q[n]), -1)
    Ec = [Nc[k] - c0*Dc[k] for k in range(K)]; CE = CN + abs(c0)*CD
    t0 = sp.Rational(1, 2*(M0+1))
    def lead_and_rel(c, C):
        k0 = next(k for k in range(K) if c[k] != 0)
        tail = sum(abs(c[k])*t0**(k-k0) for k in range(k0+1, K)) + 8*C*(2*t0)**K/t0**k0
        return k0, c[k0], tail/abs(c[k0])
    kd, dl, rd = lead_and_rel(Dc, CD); ke, el, re = lead_and_rel(Ec, CE)
    # for t <= t0: y - c0 = E/D = (el/dl) t^(ke-kd) (1+theta1)/(1+theta2), |theta1|<=re, |theta2|<=rd
    ratio = sp.Rational(el, dl)
    print(label)
    print('   exact interval check for m <= %d: %s %s' % (M0, 'ok' if not bad else 'FAIL', bad[:5]))
    print('   y - %s ~ (%s) * t^%d ;  relative tail bounds |theta_E| <= %.2e, |theta_D| <= %.2e' % (c0, ratio, ke-kd, float(re), float(rd)))
    return ratio, ke-kd, re, rd
pre = [0, 1, m-1, 2, 2*m**2-1, 1, 1, m-1, 4*m+2, m-1, 2, 2*m*(m+1), 2*(8*m**3-8*m**2+6*m-3)]
M0 = 300
r = analyse(pre, range(2, 10**6), 1, None, M0, 0, 'Claims 1-3: CF of A(1/(2m)) begins [0;1,m-1,2,2m^2-1,1,1,m-1,4m+2,m-1,2,2m(m+1),2(8m^3-8m^2+6m-3)] (y_13 > 1)')
print('   => for m > %d: y_13 >= (1/4)(1-%.1e)/(1+%.1e) * 2m > 1' % (M0, float(r[2]), float(r[3])))
pe = pre + [m/2, 7, 1, (m-4)/2]
r = analyse(pe, range(6, 10**6, 2), 1, 2, M0, 1, 'Even m >= 6: continues [m/2, 7, 1, (m-4)/2], next quotient 1 (1 < y_17 < 2)')
po = pre + [(m-1)/2, 1, 1, 1]
r = analyse(po, range(5, 10**6, 2), 2, 3, M0, 2, 'Odd m >= 5: continues [(m-1)/2, 1, 1, 1], next quotient 2 (2 < y_17 < 3)')
