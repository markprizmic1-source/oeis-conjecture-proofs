# Range of n*r - a(n), a(n) = position of the n-th letter t in the fixed point of a 2-letter (or more) Pisot morphism.
# D(w) = |w|/r - |w|_t is a left eigenvector functional: D(s(w)) = lam*D(w) (lam = the conjugate eigenvalue, |lam| < 1).
# Prefix maxima/minima over prefixes of s^k(c) ending in t follow an exact recursion; tail bound for higher levels.
import mpmath as mp
mp.mp.dps = 60
def discrepancy_range(s, start, t, r, lam, K=300):
    letters = sorted(s)
    Dl = {c: 1 / r - (1 if c == t else 0) for c in letters}
    # check eigen-property on images
    for c in letters:
        assert abs(sum(Dl[x] for x in s[c]) - lam * Dl[c]) < mp.mpf(10) ** -40, c
    Mx = {c: (Dl[c] if c == t else -mp.inf) for c in letters}
    Mn = {c: (Dl[c] if c == t else mp.inf) for c in letters}
    for k in range(1, K + 1):
        sc = lam ** (k - 1); nMx = {}; nMn = {}
        for c in letters:
            acc = mp.mpf(0); b, w = -mp.inf, mp.inf
            for x in s[c]:
                b = max(b, acc + Mx[x]); w = min(w, acc + Mn[x]); acc += sc * Dl[x]
            nMx[c], nMn[c] = b, w
        Mx, Mn = nMx, nMn
    maxlen = max(len(v) for v in s.values())
    tail = (maxlen - 1) * max(abs(v) for v in Dl.values()) * abs(lam) ** K / (1 - abs(lam))
    # values of n*r - a(n) = -r*D
    # a prefix P of s^k(start) (k > K) splits as (levels >= K) + Q with Q a prefix of s^K(c) for SOME letter c,
    # so the rigorous enclosure uses the max/min over all letters c plus the tail
    supD = max(Mx.values()); infD = min(Mn.values())
    lo = -r * (supD + tail); hi = -r * (infD - tail)
    return lo, hi, -r * Mx[start], -r * Mn[start]
def brute(s, start, t, r, N=2_000_000):
    w = start
    while len(w) < N: w = ''.join(s[c] for c in w)
    n = 0; lo = hi = None
    for L, ch in enumerate(w, 1):
        if ch == t:
            n += 1; v = n * float(r) - L
            lo = v if lo is None or v < lo else lo; hi = v if hi is None or v > hi else hi
    return n, lo, hi
if __name__ == '__main__':
    # A285669: positions of 0 in the fixed point of 0->11, 1->1101; conjecture -1 < n r - a(n) < 4, r = (5+sqrt17)/2
    s = {'0': '11', '1': '1101'}
    r = (5 + mp.sqrt(17)) / 2; lam = (3 - mp.sqrt(17)) / 2
    lo, hi, inf_, sup_ = discrepancy_range(s, '1', '0', r, lam)
    print('A285669: inf =', mp.nstr(inf_, 25), ' sup =', mp.nstr(sup_, 25), ' rigorous enclosure: (', mp.nstr(lo, 12), ',', mp.nstr(hi, 12), ')')
    print('   brute:', brute(s, '1', '0', r))

def decorated_range(s, start, deco, t, r, K=300, check_lam=None):
    # y = fixed point of s starting with `start`; sequence = deco(y); a(n) = position of n-th letter t in deco(y)
    letters = sorted(s)
    D = lambda w: len(w) / r - w.count(t)
    E = {c: D(deco[c]) for c in letters}
    # conjugate eigenvalue: E(s(c)) = lam*E(c) for all c
    lam = None
    for c in letters:
        if abs(E[c]) > mp.mpf(10) ** -30:
            lam = sum(E[x] for x in s[c]) / E[c]; break
    for c in letters:
        assert abs(sum(E[x] for x in s[c]) - lam * E[c]) < mp.mpf(10) ** -40, ('not an eigenfunctional', c)
    assert abs(lam) < 1, lam
    g = {}; h = {}
    for c in letters:
        vals = [D(deco[c][:j + 1]) for j in range(len(deco[c])) if deco[c][j] == t]
        g[c] = max(vals) if vals else -mp.inf; h[c] = min(vals) if vals else mp.inf
    Mx, Mn = dict(g), dict(h)
    for k in range(1, K + 1):
        sc = lam ** (k - 1); nMx = {}; nMn = {}
        for c in letters:
            acc = mp.mpf(0); b, w = -mp.inf, mp.inf
            for x in s[c]:
                b = max(b, acc + Mx[x]); w = min(w, acc + Mn[x]); acc += sc * E[x]
            nMx[c], nMn[c] = b, w
        Mx, Mn = nMx, nMn
    maxlen = max(len(v) for v in s.values())
    tail = (maxlen - 1) * max(abs(v) for v in E.values()) * abs(lam) ** K / (1 - abs(lam))
    supD = max(Mx.values()); infD = min(Mn.values())
    return -r * (supD + tail), -r * (infD - tail), -r * Mx[start], -r * Mn[start], lam
def brute_deco(s, start, deco, t, r, N=2_000_000):
    w = start
    while len(w) < N: w = ''.join(s[c] for c in w)
    z = ''.join(deco[c] for c in w)
    n = 0; lo = hi = None
    for L, ch in enumerate(z, 1):
        if ch == t:
            n += 1; v = n * float(r) - L
            lo = v if lo is None or v < lo else lo; hi = v if hi is None or v > hi else hi
    return n, lo, hi, z[:40]
