# A246455: a(n) = Sum_{k,j} C(n-k,k+j)^2 C(k+j,k)^2 2^j = Sum M(n,k,j)^2 2^j, M = (n-k)!/(k! j! (n-2k-j)!).
# 2-D Laplace + Stirling: a(n) ~ d^n/(2 Pi n) * G / sqrt(det(-H)), G = (1-kappa)/(kappa*lambda*mu), mu = 1-2kappa-lambda,
# phi = 2[(1-k)log(1-k) - k log k - l log l - mu log mu] + l log 2, saddle: mu^2 = k(1-k), mu = l/sqrt(2), d = ((1-k)/mu)^2.
# Conjecture (Le Duy Phuc): c = sqrt(d^3 - 5 d^2 + d)/(8 Pi), i.e. G^2/det(-H) = (d^3 - 5d^2 + d)/16.
import sympy as sp, mpmath as mp
from math import comb
mp.mp.dps = 80
k, l = sp.symbols('kappa lambda', positive=True)
mu = 1 - 2*k - l
phi = 2*((1-k)*sp.log(1-k) - k*sp.log(k) - l*sp.log(l) - mu*sp.log(mu)) + l*sp.log(2)
H = sp.hessian(phi, (k, l))
G = (1 - k)/(k*l*mu)
# exact saddle: from phi_l = 0: mu = l/sqrt(2); from phi_k = 0: mu^2 = k(1-k)
sols = sp.solve([sp.Eq(mu, l/sp.sqrt(2)), sp.Eq(mu**2, k*(1 - k))], [k, l], dict=True)
sols = [s for s in sols if all(v.is_real for v in s.values()) and 0 < float(s[k]) < 0.5 and 0 < float(s[l]) < 1
        and 0 < float(mu.subs(s)) < 1]
assert len(sols) == 1, sols
s = sols[0]
assert abs(sp.N(sp.diff(phi, k).subs(s), 60)) < 1e-50 and abs(sp.N(sp.diff(phi, l).subs(s), 60)) < 1e-50
dval = sp.radsimp(((1 - k)/mu)**2).subs(s)
lhs = (G**2/(-H).det()).subs(s)
rhs = (dval**3 - 5*dval**2 + dval)/16
z = sp.symbols('z')
mpoly = sp.minimal_polynomial(sp.nsimplify(0) + sp.radsimp(lhs - rhs), z)
print('saddle:', {kk: sp.nsimplify(v) for kk, v in s.items()})
print('d =', sp.N(dval, 30), '  d^4 - 10d^3 + 19d^2 - 10d + 1 =', sp.simplify(dval**4 - 10*dval**3 + 19*dval**2 - 10*dval + 1))
print('minimal polynomial of G^2/det(-H) - (d^3-5d^2+d)/16:', mpoly, '  (z means the difference is exactly 0)')
negdef = all(ev < 0 for ev in [sp.N(e) for e in H.subs(s).eigenvals()])
print('Hessian negative definite at the saddle:', negdef)
c = sp.N(sp.sqrt(lhs)/(2*sp.pi), 60)
print('c =', c, ' entry: 0.51515814369432019442929480754730417101213524575391074352368')
# grid check that the saddle is the global maximum of phi on the admissible triangle
f = sp.lambdify((k, l), phi, 'mpmath')
best = max(((f(a/400, b/400), a, b) for a in range(1, 200) for b in range(1, 400) if 2*a + b < 400), key=lambda t: t[0])
print('grid max of phi at', (best[1]/400, best[2]/400), ' saddle at', (float(s[k]), float(s[l])))
def a(n): return sum(comb(n-kk, kk+jj)**2*comb(kk+jj, kk)**2*2**jj for kk in range(n//2+1) for jj in range(n-2*kk+1))
for n in (100, 200):
    print(n, mp.nstr(mp.mpf(a(n))*n/(mp.mpf(str(c))*mp.mpf(str(sp.N(dval, 60)))**n), 10))
