# Exact treatment of sharp Kimberling cases: closed forms Mx_k(c), Mn_k(c) = A + B*lam^k (per parity of k),
# guessed from exact values in Q(sqrt(d)) and proved by a symbolic induction step (options are affine in L = lam^k).
import json, re, sys
import sympy as sp
sys.path.insert(0, '/home/claude/run/scripts')
from kimberling_batch import base_word, data, seq_txt

def exact_tables(s, start, deco, t, r, K):
    D = lambda w: sp.Rational(len(w)) * (1 / r) - w.count(t)
    E = {c: sp.radsimp(D(deco[c])) for c in s}
    lam = None
    for c in s:
        if E[c] != 0: lam = sp.radsimp(sum(E[x] for x in s[c]) / E[c]); break
    for c in s: assert sp.simplify(sum(E[x] for x in s[c]) - lam * E[c]) == 0
    g = {}; h = {}
    for c in s:
        vals = [sp.radsimp(D(deco[c][:j + 1])) for j in range(len(deco[c])) if deco[c][j] == t]
        g[c] = max(vals, key=float) if vals else None; h[c] = min(vals, key=float) if vals else None
    Mx = [g]; Mn = [h]
    for k in range(1, K + 1):
        sc = lam ** (k - 1); nx = {}; nn = {}
        for c in s:
            acc = sp.Integer(0); b = w = None
            for x in s[c]:
                if Mx[k - 1][x] is not None:
                    v = sp.radsimp(sp.expand(acc + Mx[k - 1][x])); b = v if b is None or float(v) > float(b) else b
                    u = sp.radsimp(sp.expand(acc + Mn[k - 1][x])); w = u if w is None or float(u) < float(w) else w
                acc = sp.expand(acc + sc * E[x])
            nx[c] = b; nn[c] = w
        Mx.append(nx); Mn.append(nn)
    return E, lam, Mx, Mn

def fit(vals, lam, k0, K):
    # vals[k] for k >= k0: find A_p, B_p with vals[k] = A_p + B_p*lam^k for k = p (mod 2)
    forms = {}
    for p in (0, 1):
        ks = [k for k in range(k0, K + 1) if k % 2 == p]
        if len(ks) < 3: return None
        k1, k2 = ks[0], ks[1]
        if vals[k1] is None: return None
        B = sp.radsimp((vals[k2] - vals[k1]) / (lam ** k2 - lam ** k1)); A = sp.radsimp(vals[k1] - B * lam ** k1)
        if not all(sp.simplify(vals[k] - (A + B * lam ** k)) == 0 for k in ks): return None
        forms[p] = (A, B)
    return forms

def prove_case(s, start, deco, t, r, K=12, k0=3):
    E, lam, Mx, Mn = exact_tables(s, start, deco, t, r, K)
    forms = {}
    for kind, tab in (('Mx', Mx), ('Mn', Mn)):
        for c in s:
            f = fit([tab[k][c] for k in range(K + 1)], lam, k0, K)
            if f is None: return None, 'no closed form for %s(%s)' % (kind, c)
            forms[(kind, c)] = f
    L = sp.symbols('L')
    ok = True
    for p in (0, 1):       # k has parity p; level k+1 has parity 1-p
        for kind in ('Mx', 'Mn'):
            for c in s:
                acc = sp.Integer(0); opts = []
                for x in s[c]:
                    A, B = forms[(kind, x)][p]
                    opts.append(sp.expand(acc + A + B * L)); acc = sp.expand(acc + L * E[x])
                A1, B1 = forms[(kind, c)][1 - p]
                target = sp.expand(A1 + B1 * lam * L)
                if not any(sp.simplify(o - target) == 0 for o in opts): ok = False; continue
                # extremality for L in the range of lam^k (k >= k0, parity p): L between 0 and lam^kmin
                kmin = k0 if k0 % 2 == p else k0 + 1
                for Lv in (sp.Integer(0), lam ** kmin):
                    vals = [o.subs(L, Lv) for o in opts]; tv = target.subs(L, Lv)
                    good = all(sp.simplify(tv - v) >= 0 for v in vals) if kind == 'Mx' else all(sp.simplify(v - tv) >= 0 for v in vals)
                    ok &= bool(good)
    return dict(lam=lam, forms=forms, Mx=Mx, Mn=Mn, E=E), ('ok' if ok else 'induction failed')

if __name__ == '__main__':
    F = json.load(open('/home/claude/run/scratch/kimb_final.json'))
    out = {}
    for rr in F['bnd']:
        a = rr['a']
        try:
            s, start, deco, d = base_word(rr['B'])
            rsym = sp.sympify(rr['r'].replace('^', '**'))
            res, msg = prove_case(s, start, deco, rr['t'], rsym)
            if res is None: print(a, msg); out[a] = msg; continue
            # global extremes: limits of the start-letter closed forms as k -> oo, and whether approached from inside
            A0, B0 = res['forms'][('Mx', start)][0]; A1, B1 = res['forms'][('Mx', start)][1]
            C0, D0 = res['forms'][('Mn', start)][0]; C1, D1 = res['forms'][('Mn', start)][1]
            supD = A0; infD = C0
            assert sp.simplify(A0 - A1) == 0 and sp.simplify(C0 - C1) == 0
            lo = sp.radsimp(-rsym * supD); hi = sp.radsimp(-rsym * infD)
            L_, U_ = sp.sympify(rr['L']), sp.sympify(rr['U'])
            # values at every level stay strictly inside iff the lam^k terms push inward (checked numerically on levels)
            inside_lo = all(float(-rsym * res['Mx'][k][start]) > float(lo) - 1e-30 for k in range(1, 13))
            print(a, msg, ' exact range: [', lo, ',', hi, '] =', (float(lo), float(hi)), ' bounds', (rr['L'], rr['U']))
            out[a] = dict(msg=msg, lo=str(lo), hi=str(hi), L=rr['L'], U=rr['U'])
        except Exception as e:
            print(a, 'ERROR', repr(e)[:150]); out[a] = 'error'
    json.dump(out, open('/home/claude/run/scratch/kimb_sharp.json', 'w'), indent=0, default=str)
