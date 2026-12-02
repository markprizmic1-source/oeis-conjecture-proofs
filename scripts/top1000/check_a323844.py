# A323844 ("same game" winning strings): T(b,m) = sum_j W(m,j) * b(b-1)...(b-j+1),
# W(m,j) = number of winning strings of length m in restricted-growth form with exactly j symbols.
# Exhaustive computation of W(m,j) for m <= MMAX proves the column polynomials for those m.
import sys
from functools import lru_cache
import sympy as sp

MMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 13

def canon(t):
    mp = {}; out = []
    for x in t:
        if x not in mp: mp[x] = len(mp)
        out.append(mp[x])
    return tuple(out)

@lru_cache(maxsize=None)
def win(t):
    return _win(t)

def _win(t):
    # uncached body; called directly for the length-m top level (all distinct) to keep the cache small
    if not t: return True
    # every symbol must occur at least twice
    cnt = {}
    for x in t: cnt[x] = cnt.get(x, 0) + 1
    if min(cnt.values()) < 2: return False
    n = len(t); i = 0
    while i < n:
        j = i
        while j + 1 < n and t[j + 1] == t[i]: j += 1
        if j > i:
            if win(canon(t[:i] + t[j + 1:])): return True
        i = j + 1
    return False

def rgs(m):
    # restricted growth strings of length m, every block of size >= 2
    a = [0] * m; cnt = [0] * (m + 1)
    def rec(pos, k, singles):
        # singles = number of blocks currently of size 1; need singles <= m - pos
        if singles > m - pos: return
        if pos == m:
            if singles == 0: yield tuple(a)
            return
        for v in range(k + 1):
            if v == k and (singles + 1) > m - pos - 1: continue
            a[pos] = v; cnt[v] += 1
            s2 = singles + (1 if cnt[v] == 1 else (-1 if cnt[v] == 2 else 0))
            yield from rec(pos + 1, k + (v == k), s2)
            cnt[v] -= 1
    yield from rec(0, 0, 0)

b = sp.symbols('b')
def ff(j): return sp.prod([b - i for i in range(j)])
W = {}
for m in range(0, MMAX + 1):
    Wm = {}
    for s in rgs(m):
        if _win(s):
            j = (max(s) + 1) if s else 0
            Wm[j] = Wm.get(j, 0) + 1
    W[m] = Wm
    P = sp.expand(sum(c * ff(j) for j, c in Wm.items()))
    print(f'm={m:2d}  W={dict(sorted(Wm.items()))}  T(b,m) = {P}', flush=True)

kurz = {1: 0, 2: b, 3: b, 4: 2*b**2 - b, 5: 5*b**2 - 4*b, 6: 5*b**3 - 3*b**2 - b,
        7: 21*b**3 - 35*b**2 + 15*b, 8: 14*b**4 - 36*b**2 + 23*b,
        9: 84*b**4 - 204*b**3 + 162*b**2 - 41*b,
        10: 42*b**5 + 60*b**4 - 405*b**3 + 465*b**2 - 161*b,
        11: 330*b**5 - 990*b**4 + 990*b**3 - 341*b**2 + 12*b,
        12: 132*b**6 + 495*b**5 - 3135*b**4 + 5066*b**3 - 3384*b**2 + 827*b,
        13: 1287*b**6 - 4290*b**5 + 4004*b**4 + 585*b**3 - 2392*b**2 + 807*b,
        14: 429*b**7 + 3003*b**6 - 20020*b**5 + 40495*b**4 - 38402*b**3 + 18095*b**2 - 3599*b,
        15: 5005*b**7 - 17017*b**6 + 7098*b**5 + 38500*b**4 - 62455*b**3 + 36495*b**2 - 7625*b,
        16: 1430*b**8 + 16016*b**7 - 113568*b**6 + 266560*b**5 - 308660*b**4 + 197440*b**3 - 73376*b**2 + 14159*b}
for m in range(1, MMAX + 1):
    P = sp.expand(sum(c * ff(j) for j, c in W[m].items()))
    d = sp.expand(P - kurz[m])
    print(f'm={m:2d}: stated formula {"CORRECT" if d == 0 else "WRONG, difference " + str(d)}')
# data check (rows b=2..8, m=0..12 from the entry)
rows = {2: [1, 0, 2, 2, 6, 12, 26, 58, 126, 278, 602, 1300, 2774],
        3: [1, 0, 3, 3, 15, 33, 105, 297, 879, 2631, 7833, 23697, 71385],
        8: [1, 0, 8, 8, 120, 288, 2360, 8632, 55224, 249656, 1443128, 7243552, 40366040]}
for bb, row in rows.items():
    for m in range(0, min(MMAX, 12) + 1):
        val = sum(c * sp.ff(bb, j) for j, c in W[m].items())
        assert val == row[m], (bb, m, val, row[m])
print('table rows b = 2, 3, 8 reproduced for m <=', min(MMAX, 12))
# leading coefficients: Catalan(m/2) for even m, C(m,(m-3)/2) for odd m >= 3
for m in range(2, MMAX + 1):
    top = max(W[m]); lead = W[m][top]
    exp = sp.catalan(m // 2) if m % 2 == 0 else sp.binomial(m, (m - 3) // 2)
    assert top == m // 2 and lead == exp, (m, top, lead, exp)
print('leading coefficient = Catalan(m/2) (m even), C(m,(m-3)/2) (m odd): OK for m <=', MMAX)
