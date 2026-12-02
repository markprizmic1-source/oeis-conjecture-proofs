# Second pass over Kimberling's conjectures for positions a(n) of a letter t in a binary morphic word, covering the
# statement forms the first passes did not parse:
#   (a)  L < n*sqrt(k) - a(n) < U                 (exact r = sqrt(k); A284371 omits "- a(n)", a typo)
#   (b)  c*n + d - a(n) in {..}  /  a(n) - c*n + d in {..}   (integer r; non-strict integer bounds)
#   (c)  a(n)/n -> integer                        (Perron frequency, as in kimberling_limits.py)
#   (d)  L < n*r - a(n) < U with r given only as a decimal, for non-Pisot morphisms: false for EVERY real r.
# The discrepancy machinery (exact prefix-extremum recursion + rigorous tail) is analyse()/witness() of kimberling_batch.
import re, json, sys
import mpmath as mp, sympy as sp
sys.path.insert(0, '/home/claude/run/scripts')
from kimberling_batch import base_word, data, seq_txt, word, analyse, witness
from kimberling_limits import perron_freq
mp.mp.dps = 60

ITEMS = {   # a: (form, payload)
    'A285343': ('a', ('-1', '1', 'sqrt(2)')), 'A285360': ('a', ('0', '2', 'sqrt(2)')),
    'A285375': ('a', ('0', '3', 'sqrt(2)')), 'A285276': ('a', ('-2', '1', 'sqrt(2)')),
    'A285374': ('a', ('-4', '1', 'sqrt(2)')), 'A284941': ('a', ('-1', '2', 'sqrt(2)')),
    'A284931': ('a', ('-1', '1', 'sqrt(2)')), 'A284655': ('a', ('-1', '2', 'sqrt(3)')),
    'A284658': ('a', ('-1', '2', 'sqrt(3)')), 'A284507': ('a', ('-2', '4', 'sqrt(3)')),
    'A283965': ('a', ('-1', '2', 'sqrt(3)')), 'A284371': ('a', ('-2', '3', 'sqrt(3)')),
    # (b): bounds on n*r - a(n), non-strict, r integer
    'A285346': ('b', ('-1', '0', '2')),   # 2n+1-a(n) in {0,1}  <=>  -1 <= 2n - a(n) <= 0
    'A284936': ('b', ('-1', '1', '2')),   # a(n)-2n+1 in {0,1,2} <=> -1 <= 2n - a(n) <= 1
    'A284937': ('b', ('0', '2', '2')),    # 2n - a(n) in {0,1,2}
    'A285618': ('c', '2'), 'A285619': ('c', '2'), 'A285531': ('c', '2'), 'A285532': ('c', '2'),
    'A285534': ('c', '2'), 'A285535': ('c', '2'),
    'A285129': ('d', ('-1', '1', '1.3903')), 'A285126': ('d', ('0', '1', '1.3903')),
    'A285127': ('d', ('-3', '0', '3.5621')), 'A285130': ('d', ('-1', '3', '3.5621')),
}

def setup(a):
    N = [l[11:] for l in seq_txt(a).splitlines() if l.startswith('%N')][0]
    m = re.match(r"\s*Positions of (\d)'?s? in (A\d{6})", N); t, B = m.group(1), m.group(2)
    s, start, deco, d = base_word(B)
    assert [int(x) for x in word(s, start, deco, len(d) + 5)[:len(d)]] == d, 'base mismatch'
    ad = data(a)
    pos = [i + 1 for i, ch in enumerate(word(s, start, deco, 4 * max(ad) + 10)) if ch == t]
    assert pos[:len(ad)] == ad, 'data mismatch'
    return t, B, s, start, deco

def main():
    out = {}
    only = sys.argv[1:]
    if only:
        out = json.load(open('/home/claude/run/scratch/kimb_batch2.json'))
    for a, (form, pl) in ITEMS.items():
        if only and a not in only: continue
        t, B, s, start, deco = setup(a)
        prim, f, lpf = perron_freq(s, deco, t)
        if form == 'c':
            ok = prim and sp.simplify(1 / f - sp.Integer(pl)) == 0
            out[a] = dict(form=form, status='proved' if ok else 'disproved', theta=pl, true=str(sp.radsimp(1 / f)), prim=prim)
            print(a, out[a], flush=True); continue
        Ls, Us, rs = pl
        if form == 'd':
            # exact r = 1/f; second eigenvalue of the incidence matrix
            letters = sorted(s); M = sp.Matrix([[s[c].count(x) for c in letters] for x in letters])
            evs = [complex(v) for v in M.eigenvals()]
            r = sp.radsimp(1 / f); rv = mp.mpf(str(sp.N(r, 70)))
            r_mismatch = not (mp.mpf(rs) <= rv < mp.mpf(rs) + mp.mpf('1e-4'))
            w = word(s, start, deco, 3_000_000); posl = [i + 1 for i, ch in enumerate(w) if ch == t]
            Lv, Uv = int(Ls), int(Us)
            # first violation for the exact r, and the first n that violates the bound for every r in [r0, r0+1e-4]
            r0, r1 = mp.mpf(rs), mp.mpf(rs) + mp.mpf('1e-4')
            first = next(n for n, an in enumerate(posl, 1) if not (Lv < n * rv - an < Uv))
            rob = next(n for n, an in enumerate(posl, 1)
                       if (n * r1 - an <= Lv) or (n * r0 - an >= Uv))
            vals = [n * rv - an for n, an in enumerate(posl, 1)]
            out[a] = dict(form=form, status='disproved', r=str(r), eig=[str(e) for e in evs],
                          first=dict(n=first, a_n=posl[first - 1], value=float(first * rv - posl[first - 1])),
                          robust=dict(n=rob, a_n=posl[rob - 1], lo=float(rob * r0 - posl[rob - 1]), hi=float(rob * r1 - posl[rob - 1])),
                          range_upto=[len(posl), float(min(vals)), float(max(vals))], stated_r_mismatch=r_mismatch)
            print(a, out[a], flush=True); continue
        rsym = sp.sympify(rs); Lsym, Usym = sp.Integer(Ls), sp.Integer(Us)
        assert prim
        res = dict(form=form, r=rs, L=Ls, U=Us)
        rtrue = sp.radsimp(1 / f)
        if sp.simplify(rtrue - rsym) != 0:
            # wrong slope: n*r - a(n) drifts linearly; first violation of the stated bounds, then analyse the true slope
            mp.mp.dps = 60
            w = word(s, start, deco, 200_000); posl = [i + 1 for i, ch in enumerate(w) if ch == t]
            rv0 = mp.mpf(str(sp.N(rsym, 70)))
            bad = lambda v: (v < Ls_v or v > Us_v) if form == 'b' else (v <= Ls_v or v >= Us_v)
            Ls_v, Us_v = mp.mpf(Ls), mp.mpf(Us)
            n0 = next(n for n, an in enumerate(posl, 1) if bad(n * rv0 - an))
            res.update(status='disproved', wrong_slope=str(rtrue), witness=dict(n=n0, a_n=posl[n0 - 1], value=float(n0 * rv0 - posl[n0 - 1])))
            rsym = rtrue
        rv = mp.mpf(str(sp.N(rsym, 70)))
        A = analyse(s, start, deco, t, rv)
        lo, hi = A['enc']; res.update(r_used=str(rsym), lam=str(A['lam'])[:12], enc=[float(lo), float(hi)])
        eps = mp.mpf(10) ** -20
        margin_ok = (lo > Lsym - 1 + eps and hi < Usym + 1 - eps) if form == 'b' else (lo > Lsym + eps and hi < Usym - eps)
        if 'wrong_slope' not in res:
            res['status'] = 'proved' if margin_ok else 'sharp?'
        if not margin_ok and abs(A['lam']) > mp.mpf(10) ** -30:
            from kimberling_sharp import prove_case
            R, msg = prove_case(s, start, deco, t, rsym)
            res['sharp_msg'] = msg
            if R is not None and msg == 'ok':
                lam = R['lam']; cands_sup = []; cands_inf = []
                for k in range(0, 3): cands_sup.append(R['Mx'][k][start]); cands_inf.append(R['Mn'][k][start])
                for p in (0, 1):
                    kmin = 3 if 3 % 2 == p else 4
                    A_, B_ = R['forms'][('Mx', start)][p]; C_, D_ = R['forms'][('Mn', start)][p]
                    # sup over k>=kmin of A+B*lam^k: |lam|<1, sign of B*lam^k constant on a parity class
                    sgn = sp.sign(sp.N(B_ * lam ** kmin, 30))
                    cands_sup.append(A_ if sgn <= 0 else sp.radsimp(A_ + B_ * lam ** kmin))
                    sgn2 = sp.sign(sp.N(D_ * lam ** kmin, 30))
                    cands_inf.append(C_ if sgn2 >= 0 else sp.radsimp(C_ + D_ * lam ** kmin))
                supD = max([c for c in cands_sup if c is not None], key=lambda v: float(sp.N(v, 40)))
                infD = min([c for c in cands_inf if c is not None], key=lambda v: float(sp.N(v, 40)))
                lo_x = sp.radsimp(-rsym * supD); hi_x = sp.radsimp(-rsym * infD)
                res.update(exact_range=[str(lo_x), str(hi_x)], exact_range_f=[float(sp.N(lo_x, 30)), float(sp.N(hi_x, 30))])
                if 'wrong_slope' not in res:
                    ge = lambda x, y: bool(sp.N(x - y, 50) >= -mp.mpf(10) ** -45)
                    if ge(lo_x, Lsym) and ge(Usym, hi_x):
                        res['status'] = 'proved (sharp)'
                    else:
                        res['status'] = 'disproved (sharp)'
        out[a] = res
        print(a, res, flush=True)
    json.dump(out, open('/home/claude/run/scratch/kimb_batch2.json', 'w'), indent=1, default=str)

if __name__ == '__main__':
    main()
