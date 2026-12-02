# Le Duy Phuc's conjectured closed forms (Nov 2026) for the constant c in a(n) ~ c*d^n/n^(3/2)
# (or c*d^n/(sqrt(Pi)*n^(3/2))) for algebraic generating functions A(x) with P(x, A(x)) = 0.
# Exact proof: at the dominant singularity rho = 1/d, (rho, tau) solves P = P_y = 0 and
#   c^2 * Pi = alpha := rho * P_x / (2 * P_yy)  (normalization c*d^n/n^(3/2)),
#   c^2      = alpha                              (normalization c*d^n/(sqrt(Pi) n^(3/2))).
# tau is obtained in Q(rho) from the first subresultant of P, P_y; then the conjectured value is
# compared with alpha in the number field Q(rho) (remainder modulo the minimal polynomial of rho).
import re, sys
import sympy as sp
import mpmath as mp
mp.mp.dps = 120
x, y, d, r = sp.symbols('x y d r')
A = sp.Function('A')

def load(a):
    return open(f'/home/claude/data/oeisdata/seq/{a[:4]}/{a}.seq', encoding='utf-8').read()

def series_coeffs(P, N):
    # coefficients of the power-series root y(x) of P(x,y)=0 with y(0) = y0 (the root used by the entry)
    # obtained by Newton iteration on truncated power series (exact rationals)
    Pp = sp.Poly(P, y)
    y0s = [s for s in sp.solve(P.subs(x, 0), y)]
    return y0s

def check(a, P, conj, norm, d_dec=None, c_dec=None, verbose=True):
    P = sp.expand(P)
    Py = sp.diff(P, y); Px = sp.diff(P, x); Pyy = sp.diff(P, y, 2)
    R = sp.Poly(sp.resultant(P, Py, y), x)
    # numeric rho from the entry's d
    rho_num = 1 / mp.mpf(d_dec)
    m = None
    for fac, _ in sp.factor_list(R.as_expr(), x)[1]:
        fp = sp.Poly(fac, x)
        if fp.degree() == 0: continue
        for root in sp.Poly(fac, x).nroots(n=60):
            tol = 10.0 ** -(min(12, len(d_dec.split('.')[1]) - 1))
            if abs(complex(root) - complex(rho_num)) < tol:
                m = fp; rho_root = root
    assert m is not None, 'rho not found among discriminant roots'
    rho = mp.findroot(lambda t: mp.mpf(1) * sp.lambdify(x, m.as_expr(), 'mpmath')(t), rho_num)
    # tau: double root of P(rho, y)
    sub = sp.subresultants(sp.Poly(P, y), sp.Poly(Py, y))
    S1 = [s for s in sub if sp.Poly(s, y).degree() == 1][-1]
    s1 = sp.Poly(S1, y).coeff_monomial(y); s0 = sp.Poly(S1, y).coeff_monomial(1)
    tau_x = -s0 / s1
    tau = mp.mpf(1) * sp.lambdify(x, tau_x, 'mpmath')(rho)
    fP = sp.lambdify((x, y), P, 'mpmath'); fPy = sp.lambdify((x, y), Py, 'mpmath')
    assert abs(fP(rho, tau)) < mp.mpf(10) ** -100 and abs(fPy(rho, tau)) < mp.mpf(10) ** -100
    alpha_x = sp.together((x * Px / (2 * Pyy)).subs(y, tau_x))
    alpha = mp.mpf(1) * sp.lambdify(x, alpha_x, 'mpmath')(rho)
    c_true = mp.sqrt(alpha / mp.pi) if norm == 'plain' else mp.sqrt(alpha)
    # conjectured value
    if isinstance(conj, tuple):   # conj = (expr_in_r, S(r)) with c = expr(r)
        expr_r, S = conj
        # alpha in terms of r
        a_of_r = sp.simplify((expr_r ** 2) * (sp.pi if norm == 'plain' else 1))
        assert a_of_r == r ** 2, a_of_r
        Sp = sp.Poly(S, r)
        assert all(k[0] % 2 == 0 for k in Sp.monoms()), 'S not even'
        St = sp.Poly(sum(cf * y ** (k[0] // 2) for k, cf in zip(Sp.monoms(), Sp.coeffs())), y)
        num = sp.numer(sp.together(St.as_expr().subs(y, alpha_x)))
        rem = sp.rem(sp.Poly(sp.expand(num), x), m)
        exact = rem.is_zero
        fS = sp.lambdify(r, S, 'mpmath')
        r_val = mp.findroot(fS, mp.sqrt(alpha))
        assert r_val > 0
        c_conj = mp.mpf(1) * sp.lambdify(r, expr_r, 'mpmath')(r_val)
    else:
        expr_d = conj
        val2 = sp.expand(expr_d ** 2 * (sp.pi if norm == 'plain' else 1))
        assert not val2.has(sp.pi), val2
        target_x = sp.together(val2.subs(d, 1 / x))
        num = sp.numer(sp.together(alpha_x - target_x))
        rem = sp.rem(sp.Poly(sp.expand(num), x), m)
        exact = rem.is_zero
        c_conj = mp.mpf(1) * sp.lambdify(d, expr_d, 'mpmath')(1 / rho)
    # dominance: other singular points (roots of the discriminant resultant and of lc_y(P)) vs rho
    lc = sp.Poly(P, y).LC()
    import numpy as np
    cand = []
    for fac in [R.as_expr()] + ([lc] if lc.has(x) else []):
        for g, _ in sp.factor_list(fac, x)[1]:
            gp = sp.Poly(g, x)
            if gp.degree() >= 1:
                cand += [complex(z) for z in np.roots([float(cf) for cf in gp.all_coeffs()])]
    others = [abs(z) for z in cand if abs(z - complex(rho)) > 1e-9 and abs(z) > 1e-12]  # x = 0: principal branch is analytic there
    min_other = min(others) if others else float('inf')
    dom_ok = min_other > float(rho) * (1 + 1e-9)
    ok_num = abs(c_conj - c_true) < mp.mpf(10) ** -90
    ok_dec = (c_dec is None) or abs(c_true - mp.mpf(c_dec)) < mp.mpf(10) ** -(len(c_dec.split('.')[1]) - 2)
    if verbose:
        print(f'{a}: deg(minpoly rho)={m.degree()}  d={mp.nstr(1/rho, 25)}  c={mp.nstr(c_true, 30)}  '
              f'exact identity: {exact}  numeric(90 digits): {ok_num}  entry decimal: {ok_dec}  '
              f'rho={float(rho):.6g}, next singular modulus={min_other:.6g} (dominant: {dom_ok})')
    return exact and ok_num and ok_dec, m, rho, tau, dom_ok

if __name__ == '__main__':
    pass

# ---------- truncated power series with integer coefficients, for numeric asymptotic checks ----------
def ps_mul(a, b, N):
    out = [0] * N
    for i, ai in enumerate(a):
        if ai == 0: continue
        for j in range(min(len(b), N - i)):
            out[i + j] += ai * b[j]
    return out
def ps_inv(a, N):
    assert a[0] == 1
    out = [0] * N; out[0] = 1
    for n in range(1, N):
        s = 0
        for k in range(1, min(n, len(a) - 1) + 1):
            s += a[k] * out[n - k]
        out[n] = -s
    return out
def ps_eval(e, yser, N):
    if e == x: return [0, 1] + [0] * (N - 2)
    if e == y: return yser[:N]
    if e.is_Integer: return [int(e)] + [0] * (N - 1)
    if e.is_Add:
        out = [0] * N
        for t in e.args:
            v = ps_eval(t, yser, N)
            out = [p + q for p, q in zip(out, v)]
        return out
    if e.is_Mul:
        out = [1] + [0] * (N - 1)
        for t in e.args:
            out = ps_mul(out, ps_eval(t, yser, N), N)
        return out
    if e.is_Pow:
        b, k = e.args
        k = int(k)
        base = ps_eval(b, yser, N)
        if k < 0:
            base = ps_inv(base, N); k = -k
        out = [1] + [0] * (N - 1)
        for _ in range(k): out = ps_mul(out, base, N)
        return out
    raise ValueError(e)
def coeffs(Phi, N, y0=1):
    yser = [y0] + [0] * (N - 1)
    for it in range(N + 1):
        new = ps_eval(Phi, yser, N)
        if new == yser: break
        yser = new
    return yser

def asym_check(Phi, rho, c, norm, Ns=(150, 300), y0=1):
    N = max(Ns) + 1
    a = coeffs(sp.expand(Phi) if not Phi.has(sp.Pow) else Phi, N, y0)
    assert all(v > 0 for v in a[1:N]), 'nonpositive coefficient'
    ratios = []
    for n in Ns:
        pred = c * (1 / rho) ** n / mp.mpf(n) ** 1.5 / (1 if norm == 'plain' else mp.sqrt(mp.pi))
        ratios.append(mp.mpf(a[n]) / pred)
    return ratios

def branch_reaches_tau(P, rho, tau, y0=1):
    # follow the power-series branch y(0) = y0 along [0, rho) by Newton continuation; return |y(rho-eps)-tau|
    fP = sp.lambdify((x, y), P, 'mpmath'); fPy = sp.lambdify((x, y), sp.diff(P, y), 'mpmath')
    yv = mp.mpf(y0); steps = 1500
    for k in range(1, steps + 1):
        xv = rho * (1 - (1 - mp.mpf(k) / steps) ** 2) * (1 - mp.mpf(10) ** -8)
        for _ in range(60):
            dy = fP(xv, yv) / fPy(xv, yv)
            yv -= dy
            if abs(dy) < mp.mpf(10) ** -40: break
    return abs(yv - tau)
