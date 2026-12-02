import sympy as sp
x, y, w = sp.symbols('x y w')
# boundary data: alpha(y) = (1-y)P(y) - 1, beta(x) = (1-x)R(x); A = (alpha(y)+beta(x))/(1-x-y)
P = (1 - 2*y + 2*y**2)/(1 - 3*y + y**2)
R = (1 - x)/(1 - 3*x + x**2)
alpha = sp.together((1 - y)*P - 1)          # in y
beta = sp.together((1 - x)*R)               # in x
t = (1 - w**2)/4                            # w = sqrt(1-4t)
kap = (1 - w)/2                             # kappa = t*C(t), kappa^2 - kappa + t = 0
def coeffs(f, var, N):
    s = sp.series(f, var, 0, N).removeO()
    return [s.coeff(var, c) for c in range(N)]
def DX(f, var, d):
    """sum_i [x^(i+d) y^i] f(x)/(1-x-y) t^i, f a rational function of var (=x), as rational fn of w."""
    fk = sp.together(f.subs(var, kap))
    if d >= 0:
        fc = coeffs(f, var, d + 1)
        low = sum(fc[c]*(1 - kap)**c for c in range(d + 1))
        lowk = sum(fc[c]*kap**c for c in range(d + 1))
        expr = (1 - kap)**(-d)*low + kap**(-d)*(fk - lowk)
    else:
        expr = kap**(-d)*fk
    return sp.simplify(sp.together(expr / w))
def Dd(d):
    """sum_i U(i+d, i) t^i as rational function of w."""
    a_x = alpha.subs(y, x)                   # use symmetry for the alpha(y) part
    return sp.simplify(DX(beta, x, d) + t**(-d)*DX(a_x, x, -d))
def series_in_t(expr, N):
    tt = sp.symbols('tt')
    e = expr.subs(w, sp.sqrt(1 - 4*tt))
    s = sp.series(e, tt, 0, N).removeO()
    return [sp.nsimplify(s.coeff(tt, i)) for i in range(N)]
if __name__ == '__main__':
    from a276472_setup import T
    D0 = Dd(0); print('D0(w) =', sp.factor(D0))
    print(series_in_t(D0, 10)); print([T[(2*i+1, i+1)] for i in range(10)])
