# A256037: idempotents in an R-class of rank k of the Brauer monoid B_n; claim T(n,k)=(n+k-1)!!/(2k-1)!! (n+k even).
from itertools import permutations
from math import comb, factorial
def dfact(m): return 1 if m <= 0 else m*dfact(m-2)
closed = lambda n, k: dfact(n+k-1)//dfact(2*k-1) if (n+k) % 2 == 0 else 0
data = [1,0,1,1,0,1,0,3,0,1,3,0,5,0,1,0,15,0,7,0,1,15,0,35,0,9,0,1,0,105,0,63,0,11,0,1,105,0,315,0,99,0,13,0,1,0,945,0,693,0,143,0,15,0,1,945,0,3465,0,1287,0,195,0,17,0,1]
flat = [closed(n, k) for n in range(0, 11) for k in range(n+1)]
ok = flat == data
# recursion of Dolinka-East et al. (Thm 30): a(n,n)=1, a(n,0)=(n-1)!!, a(n,r)=a(n-1,r-1)+(n-r)a(n-2,r)
ok &= all(closed(n, r) == closed(n-1, r-1) + (n-r)*closed(n-2, r) for n in range(2, 40) for r in range(1, n-1) if (n+r) % 2 == 0)
# path-decomposition sum: sum_j C(m,j) j! C(j+k-1,k-1) 2^j (2(m-j)-1)!!, m=(n-k)/2
def pathsum(n, k):
    m = (n-k)//2
    return sum(comb(m, j)*factorial(j)*(comb(j+k-1, k-1) if k else (1 if j == 0 else 0))*2**j*dfact(2*(m-j)-1) for j in range(m+1))
ok &= all(pathsum(n, k) == closed(n, k) for n in range(0, 30) for k in range(n+1) if (n+k) % 2 == 0)
# brute force in B_n: diagrams = perfect matchings on top {0..n-1} u bottom {n..2n-1}
def matchings(pts):
    if not pts: yield []; return
    a = pts[0]
    for i in range(1, len(pts)):
        for rest in matchings(pts[1:i] + pts[i+1:]): yield [(a, pts[i])] + rest
def compose(d1, d2, n):  # d1 then d2: glue bottom of d1 (n..2n-1) to top of d2 (0..n-1)
    # vertices: top of d1 -> ('a',i), middle -> ('m',i), bottom of d2 -> ('b',i)
    adj = {}
    def link(u, v): adj.setdefault(u, []).append(v); adj.setdefault(v, []).append(u)
    for (u, v) in d1:
        link(('a', u) if u < n else ('m', u-n), ('a', v) if v < n else ('m', v-n))
    for (u, v) in d2:
        link(('m', u) if u < n else ('b', u-n), ('m', v) if v < n else ('b', v-n))
    res, seen = set(), set()
    for s in [('a', i) for i in range(n)] + [('b', i) for i in range(n)]:
        if s in seen: continue
        prev, cur = None, s; seen.add(s)
        while True:
            nxt = [w for w in adj[cur] if w != prev] if prev is not None else adj[cur]
            if prev is not None and cur[0] != 'm': break
            w = nxt[0] if len(nxt) == 1 or prev is None else (nxt[0] if nxt[0] != prev else nxt[1])
            prev, cur = cur, w
            if cur[0] != 'm': break
        seen.add(cur)
        f = lambda v: v[1] if v[0] == 'a' else v[1] + n
        res.add(tuple(sorted((f(s), f(cur)))))
    return frozenset(res)
for n in range(1, 7):
    for k in range(n % 2, n+1, 2):
        # R-class: top part fixed = free points 0..k-1, cups (k,k+1),...
        top_cups = [(i, i+1) for i in range(k, n, 2)]
        cnt = 0
        botpts = list(range(n, 2*n))
        from itertools import combinations
        for free in combinations(botpts, k):
            rest = [p for p in botpts if p not in free]
            for caps in matchings(rest):
                for perm in permutations(free):
                    d = frozenset(tuple(sorted(e)) for e in top_cups + caps + [(i, perm[i]) for i in range(k)])
                    if compose(list(d), list(d), n) == d: cnt += 1
        ok &= cnt == closed(n, k)
print('A256037 checks:', ok)
