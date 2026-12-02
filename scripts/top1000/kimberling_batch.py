# Batch analysis of Kimberling's conjectures  L < n*r - a(n) < U  for positions a(n) of a letter t in a morphic word.
# Base words: fixed points of morphisms, c-limiting words (fixed points of s^2), and {0->X,1->Y}-transforms of the
# Fibonacci word.  For each: exact prefix-extremum recursion (D(w) = |w|/r - |w|_t, a conjugate-eigenvalue
# functional), rigorous enclosure, and for violations an explicit witness (n, a(n)) certified exactly.
import re, json, sys, os
import mpmath as mp, sympy as sp
sys.path.insert(0, '/home/claude/run/scripts')
mp.mp.dps = 60

def seq_txt(a): return open(f'/home/claude/data/oeisdata/seq/{a[:4]}/{a}.seq', encoding='utf-8', errors='ignore').read()
def data(a):
    t = seq_txt(a); s = ''
    for l in t.splitlines():
        if l[:2] in ('%S', '%T', '%U'): s += l[11:].strip()
    return [int(x) for x in s.split(',') if x.strip()]
def base_word(B):
    N = [l[11:] for l in seq_txt(B).splitlines() if l.startswith('%N')][0].replace(' ', '')
    d = data(B); first = str(d[0])
    m = re.search(r'morphism0->(\d+),1->(\d+)', N)
    if 'transformoftheinfiniteFibonacciword' in N:
        m2 = re.search(r'\{0->(\d+),1->(\d+)\}', N)
        return {'0': '01', '1': '0'}, '0', {'0': m2.group(1), '1': m2.group(2)}, d
    if m and N.startswith('Fixedpoint'):
        s = {'0': m.group(1), '1': m.group(2)}
        return s, first, {'0': '0', '1': '1'}, d
    if m and 'limitingword' in N:
        s = {'0': m.group(1), '1': m.group(2)}
        s2 = {c: ''.join(s[x] for x in s[c]) for c in s}
        c0 = re.match(r'(\d)-limiting', N).group(1)
        assert s2[c0][0] == c0
        return s2, c0, {'0': '0', '1': '1'}, d
    return None
def word(s, start, deco, n):
    w = start
    while len(w) < n: w = ''.join(s[c] for c in w)
    return ''.join(deco[c] for c in w)

def analyse(s, start, deco, t, r, K=300):
    D = lambda w: len(w) / r - w.count(t)
    E = {c: D(deco[c]) for c in s}
    lam = None
    for c in s:
        if abs(E[c]) > mp.mpf(10) ** -30: lam = sum(E[x] for x in s[c]) / E[c]; break
    for c in s: assert abs(sum(E[x] for x in s[c]) - lam * E[c]) < mp.mpf(10) ** -40
    assert abs(lam) < 1
    g = {}; h = {}; gj = {}; hj = {}
    for c in s:
        vals = [(D(deco[c][:j + 1]), j) for j in range(len(deco[c])) if deco[c][j] == t]
        g[c] = max(vals)[0] if vals else -mp.inf; h[c] = min(vals)[0] if vals else mp.inf
        gj[c] = max(vals)[1] if vals else None; hj[c] = min(vals)[1] if vals else None
    Mx = [dict(g)]; Mn = [dict(h)]; cx = [None]; cn = [None]
    for k in range(1, K + 1):
        sc = lam ** (k - 1); nx = {}; nn = {}; ccx = {}; ccn = {}
        for c in s:
            acc = mp.mpf(0); b, w = -mp.inf, mp.inf; bj = wj = None
            for j, x in enumerate(s[c]):
                if acc + Mx[k - 1][x] > b: b = acc + Mx[k - 1][x]; bj = j
                if acc + Mn[k - 1][x] < w: w = acc + Mn[k - 1][x]; wj = j
                acc += sc * E[x]
            nx[c], nn[c], ccx[c], ccn[c] = b, w, bj, wj
        Mx.append(nx); Mn.append(nn); cx.append(ccx); cn.append(ccn)
    maxlen = max(len(v) for v in s.values())
    tail = (maxlen - 1) * max(abs(v) for v in E.values()) * abs(lam) ** K / (1 - abs(lam))
    enc = (-r * (max(Mx[K].values()) + tail), -r * (min(Mn[K].values()) - tail))
    return dict(lam=lam, enc=enc, Mx=Mx, Mn=Mn, cx=cx, cn=cn, gj=gj, hj=hj, E=E, D=D)

def witness(s, start, deco, t, A, side, bound_val, r):
    # find the first level k whose start-letter extreme violates the bound; reconstruct (n, a(n))
    Mx, Mn, cx, cn = A['Mx'], A['Mn'], A['cx'], A['cn']
    for k in range(1, len(Mx)):
        if side == 'upper' and -r * Mn[k][start] >= bound_val: tab, ch, base = Mn, cn, A['hj']; break
        if side == 'lower' and -r * Mx[k][start] <= bound_val: tab, ch, base = Mx, cx, A['gj']; break
    else:
        return None
    ln = [{c: len(deco[c]) for c in s}]; tc = [{c: deco[c].count(t) for c in s}]
    for kk in range(1, k + 1):
        ln.append({c: sum(ln[kk - 1][x] for x in s[c]) for c in s}); tc.append({c: sum(tc[kk - 1][x] for x in s[c]) for c in s})
    L = 0; Z = 0; c = start
    for lev in range(k, 0, -1):
        j = ch[lev][c]
        for x in s[c][:j]: L += ln[lev - 1][x]; Z += tc[lev - 1][x]
        c = s[c][j]
    j = base[c]; q = deco[c][:j + 1]
    return k, Z + q.count(t), L + len(q)

if __name__ == '__main__':
    rows = json.load(open('/home/claude/run/scratch/kimb_rows.json'))
    out = []
    for a, rank, t, B, conj, proof, led in rows:
        if not (t and conj and B): continue
        try:
            bw = base_word(B)
            if bw is None: out.append((a, 'skip-base')); continue
            s, start, deco, d = bw
            w = word(s, start, deco, len(d) + 5)
            assert [int(x) for x in w[:len(d)]] == d, 'base mismatch'
            ad = data(a)
            pos = [i + 1 for i, ch in enumerate(word(s, start, deco, 4 * max(ad) + 10)) if ch == t]
            if pos[:len(ad)] != ad:
                if pos[1:len(ad) + 1] == ad or pos[:len(ad)] == ad[1:] + [None]: pass
                out.append((a, 'data-mismatch', pos[:6], ad[:6])); continue
            m = re.match(r'\s*(.*?)\s*<\s*n\*([rs])\s*-\s*a\(n\)\s*<\s*(.*?)(?:\s+for n\s*>=\s*1)?,?\s*where [rs] = (.*)$', conj)
            Ls, var, Us, rs = m.group(1), m.group(2), m.group(3), m.group(4).strip()
            rs = re.sub(r'\(1 \+ sqrt\(3\)\)2', '(1 + sqrt(3))/2', rs)
            rs = re.split(r',\s|\s+the\s|\s*\(A\d', rs)[0].strip().rstrip('.')
            rsym = sp.sympify(rs.replace('^', '**'))
            loc = {var: rsym}
            Lsym = sp.sympify(Ls, locals=loc); Usym = sp.sympify(Us, locals=loc)
            rv = mp.mpf(str(sp.N(rsym, 70)))
            # frequency check: 1/r must be the frequency of t
            # density check: if 1/r is not the frequency of t, n*r - a(n) is unbounded (linear drift)
            wlong = word(s, start, deco, 2_000_000); posl = [i + 1 for i, ch in enumerate(wlong) if ch == t]
            Lv0 = sp.N(Lsym, 30); Uv0 = sp.N(Usym, 30)
            if abs(mp.mpf(posl[-1]) / len(posl) - rv) > mp.mpf(10) ** -4:
                first_bad = next(n for n, an in enumerate(posl, 1) if not (Lv0 < n * rsym.evalf(30) - an < Uv0))
                an = posl[first_bad - 1]; val = first_bad * rsym - an
                res = dict(a=a, B=B, t=t, r=rs, L=str(Lsym), U=str(Usym), status='disproved',
                           note='wrong slope: a(n)/n -> %s, not r' % mp.nstr(mp.mpf(posl[-1]) / len(posl), 12),
                           witness=[dict(n=first_bad, a_n=an, value=float(sp.N(val, 20)))], proofish=proof, rank=rank)
                out.append(res); print(a, 'disproved (wrong slope)', res['note'], res['witness'], flush=True); continue
            A = analyse(s, start, deco, t, rv)
            lo, hi = A['enc']
            Lv = mp.mpf(str(sp.N(Lsym, 70))); Uv = mp.mpf(str(sp.N(Usym, 70)))
            inf_s = -rv * A['Mx'][-1][start]; sup_s = -rv * A['Mn'][-1][start]
            res = dict(a=a, B=B, t=t, r=rs, L=str(Lsym), U=str(Usym), lo=float(lo), hi=float(hi),
                       inf=float(inf_s), sup=float(sup_s), proofish=proof, rank=rank)
            eps = mp.mpf(10) ** -20
            if lo > Lv + eps and hi < Uv - eps:
                res['status'] = 'proved'
            else:
                viol = []
                if sup_s >= Uv - eps: viol.append(('upper', Uv))
                if inf_s <= Lv + eps: viol.append(('lower', Lv))
                res['status'] = 'boundary'
                for side, bv in viol:
                    wv = witness(s, start, deco, t, A, side, bv, rv)
                    if wv:
                        k, n, an = wv
                        val = n * rsym - an
                        exceed = sp.simplify(val - Usym) if side == 'upper' else sp.simplify(Lsym - val)
                        strict = (exceed > 0) == True
                        equal = sp.simplify(exceed) == 0
                        # check position by regenerating if small
                        res.setdefault('witness', []).append(dict(side=side, n=n, a_n=an, value=float(sp.N(val, 20)),
                                                                 violates_strictly=bool(strict), equality=bool(equal)))
                if any(wv['violates_strictly'] for wv in res.get('witness', [])): res['status'] = 'disproved'
                elif any(wv['equality'] for wv in res.get('witness', [])): res['status'] = 'equality-case'
            out.append(res)
            print(a, res['status'], 'enc', (round(res['lo'], 6), round(res['hi'], 6)), 'bounds', (res['L'], res['U']), res.get('witness', ''), 'proofish' if proof else '', flush=True)
        except Exception as e:
            out.append((a, 'error', repr(e)[:120])); print(a, 'ERROR', repr(e)[:150], flush=True)
    json.dump(out, open('/home/claude/run/scratch/kimb_results.json', 'w'), default=str, indent=0)
