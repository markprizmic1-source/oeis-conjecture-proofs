"""Exact S-fraction / J-fraction coefficients of a power series (Fractions).
f = 1/(1 - a1 x/(1 - a2 x/(1 - ...))) ; returns [a1, a2, ...] as long as defined."""
from fractions import Fraction as Fr

def inv(s, n):
    r = [Fr(0)] * n; r[0] = 1 / Fr(s[0])
    for k in range(1, n):
        r[k] = -sum(s[j] * r[k - j] for j in range(1, min(k, len(s) - 1) + 1)) / s[0]
    return r

def sfrac(c, nmax=None):
    f = [Fr(x) for x in c]
    if f[0] != 1:
        f = [x / f[0] for x in f]
    out = []
    while len(f) > 1 and (nmax is None or len(out) < nmax):
        n = len(f)
        g = inv(f, n)              # 1/f = 1 - a x f1
        h = [-x for x in g[1:]]    # a f1 = (1 - 1/f)/x
        if h[0] == 0:
            break
        a = h[0]; out.append(a)
        f = [x / a for x in h]
    return out

def jfrac(c, nmax=None):
    """f = 1/(1 - b0 x - l1 x^2/(1 - b1 x - l2 x^2/...)); returns (b list, l list)."""
    f = [Fr(x) for x in c]; f = [x / f[0] for x in f]
    B, L = [], []
    while len(f) > 2 and (nmax is None or len(B) < nmax):
        n = len(f); g = inv(f, n)    # 1/f = 1 - b x - l x^2 f1
        b = -g[1]; B.append(b)
        h = [-x for x in g[2:]]      # l f1
        if len(h) == 0 or h[0] == 0: break
        l = h[0]; L.append(l); f = [x / l for x in h]
    return B, L
