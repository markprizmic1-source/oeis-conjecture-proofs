# Le Duy Phuc's conjectured closed forms for c in a(n) ~ c d^n n^(-e) for single binomial sums
# a(n) = Sum_k T(n,k), T a product of binomials C(a n + b k + s, c n + e k + t).
# Laplace + Stirling: with factorial factors Gamma(alpha n + beta k + gamma + 1)^eps and A = alpha + beta*kappa,
#   phi(kappa) = Sum eps*A*log(A), saddle: Prod A^(eps*beta) = 1, d = Prod A^(eps*alpha),
#   a(n) ~ d^n * n^(s + 1/2) * g(kappa0) * sqrt(2*Pi/|phi''(kappa0)|),
#   g = (2*Pi)^(Sum eps / 2) * Prod A^(eps*(gamma + 1/2)),  s = Sum eps*(gamma + 1/2).
# The identity for c^2 is checked exactly in Q(kappa0).
import sympy as sp, mpmath as mp
mp.mp.dps = 120
k, d, r = sp.symbols('kappa d r')

def factors(binoms):
    out = []
    for (a, b, s, c, e, t) in binoms:
        out += [(+1, a, b, s), (-1, c, e, t), (-1, a - c, b - e, s - t)]
    return out

def analyse(binoms, conj, n_exp, c_dec, d_dec, name):
    fs = factors(binoms)
    assert sum(eps * al for eps, al, be, ga in fs) == 0 and sum(eps * be for eps, al, be, ga in fs) == 0
    A = [(eps, al + be * k, be, al, ga) for eps, al, be, ga in fs if not (al == 0 and be == 0)]
    s = sum(sp.Rational(2 * ga + 1, 2) * eps for eps, Ak, be, al, ga in A)
    assert s + sp.Rational(1, 2) == -n_exp, (s, n_exp)
    # saddle polynomial
    num = sp.Integer(1); den = sp.Integer(1)
    for eps, Ak, be, al, ga in A:
        p = eps * be
        if p > 0: num *= Ak ** p
        elif p < 0: den *= Ak ** (-p)
    sadd = sp.expand(num - den)
    phi = sum(eps * Ak * sp.log(Ak) for eps, Ak, be, al, ga in A)
    fphi = sp.lambdify(k, phi, 'mpmath')
    # maximizer on the admissible interval (all A > 0): scan the real roots of the saddle polynomial
    best = None
    for f, _ in sp.factor_list(sadd, k)[1]:
        for rt in sp.Poly(f, k).nroots(n=50, maxsteps=200):
            if abs(sp.im(rt)) > 1e-30: continue
            kv = mp.mpf(str(sp.re(rt)))
            if all(sp.lambdify(k, Ak, 'mpmath')(kv) > 0 for eps, Ak, be, al, ga in A):
                v = fphi(kv)
                if best is None or v > best[0]: best = (v, kv, sp.Poly(f, k))
    _, kv, m = best
    kv = mp.findroot(sp.lambdify(k, m.as_expr(), 'mpmath'), kv)
    dexpr = sp.Integer(1)
    for eps, Ak, be, al, ga in A:
        dexpr *= Ak ** (eps * al)
    phi2 = sp.diff(phi, k, 2)
    pre2 = sp.Integer(1)      # Prod A^(eps*(2*gamma+1))  (= g^2 / (2Pi)^(Sum eps))
    for eps, Ak, be, al, ga in A:
        pre2 *= Ak ** (eps * (2 * ga + 1))
    sum_eps = sum(eps for eps, Ak, be, al, ga in A)
    # c^2 = (2Pi)^(sum_eps) * pre2 * 2Pi / |phi''|
    pi_pow = sum_eps + 1
    c2_over = sp.together(pre2 * sp.Integer(2) ** pi_pow / (-phi2))       # c^2 = c2_over * Pi^pi_pow
    c_true = mp.sqrt(sp.lambdify(k, c2_over, 'mpmath')(kv) * mp.pi ** pi_pow)
    d_true = sp.lambdify(k, dexpr, 'mpmath')(kv)
    if isinstance(conj, tuple):          # c = r * Pi^q,  S(r) = 0 (even)
        q, S = conj
        assert 2 * q == pi_pow
        Sp = sp.Poly(S, r)
        St = sum(cf * d ** (mn[0] // 2) for mn, cf in zip(Sp.monoms(), Sp.coeffs()))
        expr = sp.together(St.subs(d, c2_over))
        rem = sp.rem(sp.Poly(sp.numer(expr), k), m)
        r_val = mp.findroot(sp.lambdify(r, S, 'mpmath'), mp.sqrt(sp.lambdify(k, c2_over, 'mpmath')(kv)))
        c_conj = r_val * mp.pi ** q
    else:                                 # c^2 * Pi^(-pi_pow) = rational function of d
        c2_conj = sp.simplify(conj ** 2 / sp.pi ** pi_pow)
        assert not c2_conj.has(sp.pi), c2_conj
        dd = sp.together(dexpr)
        expr = sp.together(c2_over - c2_conj.subs(d, dd))
        rem = sp.rem(sp.Poly(sp.numer(expr), k), m)
        c_conj = sp.lambdify(d, conj, 'mpmath')(d_true)
    print(f'{name}: kappa0 = {mp.nstr(kv, 20)} (deg {m.degree()}), d = {mp.nstr(d_true, 25)}, c = {mp.nstr(c_true, 30)}')
    print(f'   exact identity: {rem.is_zero}; |c_conj - c| < 1e-90: {abs(c_conj - c_true) < mp.mpf(10)**-90}; '
          f'entry d ok: {abs(d_true - mp.mpf(d_dec)) < mp.mpf(10)**-12}; entry c ok: {abs(c_true - mp.mpf(c_dec)) < mp.mpf(10)**-20}; '
          f'phi\'\' < 0: {sp.lambdify(k, phi2, "mpmath")(kv) < 0}')
    return rem.is_zero

def exact_terms_ratio(termfun, N, c, dval, n_exp):
    a = sum(termfun(N, j) for j in range(N + 1))
    return mp.mpf(a) / (c * dval ** N * mp.mpf(N) ** (-n_exp))

if __name__ == '__main__':
    from math import comb
    # A082489: Prod_{j=0..4} C(n + j k, k), a(n) ~ c d^n / n^2
    B5 = [(1, j, 0, 0, 1, 0) for j in range(5)]
    analyse(B5, sp.sqrt((-72*d**4 + 225344*d**3 + 49360*d**2 + 561*d - 193)/sp.pi**4)/100, 2,
            '0.05674890286773483081841276583916042181', '3129.996806129131084', 'A082489')
    # A229049: Prod_{j=0..5} C(n + j k, k), a(n) ~ c d^n / n^(5/2), c = r / Pi^(5/2)
    B6 = [(1, j, 0, 0, 1, 0) for j in range(6)]
    S = 231928233984*r**12 - 43486543872*r**10 - 43694161920*r**8 + 8414167040*r**6 + 1199808000*r**4 + 521166720*r**2 - 141420761
    analyse(B6, (sp.Rational(-5, 2), S), sp.Rational(5, 2), '0.024758197509539176365175770882978221', '46661.9996785484656481246', 'A229049')
    # A075514: C(n,k) C(n+k,k+1)^2 C(n+k,k), a(n) ~ c d^n / n^(3/2)
    BT = [(1, 0, 0, 0, 1, 0), (1, 1, 0, 0, 1, 1), (1, 1, 0, 0, 1, 1), (1, 1, 0, 0, 1, 0)]
    analyse(BT, sp.sqrt((1288*d**3 - 90921*d**2 - 64619*d - 10453)/(421572*sp.pi**3)), sp.Rational(3, 2),
            '0.2216473197208166381284001749414', '71.39297952064022156', 'A075514')
    # numeric sanity at n = 400 for A082489
    f = lambda n, j: comb(n, j)*comb(n+j, j)*comb(n+2*j, j)*comb(n+3*j, j)*comb(n+4*j, j)
    print('A082489 a(400)/(c d^400 / 400^2) =', mp.nstr(exact_terms_ratio(f, 400, mp.mpf('0.05674890286773483081841276583916042181'), mp.mpf('3129.996806129131084'), 2), 8))
