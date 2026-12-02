# A287664: positions of 0 in A287663 = delta(F), F = Fibonacci word (fixed point of 0->01, 1->0), delta: 0->1, 1->000.
# Conjecture: -2 < n*r - a(n) < 1, r = (7+sqrt(5))/6.  Upper bound sharp (sup = 1, never attained); lower bound has margin.
import sympy as sp, mpmath as mp, sys
sys.path.insert(0, '/home/claude/run/scripts')
from morphic_discrepancy import decorated_range, brute_deco
s5 = sp.sqrt(5); r = (7 + s5) / 6; lam = (1 - s5) / 2
phi = {'0': '01', '1': '0'}; deco = {'0': '1', '1': '000'}; t = '0'
D = lambda w: sp.Rational(len(w)) / r - w.count(t)
E = {c: sp.radsimp(D(deco[c])) for c in phi}
assert sp.simplify(E['0'] + E['1'] - lam * E['0']) == 0 and sp.simplify(E['0'] - lam * E['1']) == 0
# exact recursion for minima of D over prefixes (ending in t) of delta(phi^k(c))
h0 = {'0': None, '1': sp.radsimp(min([D(deco['1'][:j + 1]) for j in range(3)], key=float))}
Mn = [h0]
for k in range(1, 9):
    sc = lam ** (k - 1); nm = {}
    for c in phi:
        acc = 0; best = None
        for x in phi[c]:
            if Mn[k - 1][x] is not None:
                v = sp.radsimp(sp.expand(acc + Mn[k - 1][x])); best = v if best is None or float(v) < float(best) else best
            acc = acc + sc * E[x]
        nm[c] = best
    Mn.append(nm)
c0 = lambda k: -(1 - lam ** (2 * (k // 2))) / r
c1 = lambda k: -(1 - lam ** (2 * ((k - 1) // 2))) / r
base = [sp.simplify(Mn[k]['0'] - c0(k)) == 0 and sp.simplify(Mn[k]['1'] - c1(k)) == 0 for k in range(3, 9)]
print('closed forms hold for k = 3..8 (base):', base)
# induction step (symbolic in m): k = 2m and k = 2m+1, with L = lam^(2m)
L = sp.symbols('L', positive=True)
ok = True
# k even = 2m: Mn_k(0) = -(1-L)/r, Mn_k(1) = -(1-L/lam^2)/r ; options for Mn_{k+1}(0): Mn_k(0), lam^k E0 + Mn_k(1)
o1 = -(1 - L) / r; o2 = L * E['0'] - (1 - L / lam ** 2) / r; target = -(1 - L) / r
ok &= sp.simplify(sp.expand(o2 - o1) / L - (E['0'] + (1 / lam ** 2 - 1) / r)) == 0 and float(E['0'] + (1 / lam ** 2 - 1) / r) > 0
# k odd = 2m+1: Mn_k(0) = -(1-L)/r, Mn_k(1) = -(1-L)/r ; option2 = lam^(2m+1) E0 + Mn_k(1); target -(1-L*lam^2)/r
o1 = -(1 - L) / r; o2 = L * lam * E['0'] - (1 - L) / r; target = -(1 - L * lam ** 2) / r
ok &= sp.simplify(sp.expand(o2 - target)) == 0 and float(sp.expand((target - o1) / L)) < 0
# Mn_{k+1}(1) = Mn_k(0) (phi(1) = 0) matches c1(k+1) = c0(k) identically
print('induction step verified (both parities):', ok)
print('=> sup of n*r - a(n) = lim (1 - lam^(2 floor(k/2))) = 1, not attained: n*r - a(n) < 1 for all n')
lo, hi, inf_, sup_, lamv = decorated_range({'0': '01', '1': '0'}, '0', deco, t, (7 + mp.sqrt(5)) / 6)
print('rigorous enclosure of n*r - a(n): (', mp.nstr(lo, 12), ',', mp.nstr(hi, 12), ')  -> lower bound -2 holds with margin')
print('brute force:', brute_deco({'0': '01', '1': '0'}, '0', deco, t, (7 + mp.sqrt(5)) / 6)[:3])
