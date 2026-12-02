"""Checks for top1000 batch 6: A094294, A026010, A063019 (Scambler)."""
import sympy as sp
from math import comb
from functools import lru_cache
def ok(n, c): print(('PASS ' if c else 'FAIL ') + n)
# A094294
a = [None, 1]
for n in range(2, 200): a.append(n*a[-1] - n + 2)
ok('A094294 Mathar recurrence n=3..199', all((-n+3)*a[n] + (n*n-2*n-2)*a[n-1] - (n-1)*(n-2)*a[n-2] == 0 for n in range(3, 200)))
# A026010: DP walks from height 2
N = 300
cnt = {2: 1}; A = [1]
for n in range(1, N):
    new = {}
    for h, c in cnt.items():
        for d in (-1, 1):
            if h + d >= 0: new[h+d] = new.get(h+d, 0) + c
    cnt = new; A.append(sum(cnt.values()))
ok('A026010 data', A[:12] == [1,2,4,7,14,25,50,91,182,336,672,1254])
ok('A026010 3-binomial formula', all(A[n] == sum(comb(n, t) for t in range(max(0, -((2-n)//2)), -(-(n+4)//2)) if t <= n) for n in range(N)))
ok('A026010 Mathar recurrence n=4..299', all((n+3)*A[n] - 2*A[n-1] + (-5*n-3)*A[n-2] + 2*A[n-3] + 4*(n-3)*A[n-4] == 0 for n in range(4, N)))
m = sp.symbols('m')
h = lambda k: sp.binomial(2*k, k)*(3*k+1)/(k+1)
expr = sp.combsimp(((m+1)*h(m) - (5*m+1)*h(m-1) + (4*m-6)*h(m-2))/h(m-2))
ok('A026010 symbolic identity (m+1)h(m)-(5m+1)h(m-1)+(4m-6)h(m-2)=0', sp.simplify(expr) == 0)
# A063019: Dyck (n-1)-paths with all ascent lengths = 0,1 mod 4
@lru_cache(None)
def dyck(n, h, asc):
    # number of ways to finish a path with n up-steps remaining... count paths of semilength n by DP over steps
    return 0
def count_paths(n):
    # enumerate by DP on (position, height, current ascent length or None)
    from collections import defaultdict
    st = defaultdict(int); st[(0, 0)] = 1   # (height, current run of U's, last step was U?)
    total = 2*n
    states = {(0, 0, False): 1}
    for step in range(total):
        nxt = defaultdict(int)
        for (ht, run, up), c in states.items():
            # up-step
            if ht + 1 <= total - step - 1:
                nxt[(ht+1, run+1 if up else 1, True)] += c
            # down-step: closes ascent if previous was up
            if ht > 0:
                if up and (run % 4 not in (0, 1)): continue
                nxt[(ht-1, 0, False)] += c
        states = nxt
    return sum(c for (ht, run, up), c in states.items() if ht == 0)
seq = [0, 1, 1, 1, 1, 2, 7, 22, 57, 132, 308, 793, 2223, 6328, 17578, 47804, 130169, 360924]
ok('A063019 Scambler: a(n) = #Dyck(n-1) paths, ascents = 0,1 mod 4 (n=1..17)', all(count_paths(n-1) == seq[n] for n in range(1, 18)))
