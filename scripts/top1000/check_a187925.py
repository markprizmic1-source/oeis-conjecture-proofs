# A187925: a(n) = [x^n] (1+x+x^2+x^3+x^4)^n ~ c*d^n/sqrt(n).  Le Duy Phuc's conjectured closed form for c.
# Large-powers saddle point (F has nonnegative coefficients, aperiodic): saddle x0 > 0 with x F'(x) = F(x),
# d = F(x0)/x0, and c^2 = F(x0)/(2*Pi*x0^2*F''(x0)).  Checked exactly in Q(x0).
import sympy as sp, mpmath as mp
mp.mp.dps = 120
x, d = sp.symbols('x d')
F = 1 + x + x**2 + x**3 + x**4
sad = sp.expand(x*sp.diff(F, x) - F)                  # 3x^4 + 2x^3 + x^2 - 1
fac = [f for f, _ in sp.factor_list(sad)[1]]
x0 = None
for f in fac:
    for rt in sp.Poly(f, x).nroots(n=50):
        if abs(sp.im(rt)) < 1e-30 and sp.re(rt) > 0:
            m = sp.Poly(f, x); x0 = mp.findroot(sp.lambdify(x, f, 'mpmath'), mp.mpf(str(sp.re(rt))))
dval = F.subs(x, x) / x
alpha = sp.together(F / (2 * x**2 * sp.diff(F, x, 2)))          # = c^2 * Pi
conj = (3834*d**3 - 2413*d**2 - 3975*d + 66075) / 635800        # conjectured c^2 * Pi
num = sp.numer(sp.together(alpha - conj.subs(d, dval)))
rem = sp.rem(sp.Poly(sp.expand(num), x), m)
print('minimal polynomial of x0:', m.as_expr(), '  x0 =', mp.nstr(x0, 20))
print('d =', mp.nstr(sp.lambdify(x, dval, 'mpmath')(x0), 30))
c_true = mp.sqrt(sp.lambdify(x, alpha, 'mpmath')(x0) / mp.pi)
print('c =', mp.nstr(c_true, 40), '  exact identity (remainder 0):', rem.is_zero)
assert rem.is_zero and abs(c_true - mp.mpf('0.3404440985692437948910444085315314358395')) < mp.mpf(10)**-38
# numeric sanity: a(n) sqrt(n) / d^n -> c
def a(n):
    p = sp.Poly(F, x)**n
    return p.coeff_monomial(x**n)
dv = sp.lambdify(x, dval, 'mpmath')(x0)
for n in (200, 400):
    print(n, mp.nstr(mp.mpf(a(n)) * mp.sqrt(n) / dv**n / c_true, 10))
