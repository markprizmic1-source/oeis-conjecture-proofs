"""A082582 (rank 2834): Wiseman's conjecture.  Maximal simple graphs on {1..n} with no two weakly nesting
edges  <->  maximal antichains of intervals [a,b] (a<b) under containment  <->  chains (a_1,b_1),...,(a_k,b_k),
increasing in both coordinates, a_1 = 1, b_k = n, each step with Delta a = 1 or Delta b = 1  <->  lattice paths
(0,0)->(n,n) with steps (1,k),(k,1), k>=1, staying weakly on one side of the diagonal.  The kernel method gives
g.f. u0 = (1 + t^2 - sqrt(1-4t+2t^2+t^4))/(2t), the g.f. of A082582."""
from itertools import combinations
import sympy as sp
data = [1,1,1,2,5,13,35,97,275,794,2327,6905,20705,62642,190987,586219]
def nesting(e, f):
    (a, b), (c, d) = e, f
    return (a <= c and d <= b) or (c <= a and b <= d)
def brute(n):
    E = list(combinations(range(1, n + 1), 2)); m = len(E)
    cnt = 0
    # enumerate antichains recursively, then test maximality
    def rec(i, chosen):
        nonlocal cnt
        if i == m:
            if all(any(nesting(E[j], c) for c in chosen) for j in range(m) if E[j] not in chosen):
                cnt += 1
            return
        rec(i + 1, chosen)
        if all(not nesting(E[i], c) for c in chosen):
            rec(i + 1, chosen + [E[i]])
    rec(0, [])
    return cnt
def chains(n):          # characterization: a_1 = 1, b_k = n, steps with Delta a = 1 or Delta b = 1, a < b
    if n <= 1: return 1
    from functools import lru_cache
    @lru_cache(None)
    def f(a, b):          # number of ways to finish from point (a,b)
        tot = 1 if b == n else 0
        for a2 in range(a + 1, n):
            for b2 in range(max(b + 1, a2 + 1), n + 1):
                if a2 == a + 1 or b2 == b + 1: tot += f(a2, b2)
        return tot
    return sum(f(1, b) for b in range(2, n + 1))
def paths(n):           # (0,0)->(n,n), steps (1,k),(k,1), k>=1, staying y <= x
    from functools import lru_cache
    @lru_cache(None)
    def g(x, y):
        if (x, y) == (n, n): return 1
        tot = 0
        for k in range(1, n + 1):
            for (dx, dy) in {(1, k), (k, 1)}:
                X, Y = x + dx, y + dy
                if X <= n and Y <= n and Y <= X: tot += g(X, Y)
        return tot
    return g(0, 0)
for n in range(1, 8):
    assert brute(n) == chains(n) == data[n], n
for n in range(1, 16):
    assert chains(n) == paths(n) == data[n], n
t = sp.symbols('t')
u0 = (1 + t**2 - sp.sqrt(1 - 4*t + 2*t**2 + t**4)) / (2*t)
s = sp.series(u0, t, 0, 16).removeO()
assert [s.coeff(t, n) for n in range(16)] == data
# kernel: K(u) = -t u^2 + (1+t^2) u - 1 vanishes at u0
assert sp.simplify(-t*u0**2 + (1 + t**2)*u0 - 1) == 0
print("A082582: brute force (n<=7) = chain characterization = diagonal paths (n<=15) = g.f. coefficients")
