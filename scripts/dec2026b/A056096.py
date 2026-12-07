"""A056096 / A056098: distribution c(N,k) of the first Pruefer entry of noncrossing spanning trees on N points.
Proved here (notes/A056096.md):  bivariate g.f.  C(x,y) = y[T T(xy)(1-yT) + T^3]/(1 - y T^2/x),  T = x + T^3/x,
  c(N,1) = c(N,N) = t_{N-2};  c(N,k) = t_{k-2}t_{N-k} + sum_{m=0}^{k-3} t_m b(2k-1-2m,N-k-1) + b(2k+1,N-k-2),
  b(r,j) = r/(3j+r) C(3j+r,j);  sum_N c(N,2) x^{N-3} = (1+g)/(1-g)^3 with g(1-g)^2 = x (van Hoeij).
Checked: brute force N<=9; max at k=2 and c(N,k)<=c(N,1) (k>=3) for N<400.
Proof of the maximum at k=2 (all N): Lemma b(2p+1,n-p) = t_n (2p+1) prod_{i<p} (n-i)/(3n-i) <= t_n (2p+1)/3^p;
  log-convexity of t; hence c(N,k) <= (40/27) t_{N-2} for 3<=k<=N-1, while c(N,2) = t_n (1 + 5(n-1)/(3(3n-1))) > (40/27) t_n
  for n = N-2 >= 6.  The checks below confirm each ingredient."""
from math import comb
import itertools
def w(m): return comb(3 * m, m) // (2 * m + 1) if m >= 0 else 0
def b(r, j):
    if j < 0: return 0
    if r == 0: return 1 if j == 0 else 0
    return r * comb(3 * j + r, j) // (3 * j + r)
def c(N, k):
    if k == 1: return w(N - 2)
    return w(k - 2) * w(N - k) + sum(w(m) * b(2 * k - 1 - 2 * m, N - k - 1) for m in range(0, k - 2)) + b(2 * k + 1, N - k - 2)
# brute force
def crosses(a, b_, c_, d): return (a < c_ < b_ < d) or (c_ < a < d < b_)
def nc_trees(N):
    edges = [(a, b_) for a in range(1, N + 1) for b_ in range(a + 1, N + 1)]; res = []
    def find(p, u):
        while p[u] != u: u = p[u]
        return u
    def rec(i, ch, p):
        if len(ch) == N - 1: res.append(list(ch)); return
        if i == len(edges) or len(edges) - i < N - 1 - len(ch): return
        a, b_ = edges[i]; ra, rb = find(p, a), find(p, b_)
        if ra != rb and all(not crosses(a, b_, c_, d) for c_, d in ch):
            p2 = dict(p); p2[ra] = rb; ch.append((a, b_)); rec(i + 1, ch, p2); ch.pop()
        rec(i + 1, ch, p)
    rec(0, [], {v: v for v in range(1, N + 1)}); return res
def first_pruefer(N, E):
    adj = {v: set() for v in range(1, N + 1)}
    for a, b_ in E: adj[a].add(b_); adj[b_].add(a)
    leaf = min(v for v in adj if len(adj[v]) == 1); return next(iter(adj[leaf]))
for N in range(3, 10):
    dist = [0] * (N + 1)
    for t in nc_trees(N): dist[first_pruefer(N, t)] += 1
    assert dist[1:] == [c(N, k) for k in range(1, N + 1)], N
# van Hoeij's g.f. for c(N,2): (1+g)/(1-g)^3, g = x + 2x^2 + 7x^3 + ... (g(1-g)^2 = x)
M = 40
g = [0] * (M + 1)
from fractions import Fraction
import sympy as sp
X = sp.symbols('x'); G = sp.symbols('g')
gs = sp.series(sp.Integer(0), X, 0, 1)
gser = 0
for it in range(M + 1):
    gser = sp.expand(sp.series(X / (1 - gser) ** 2, X, 0, M + 1).removeO())
vh = sp.series((1 + gser) / (1 - gser) ** 3, X, 0, M).removeO()
assert [vh.coeff(X, n) for n in range(M)] == [c(n + 3, 2) for n in range(M)]
data = [1,4,17,80,403,2128,11628,65208,373175,2170740,12797265,76292736,459162452,2786017120,17024247304,104673837384,647113502847,4020062732140]
assert [c(n, 2) for n in range(3, 3 + len(data))] == data
for N in range(3, 400):
    row = [c(N, k) for k in range(1, N + 1)]
    assert sum(row) == w(N - 1) and max(row) == row[1] and all(row[k - 1] <= row[0] for k in range(3, N + 1))
print("A056096: distribution formula = brute force (N<=9); c(N,2) g.f. = van Hoeij; max at k=2 for N<400")
# --- ingredients of the proof that the maximum is at k = 2 for every N ---
from fractions import Fraction as Fr
# Lemma: b(2p+1, n-p)/t_n = (2p+1) prod_{i<p} (n-i)/(3n-i)  (each factor <= 1/3)
for n in range(0, 150):
    for p in range(0, n + 1):
        q = Fr(2 * p + 1)
        for i in range(p):
            q *= Fr(n - i, 3 * n - i)
        assert Fr(b(2 * p + 1, n - p), w(n)) == q and q <= Fr(2 * p + 1, 3 ** p)
# log-convexity: r(m) = t_{m+1}/t_m = 3(3m+1)(3m+2)/(2(m+1)(2m+3)) is increasing (symbolic) and t_2/t_1 = 3
m = sp.symbols('m', nonnegative=True)
r = 3 * (3 * m + 1) * (3 * m + 2) / (2 * (m + 1) * (2 * m + 3))
num, den = sp.fraction(sp.factor(sp.simplify(r.subs(m, m + 1) - r)))
assert all(cf > 0 for cf in sp.Poly(num, m).coeffs()) and all(cf > 0 for cf in sp.Poly(sp.expand(den), m).coeffs())
assert all(Fr(w(k + 1), w(k)) == r.subs(m, k) for k in range(0, 60))
# exact value of c(N,2)/t_{N-2} and the resulting bound
for N in range(4, 400):
    n = N - 2
    assert Fr(c(N, 2), w(n)) == 1 + Fr(5 * (n - 1), 3 * (3 * n - 1))
    if n >= 6:
        assert Fr(c(N, 2), w(n)) > Fr(40, 27)
    if n >= 2:
        assert all(27 * c(N, k) <= 40 * w(n) for k in range(3, N))
print("max-at-2 proof ingredients verified: Lemma (n<150), log-convexity (symbolic), c(N,2)/t_n formula, 40/27 bound (N<400)")

