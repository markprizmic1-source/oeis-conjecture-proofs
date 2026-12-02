"""Bonus (ranks 1258-1270).  Letter-frequency limits a(n)/n -> c.
Main targets: A285160, A285161, A285163, A285164 (limiting words of sigma: 0->10, 1->0011).
Also re-derived: A285959, A285965, A285971, A285973, A285979, A286054, A286056, A286065, A286338
({w->x}-transforms of the Thue-Morse word via StringReplace); their complements already have
formal proofs in OMA, so these nine are recorded as corollaries, not as new results.
Exact limits come from Perron-Frobenius eigenvectors and are confirmed on long prefixes and the OEIS data."""
from fractions import Fraction as Fr
import sympy as sp

def pf_freq(images, letters):
    """normalized PF eigenvector of a primitive substitution given as dict letter->list."""
    idx = {a:i for i,a in enumerate(letters)}
    n = len(letters)
    M = sp.zeros(n, n)
    for j,a in enumerate(letters):
        for b in images[a]: M[idx[b], j] += 1
    # primitivity: some power strictly positive
    P = M
    for _ in range(4*n):
        if all(x > 0 for x in P): break
        P = P*M
    assert all(x > 0 for x in P), 'not primitive'
    ev = max(M.eigenvals().keys(), key=lambda z: complex(z).real)
    v = (M - ev*sp.eye(n)).nullspace()[0]
    v = v / sum(v)
    return {a: sp.nsimplify(v[idx[a]]) for a in letters}, ev

# (1) sigma: 0->10, 1->0011 (limiting words = fixed points of sigma^2)
sig = {'0':'10', '1':'0011'}
f, ev = pf_freq({a:list(w) for a,w in sig.items()}, ['0','1'])
print('sigma freq', f, 'PF', ev)
assert f['0'] == sp.Rational(1,2) and f['1'] == sp.Rational(1,2)

def sigma_word(start, length):
    w = start
    while len(w) < length:
        w = ''.join(sig[c] for c in w); w = ''.join(sig[c] for c in w)
    return w[:length]

# (2) Thue-Morse factor frequencies via the k-block presentation
mu = {'0':'01','1':'10'}
def tm(length):
    w='0'
    while len(w)<length: w=''.join(mu[c] for c in w)
    return w[:length]
T = tm(1<<22)
def tm_factor_freq(k):
    fac = sorted({T[i:i+k] for i in range(0, 200000)})
    imgs = {}
    for u in fac:
        mu_u = ''.join(mu[c] for c in u)
        imgs[u] = [mu_u[i:i+k] for i in range(2)]   # |mu(u_0)| = 2 windows
        for v in imgs[u]: assert v in fac
    f, ev = pf_freq(imgs, fac)
    assert ev == 2
    return f
FR = {}
for k in range(1,6): FR.update(tm_factor_freq(k))
print({w:FR[w] for w in ['00','01','10','11','010','101','0110','1101']})

def overlap_free_check():
    # TM is overlap-free (Thue 1912); sanity check: no factor axaxa in a long prefix for |x|<=6
    import re
    for p in range(1,8):
        for i in range(0, 300000):
            if T[i:i+p] == T[i+p:i+2*p] and T[i] == T[i+2*p]:
                raise AssertionError('overlap found')
overlap_free_check()

def transform_limit(w, x, c):
    mw = sp.Rational(FR[w]); L = len(w)
    num = sp.Rational(1,2) - mw*w.count(c) + (mw if x == c else 0)
    den = 1 - (L-1)*mw
    return den/num            # limit of a(n)/n for positions of c

import os, re
def oeis_data(a):
    t = open(f'/home/claude/data/oeisdata/seq/{a[:4]}/{a}.seq', encoding='utf-8').read()
    s = ''.join(l[11:].strip() for l in t.splitlines() if l[:2] in ('%S','%T','%U'))
    return [int(z) for z in s.split(',') if z]

cases = [  # A-number, kind, params, conjectured limit
 ('A285160','sigma','0',2), ('A285161','sigma','0',2), ('A285163','sigma','1',2), ('A285164','sigma','1',2),
 ('A285959','tm',('01','0'),4), ('A285965','tm',('11','0'),5), ('A285971','tm',('0110','0'),3),
 ('A285973','tm',('10','1'),4), ('A285979','tm',('00','1'),5), ('A286054','tm',('101','0'),4),
 ('A286056','tm',('010','1'),4), ('A286065','tm',('0110','1'),3), ('A286338','tm',('1101','0'),3)]
for a, kind, par, conj in cases:
    data = oeis_data(a)
    if kind == 'sigma':
        word = sigma_word(par, 1<<20)
    else:
        w, x = par
        word = T.replace(w, x)     # Python str.replace = left-to-right, non-overlapping (= StringReplace)
    # which letter's positions does the data list?
    pos = {c:[i+1 for i,ch in enumerate(word[:5000]) if ch == c] for c in '01'}
    letter = [c for c in '01' if pos[c][:len(data)] == data]
    assert len(letter) == 1, (a, 'data mismatch')
    c = letter[0]
    lim = sp.Rational(2) if kind == 'sigma' else transform_limit(w, x, c)
    P = [i+1 for i,ch in enumerate(word) if ch == c]
    emp = P[-1]/len(P)
    ok = (lim == conj)
    print(a, kind, par, 'positions of', c, 'exact limit', lim, 'conjectured', conj, 'empirical %.6f' % emp, 'OK' if ok else 'MISMATCH')
    assert abs(emp - float(lim)) < 1e-3 and ok
print('all checks passed')
