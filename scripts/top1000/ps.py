"""Tiny exact power-series helpers (lists of Fractions/ints, truncated to N terms)."""
from fractions import Fraction as Fr
def mul(a, b, N):
    r = [0]*N
    for i, u in enumerate(a[:N]):
        if u:
            for j, v in enumerate(b[:N-i]):
                if v: r[i+j] += u*v
    return r
def inv(a, N):
    r = [Fr(0)]*N; r[0] = Fr(1, 1)/a[0]
    for n in range(1, N):
        s = 0
        for i in range(1, min(n, len(a)-1)+1): s += a[i]*r[n-i]
        r[n] = -s/a[0]
    return r
def ratfun(num, den, N):
    """coefficients of num(x)/den(x); num, den given as coefficient lists (ascending)."""
    num = list(num) + [0]*N; return [int(c) if Fr(c).denominator == 1 else c for c in mul(num, inv(list(den)+[0]*N, N), N)]
def poly_from_factors(*facs):
    r = [1]
    for f in facs:
        out = [0]*(len(r)+len(f)-1)
        for i, u in enumerate(r):
            for j, v in enumerate(f): out[i+j] += u*v
        r = out
    return r
