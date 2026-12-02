# A256038: R-class idempotent *basis elements* of rank k in the Brauer algebra: alpha*alpha = alpha with no floating loops.
# Claim: count = m! * C(m+k-1, k-1) * 2^m with m=(n-k)/2 (k>=1), and 0 for k=0<n; this gives row 10 = 0,0,1920,0,960,0,168,0,16,0,1.
from itertools import permutations, combinations
from math import comb, factorial
import sys
def matchings(pts):
    if not pts: yield []; return
    a = pts[0]
    for i in range(1, len(pts)):
        for rest in matchings(pts[1:i] + pts[i+1:]): yield [(a, pts[i])] + rest
def square(d, n):
    # compose d with itself: top copy vertices ('a',i)/('m',i), second copy ('m',i)/('b',i)
    adj = {}
    def link(u, v): adj.setdefault(u, []).append(v); adj.setdefault(v, []).append(u)
    for (u, v) in d:
        link(('a', u) if u < n else ('m', u-n), ('a', v) if v < n else ('m', v-n))
        link(('m', u) if u < n else ('b', u-n), ('m', v) if v < n else ('b', v-n))
    res, seen = set(), set()
    f = lambda v: v[1] if v[0] == 'a' else v[1] + n
    for s in [('a', i) for i in range(n)] + [('b', i) for i in range(n)]:
        if s in seen: continue
        seen.add(s); prev, cur = s, adj[s][0]
        while cur[0] == 'm':
            seen.add(cur)
            nb = adj[cur]; nxt = nb[0] if nb[1] == prev else nb[1]
            prev, cur = cur, nxt
        seen.add(cur); res.add(tuple(sorted((f(s), f(cur)))))
    loops = 1 if any(v[0] == 'm' and v not in seen for v in adj) else 0
    return frozenset(res), loops
def count(n, k):
    top_cups = [(i, i+1) for i in range(k, n, 2)]
    botpts = list(range(n, 2*n)); c = 0
    for free in combinations(botpts, k):
        rest = [p for p in botpts if p not in free]
        for caps in matchings(rest):
            for perm in permutations(free):
                d = frozenset(tuple(sorted(e)) for e in top_cups + caps + [(i, perm[i]) for i in range(k)])
                sq, loops = square(list(d), n)
                if sq == d and not loops: c += 1
    return c
formula = lambda n, k: (factorial((n-k)//2)*comb((n-k)//2 + k - 1, k - 1)*2**((n-k)//2) if k >= 1 else (1 if n == 0 else 0)) if (n-k) % 2 == 0 else 0
ok = all(count(n, k) == formula(n, k) for n in range(1, 8) for k in range(n % 2, n+1, 2))
print('formula = brute force for n<=7:', ok)
print('row 10 (formula):', [formula(10, k) for k in range(11)])
print('brute force n=10, k=4,6,8:', [count(10, k) for k in (8, 6, 4)])
