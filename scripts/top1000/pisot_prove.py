"""Computer-assisted proof that a Pisot-type sequence (floor / ceil / round rule) satisfies a given linear recurrence.
b(n) = sum_i c_i theta_i^n ; D(n) = b(n)b(n-2) - b(n-1)^2 = sum_{i<j} c_i c_j (theta_i theta_j)^(n-2) (theta_i - theta_j)^2.
Rule holds at n iff R(n) = D(n)/b(n-2) lies in: floor (-1,0], ceil [0,1), round (-1/2,1/2)."""
import mpmath as mp
mp.mp.dps = 60
def analyse(name, rule, a0, a1, rec, init, Nexact=3000):
    # rec: coefficients r_1..r_d with b(n) = sum r_k b(n-k); init: b(0..d-1)
    d = len(rec)
    # exact check of rule for n < Nexact using integer arithmetic on the recurrence sequence
    b = list(init)
    while len(b) < Nexact: b.append(sum(rec[k]*b[-1-k] for k in range(d)))
    assert b[0] == a0 and b[1] == a1
    def rule_ok(n):
        p, q = b[n-1]**2, b[n-2]
        fl, rem = divmod(p, q)
        if rule == 'floor': return b[n] == fl
        if rule == 'ceil': return b[n] == (fl if rem == 0 else fl + 1)
        if rule == 'round': return b[n] == (p*2 + q)//(2*q)
    bad = [n for n in range(2, Nexact) if not rule_ok(n)]
    # closed form
    poly = [1] + [-r for r in rec]           # x^d - r1 x^{d-1} - ... - rd
    roots = mp.polyroots(poly, maxsteps=500, extraprec=300)
    roots = sorted(roots, key=lambda z: -abs(z))
    V = mp.matrix([[r**k for r in roots] for k in range(d)])
    c = mp.lu_solve(V, mp.matrix([mp.mpf(v) for v in init]))
    th0 = roots[0]; c0 = c[0]
    mods = [abs(r) for r in roots]
    unit = [i for i in range(1, d) if abs(abs(roots[i]) - 1) < mp.mpf(10)**-40]
    small = [i for i in range(1, d) if abs(roots[i]) < 1 - mp.mpf(10)**-40]
    assert len(unit) + len(small) == d - 1, ('root moduli', mods)
    Lstar = sum(c[j]*(th0 - roots[j])**2 for j in unit)
    if abs(mp.im(Lstar)) < mp.mpf(10)**-40: Lstar = mp.re(Lstar)
    # tail bound for n >= N0: |delta1| <= sum_{j small} |c_j||theta_j|^{n-2}|th0-theta_j|^2 + sum_{i<j, i,j>=1} |c_i c_j| |theta_i theta_j|^{n-2}|theta_i-theta_j|^2 / (|c0| th0^{n-2})
    #                         |delta2| <= sum_{j>=1} |c_j/c0| (|theta_j|/th0)^{n-2}
    def bounds(n):
        d1 = sum(abs(c[j])*abs(roots[j])**(n-2)*abs(th0-roots[j])**2 for j in small)
        d1 += sum(abs(c[i]*c[j])*(abs(roots[i])*abs(roots[j]))**(n-2)*abs(roots[i]-roots[j])**2 for i in range(1, d) for j in range(i+1, d))/(abs(c0)*abs(th0)**(n-2))
        d2 = sum(abs(c[j]/c0)*(abs(roots[j])/abs(th0))**(n-2) for j in range(1, d))
        return d1, d2
    N0 = Nexact - 1
    d1, d2 = bounds(N0)   # bounds are decreasing in n for n >= N0 (all ratios < 1 or unit-modulus handled separately)
    lo = (Lstar - d1)/(1 + d2) if Lstar - d1 >= 0 else (Lstar - d1)/(1 - d2)
    hi = (Lstar + d1)/(1 - d2) if Lstar + d1 >= 0 else (Lstar + d1)/(1 + d2)
    inside = {'floor': (lo > -1 and hi < 0) or (lo > -1 and hi <= 0),
              'ceil': (lo > 0 and hi < 1) or (lo >= 0 and hi < 1),
              'round': (lo > -0.5 and hi < 0.5)}[rule]
    print(f"{name}: rule={rule} exact check 2<=n<{Nexact}: {'OK' if not bad else 'FAIL at '+str(bad[:5])}; "
          f"theta0={mp.nstr(th0,15)}; other |roots|={[mp.nstr(m,6) for m in mods[1:]]}; L*={mp.nstr(Lstar,12)}; "
          f"tail at n>={N0}: R in [{mp.nstr(lo,12)}, {mp.nstr(hi,12)}] -> {'PROVED' if (not bad and inside) else 'NOT PROVED'}")
    return (not bad) and inside
if __name__ == '__main__':
    # A020748: T(4,10), floor; conjectured g.f. (-3x^5+2x^4+x^3-x^2-2x+4)/((1-x)(1-2x-x^2-2x^5))
    # denominator (1-x)(1-2x-x^2-2x^5) = 1 -3x +x^2 +x^3 +0x^4 -2x^5 +2x^6  -> b(n)=3b(n-1)-b(n-2)-b(n-3)+0b(n-4)+2b(n-5)-2b(n-6)
    import sympy as sp
    x = sp.symbols('x')
    def rec_from_den(den):
        p = sp.Poly(sp.expand(den), x).all_coeffs()[::-1]
        return [-int(v) for v in p[1:]]
    def init_from_gf(num, den, d):
        s = sp.series(num/den, x, 0, d).removeO(); return [int(s.coeff(x, i)) for i in range(d)]
    den = (1-x)*(1-2*x-x**2-2*x**5); num = -3*x**5+2*x**4+x**3-x**2-2*x+4
    rec = rec_from_den(den); init = init_from_gf(num, den, len(rec))
    analyse('A020748 T(4,10)', 'floor', 4, 10, rec, init)
    # A048582: L(4,9), ceiling; conjectured b(n) = 3b(n-1)-2b(n-2)+b(n-3)+b(n-4)-2b(n-5)+b(n-6)-b(n-7)
    rec = [3, -2, 1, 1, -2, 1, -1]
    # initial terms from the Pisot rule itself
    seq = [4, 9]
    while len(seq) < 7:
        p, q = seq[-1]**2, seq[-2]; seq.append(-(-p//q))
    analyse('A048582 L(4,9)', 'ceil', 4, 9, rec, seq)
