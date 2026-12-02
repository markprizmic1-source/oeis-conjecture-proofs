# Kimberling's "a(n)/n -> theta" conjectures for positions a(n) of a letter t in the {u->v}-transform y of the
# Thue-Morse word x = A010060 (every occurrence of u in x replaced by v).
#
# 1. In x no two occurrences of u overlap (x is overlap-free and every u used here either has no border or would
#    force an overlap axaxa); the script checks this on a long prefix as a sanity check and the note gives the
#    one-line argument per border.
# 2. The frequency mu_u of occurrences of u in x is exact: it is the u-component of the normalized Perron vector
#    (eigenvalue 2) of the m-block substitution sigma_m of the Thue-Morse morphism 0->01, 1->10 (m = |u|);
#    see Queffelec, Substitution Dynamical Systems, Ch. 5.
# 3. Counting letters in a prefix of x of length N and in its image gives
#       freq_t(y) = (1/2 - mu_u(|u|_t - |v|_t)) / (1 - mu_u(|u| - |v|)),   so   a(n)/n -> 1/freq_t(y).
import re, json, sys
import sympy as sp
sys.path.insert(0, '/home/claude/run/scripts')
from kimberling_batch import seq_txt, data

def tm(n):
    return ''.join(str(bin(i).count('1') % 2) for i in range(n))

def block_freqs(m):
    sig = {'0': '01', '1': '10'}
    x = tm(1 << 14)
    facs = sorted({x[i:i + m] for i in range(len(x) - m)})
    idx = {w: i for i, w in enumerate(facs)}
    M = sp.zeros(len(facs), len(facs))
    for w in facs:
        img = ''.join(sig[c] for c in w)
        for j in range(2):
            M[idx[img[j:j + m]], idx[w]] += 1
    # Perron eigenvalue 2: solve (M - 2I) v = 0, normalize
    ns = (M - 2 * sp.eye(len(facs))).nullspace()
    assert len(ns) == 1
    v = ns[0]; v = v / sum(v)
    assert all(c > 0 for c in v)
    P = M
    for _ in range(12):
        if all(e > 0 for e in P): break
        P = P * M
    prim = all(e > 0 for e in P)
    return {w: v[idx[w]] for w in facs}, prim

def main():
    rows = json.load(open('/home/claude/run/scratch/tm_rows.json'))
    out = {}
    x = tm(1 << 20)
    for a, t, B, u, v, theta in rows:
        y = x.replace(u, v)        # left-to-right non-overlapping; occurrences never overlap in x (checked below)
        occ = [m.start() for m in re.finditer('(?=' + u + ')', x)]
        assert all(occ[i + 1] - occ[i] >= len(u) for i in range(len(occ) - 1)), 'overlap'
        d = data(B)
        off = 0 if [int(c) for c in y[:len(d)]] == d else None
        assert off == 0, (a, 'base mismatch', y[:20], d[:20])
        ad = data(a)
        pos = [i + 1 for i, c in enumerate(y) if c == t][:len(ad)]
        assert pos == ad, (a, 'positions mismatch', pos[:10], ad[:10])
        F, prim = block_freqs(len(u))
        mu = F[u]
        ft = (sp.Rational(1, 2) - mu * (u.count(t) - v.count(t))) / (1 - mu * (len(u) - len(v)))
        lim = sp.nsimplify(1 / ft)
        th = sp.sympify(theta)
        emp = len(y) and (pos and None)
        ypos = [i + 1 for i, c in enumerate(y) if c == t]
        out[a] = dict(t=t, B=B, u=u, v=v, mu=str(mu), limit=str(lim), theta=str(th), prim=prim,
                      status='proved' if sp.simplify(lim - th) == 0 else 'disproved',
                      empirical=float(ypos[-1] / len(ypos)))
        print(a, out[a], flush=True)
    json.dump(out, open('/home/claude/run/scratch/tm_limits.json', 'w'), indent=1)

if __name__ == '__main__':
    main()
