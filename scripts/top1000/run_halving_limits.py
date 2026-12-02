# Kimberling's "a(n)/n -> theta" conjectures for positions a(n) of a letter t in the {00->0, 11->1}-transform y of
# a c-limiting word w of a binary morphism (w = fixed point of s^2).  The transform (left-to-right, non-overlapping)
# replaces each maximal run c^k by c^ceil(k/2).
# Exact frequencies of factors of length m in w: normalized Perron vector of the m-block substitution of s^2
# (Queffelec, Substitution Dynamical Systems, Sec. 5.4; valid for non-uniform primitive substitutions).
# With rho_c(k) = frequency of the factor c' c^k c' (maximal run of c of length k), counting gives
#     freq_t(y) = sum_k rho_t(k)*ceil(k/2) / (1 - sum_{c,k} rho_c(k)*floor(k/2)),   a(n)/n -> 1/freq_t(y).
import json, sys
import sympy as sp
sys.path.insert(0, '/home/claude/run/scripts')
from kimberling_batch import base_word, data, word

ROWS = [('A285516', '0', 'A285515', 'A285501', '(3+sqrt(5))/2'), ('A285517', '1', 'A285515', 'A285501', '(1+sqrt(5))/2'),
        ('A285590', '0', 'A285589', 'A285565', '1+sqrt(5/4)'), ('A285591', '1', 'A285589', 'A285565', '1+sqrt(4/5)'),
        ('A285593', '0', 'A285592', 'A285568', '1+sqrt(5/4)'), ('A285594', '1', 'A285592', 'A285568', '1+sqrt(4/5)')]

def factors_closure(s, start, m):
    w = word(s, start, {'0': '0', '1': '1'}, 1 << 16)
    F = {w[i:i + m] for i in range(len(w) - m)}
    while True:   # close under the m-block substitution
        new = set()
        for f in F:
            img = ''.join(s[c] for c in f)
            for j in range(len(s[f[0]])): new.add(img[j:j + m])
        if new <= F: return sorted(F)
        F |= new

def block_freqs(s, start, m):
    F = factors_closure(s, start, m); idx = {f: i for i, f in enumerate(F)}
    M = sp.zeros(len(F), len(F))
    for f in F:
        img = ''.join(s[c] for c in f)
        for j in range(len(s[f[0]])): M[idx[img[j:j + m]], idx[f]] += 1
    letters = sorted(s); A = sp.Matrix([[s[c].count(x) for c in letters] for x in letters])
    lam = max(A.eigenvals(), key=lambda e: float(sp.re(sp.N(e))))
    ns = (M - lam * sp.eye(len(F))).nullspace()
    assert len(ns) == 1
    v = ns[0]; v = v / sum(v); v = sp.Matrix([sp.radsimp(e) for e in v])
    assert all(float(e) > 0 for e in v)
    return {f: v[idx[f]] for f in F}

def main():
    out = {}
    for a, t, B, W, theta in ROWS:
        s, start, deco, d = base_word(W)
        w = word(s, start, deco, 1 << 20)
        y = w.replace('00', '0').replace('11', '1') if False else None
        # direct transform (left-to-right non-overlapping, both rules)
        res = []; i = 0
        while i < len(w):
            if i + 1 < len(w) and w[i] == w[i + 1]: res.append(w[i]); i += 2
            else: res.append(w[i]); i += 1
        y = ''.join(res)
        assert [int(c) for c in y[:len(data(B))]] == data(B), (a, 'base mismatch')
        pos = [i + 1 for i, c in enumerate(y) if c == t]
        assert pos[:len(data(a))] == data(a), (a, 'positions mismatch')
        # maximal run lengths that occur
        kmax = {c: max(len(r) for r in w[:200000].replace('0' if c == '1' else '1', ' ').split()) for c in '01'}
        m = max(kmax.values()) + 2
        F2 = factors_closure(s, start, m - 1)
        for c in '01': assert not any(c * (kmax[c] + 1) in f for f in F2), (a, 'longer run')
        rho = {}
        for c in '01':
            o = '1' if c == '0' else '0'
            for k in range(1, kmax[c] + 1):
                L = k + 2; Fk = block_freqs(s, start, L)
                rho[(c, k)] = Fk.get(o + c * k + o, sp.Integer(0))
        num = sum(rho[(t, k)] * ((k + 1) // 2) for k in range(1, kmax[t] + 1))
        den = 1 - sum(rho[(c, k)] * (k // 2) for c in '01' for k in range(1, kmax[c] + 1))
        lim = sp.radsimp(den / num)
        th = sp.sympify(theta)
        ok = sp.simplify(lim - th) == 0
        out[a] = dict(t=t, B=B, W=W, kmax=kmax, rho={f'{c}^{k}': str(sp.radsimp(v)) for (c, k), v in rho.items()},
                      limit=str(sp.nsimplify(lim)), limit_f=float(lim), theta=theta, status='proved' if ok else 'disproved',
                      empirical=pos[-1] / len(pos))
        print(a, out[a], flush=True)
    json.dump(out, open('/home/claude/run/scratch/run_halving.json', 'w'), indent=1)

if __name__ == '__main__':
    main()
