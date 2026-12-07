"""A006432: tree-rooted planar maps with 3 vertices, n faces, no isthmuses.  Claim (Stephan): (n+1) | a(n).
Mullin's bijection: tree-rooted maps <-> shuffles of a tree Dyck word (2 edges) and a co-tree Dyck word (n-1 edges);
a tree edge is an isthmus iff the co-tree letters between its two letters form a Dyck factor.
Inclusion-exclusion gives a(n) = (n+1) * ( 4^n + (n^3-3n^2-10n-12) Cat(n+1)/12 ), and 12 | (n^3-3n^2-10n-12)Cat(n+1)."""
from math import comb
from itertools import combinations_with_replacement
def cat(k): return comb(2 * k, k) // (k + 1)
data = [0, 3, 60, 650, 5352, 37681, 239752, 1421226, 7996160, 43219990, 226309800]
# (1) brute force in the Mullin model
def dyck(m):
    res = []
    def rec(s, h, o):
        if len(s) == 2 * m: res.append(s); return
        if o < m: rec(s + '(', h + 1, o + 1)
        if h > 0: rec(s + ')', h - 1, o)
    rec('', 0, 0); return res
def balanced(p, s, t):
    h = 0
    for c in p[s:t]:
        h += 1 if c == '(' else -1
        if h < 0: return False
    return h == 0
def brute(n):
    tot = 0
    for D in dyck(n - 1):
        for sl in combinations_with_replacement(range(len(D) + 1), 4):
            for E in (((sl[0], sl[3]), (sl[1], sl[2])), ((sl[0], sl[1]), (sl[2], sl[3]))):
                if not any(balanced(D, s, t) for s, t in E): tot += 1
    return tot
assert [brute(n) for n in range(1, 8)] == data[:7]
# (2) inclusion-exclusion sums
def U(m): return sum(cat(k) * cat(m - k) * comb(2 * (m - k) + 3, 3) for k in range(m + 1))
def V(m): return sum(cat(k) * comb(2 * k + 2, 2) * cat(m - k) * (2 * (m - k) + 1) for k in range(m + 1))
def W(m): return sum(sum(cat(j) * cat(k - j) * (2 * (k - j) + 1) for j in range(k + 1)) * cat(m - k) * (2 * (m - k) + 1) for k in range(m + 1))
def X(m): return sum(cat(k1) * cat(k2) * cat(m - k1 - k2) * comb(2 * (m - k1 - k2) + 2, 2) for k1 in range(m + 1) for k2 in range(m + 1 - k1))
def ie(n):
    m = n - 1
    return 2 * cat(m) * comb(2 * m + 4, 4) - V(m) - 3 * U(m) + W(m) + X(m)
def closed(n):
    p = n**3 - 3 * n**2 - 10 * n - 12
    assert (p * cat(n + 1)) % 12 == 0
    return (n + 1) * (4**n + p * cat(n + 1) // 12)
for n in range(1, 80):
    assert ie(n) == closed(n), n
    assert closed(n) % (n + 1) == 0
assert [closed(n) for n in range(1, 12)] == data
print("A006432: Mullin model = data (n<=7), inclusion-exclusion = closed form (n<80), (n+1)|a(n)")
print("a(n)/(n+1):", [closed(n) // (n + 1) for n in range(1, 12)])
