# A285078: positions a(n) of 1 in A285076 = fixed point of psi^2 (psi: 0->10, 1->010), psi^2: 0->01010, 1->1001010.
# Conjecture: -1 + sqrt(2) < n*r - a(n) < sqrt(2), r = 1 + sqrt(2).  Result: holds for n >= 2; at n = 1 equality n*r - a(n) = sqrt(2).
import sympy as sp
s2 = sp.sqrt(2); r = 1 + s2
s = {'0': '01010', '1': '1001010'}; t = '1'
D = lambda w: sp.Rational(len(w)) / r - w.count(t)
E = {c: sp.radsimp(D(c)) for c in s}
lam = 3 - 2 * s2
for c in s: assert sp.simplify(sum(E[x] for x in s[c]) - lam * E[c]) == 0
def rec(K):
    Mx = [{'0': None, '1': E['1']}]; Mn = [{'0': None, '1': E['1']}]
    for k in range(1, K + 1):
        sc = lam ** (k - 1); nx = {}; nn = {}
        for c in s:
            acc = 0; b = None; w = None
            for x in s[c]:
                if Mx[k - 1][x] is not None:
                    v = sp.radsimp(sp.expand(acc + Mx[k - 1][x])); b = v if b is None or float(v) > float(b) else b
                    u = sp.radsimp(sp.expand(acc + Mn[k - 1][x])); w = u if w is None or float(u) < float(w) else w
                acc = acc + sc * E[x]
            nx[c] = b; nn[c] = w
        Mx.append(nx); Mn.append(nn)
    return Mx, Mn
Mx, Mn = rec(8)
for k in range(1, 9):
    print(k, {c: sp.nsimplify(sp.radsimp(sp.expand(Mx[k][c] - (-(s2 - 1) / r)))) for c in s}, {c: sp.radsimp(Mn[k][c]) for c in s})

# closed forms (k >= 1):  Mx_k(0) = -lam, Mx_k(1) = -lam - lam^k, Mn_k(1) = sqrt2 - 2, Mn_k(0) = sqrt2 - 2 + sqrt2*lam^k
L = sp.symbols('L')   # L = lam^k, 0 < L <= lam
cl = {'Mx0': lambda L: -lam + 0 * L, 'Mx1': lambda L: -lam - L, 'Mn1': lambda L: s2 - 2 + 0 * L, 'Mn0': lambda L: s2 - 2 + s2 * L}
assert all(sp.simplify(Mx[k]['0'] - cl['Mx0'](lam ** k)) == 0 and sp.simplify(Mx[k]['1'] - cl['Mx1'](lam ** k)) == 0
           and sp.simplify(Mn[k]['0'] - cl['Mn0'](lam ** k)) == 0 and sp.simplify(Mn[k]['1'] - cl['Mn1'](lam ** k)) == 0 for k in range(1, 9))
ok = True
for c in s:
    for kind in ('Mx', 'Mn'):
        acc = 0; opts = []
        for x in s[c]:
            opts.append(sp.expand(acc + cl[kind + x](L)))
            acc = acc + L * E[x]                     # level k+1 uses scale lam^k = L
        target = sp.expand(cl[kind + c](L * lam))    # level k+1: lam^(k+1) = L*lam
        pick = [o for o in opts if sp.simplify(o - target) == 0]
        ok &= len(pick) >= 1
        # target is extremal for all L in (0, lam]: linear in L, check both endpoints
        for Lv in (sp.Integer(0), lam):
            vals = [float(o.subs(L, Lv)) for o in opts]; tv = float(target.subs(L, Lv))
            ok &= (tv >= max(vals) - 1e-12) if kind == 'Mx' else (tv <= min(vals) + 1e-12)
print('closed forms verified for k = 1..8 and the induction step holds:', ok)
print('=> over all prefixes: max(n*r - a(n)) = -r*(sqrt2-2) =', sp.radsimp(-r * (s2 - 2)), ' (only n = 1);',
      ' min > -r*(-lam) =', sp.radsimp(r * lam), '(never attained)')
