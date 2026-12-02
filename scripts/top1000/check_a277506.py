"""A277506 (Chapoton's conjecture): a(n) = # maximal chains of the Hochschild lattice Hoch(n+1)
(triwords u in {0,1,2}^N, u_1 != 2, u_i = 0 => u_j != 1 for j > i; componentwise order).
Proof structure: Tri'(k) (no condition u_1 != 2) has k^k maximal chains; Hoch(N) chains =
sum_s C(N-1,s) s! k^k with k = N-1-s, i.e. e.g.f. 1/((1-x)(1+W(-x)))."""
from itertools import product, permutations
from functools import lru_cache
from math import comb, factorial
import sympy as sp
def triwords(n, t2):
    return [u for u in product(range(3), repeat=n) if not (t2 and u[0] == 2)
            and all(not (u[i] == 0 and any(u[j] == 1 for j in range(i + 1, n))) for i in range(n))]
def max_chains(n, t2):
    T = triwords(n, t2); S = set(T)
    leq = lambda a, b: all(x <= y for x, y in zip(a, b))
    up = {u: [v for v in T if v != u and leq(u, v)] for u in T}
    cov = {u: [v for v in up[u] if not any(w != v and leq(w, v) for w in up[u])] for u in T}
    single = all(sum(a != b for a, b in zip(u, v)) == 1 for u in T for v in cov[u])
    @lru_cache(maxsize=None)
    def cnt(u): return 1 if not cov[u] else sum(cnt(v) for v in cov[u])
    return cnt(tuple([0] * n)), single, len(T)
a = lambda n: sum(factorial(n) // factorial(k) * k ** k for k in range(n + 1))
for N in range(1, 9):
    c, single, size = max_chains(N, True)
    assert c == a(N - 1) and single and size == (2 if N == 1 else 2 ** (N - 2) * (N + 3))
print("Hoch(N): #maximal chains = a(N-1) for N <= 8; all covers change one coordinate; |Hoch(N)| = 2^(N-2)(N+3)")
for k in range(1, 8):
    c, single, _ = max_chains(k, False)
    assert c == k ** k and single
print("Tri'(k) (no u_1 != 2 condition): #maximal chains = k^k for k <= 7")
# event model: for each order of first-nonzero events, records = coordinates later than all smaller ones;
# chains = linear extensions = product of slots for the B-events
def model(k):
    tot = 0
    for c in permutations(range(1, k + 1)):            # c[t] = coordinate becoming nonzero at time t+1
        q = sorted(t + 1 for t in range(k) if all(x > c[t] for x in c[t + 1:]))   # record times (RL minima)
        r = len(q); prod = 1
        for i, qi in enumerate(q, start=1): prod *= (k - qi + 1 + r - i)
        tot += prod
    return tot
for k in range(1, 8): assert model(k) == k ** k
print("event model (records = right-to-left minima, product of slots) gives k^k for k <= 7")
# transfer recursion W_l = (l-1 + l y + y^2 d/dy) W_{l-1}, W_0 = 1; W_k(1) = k^k
y = sp.symbols('y'); W = sp.Integer(1)
for l in range(1, 16):
    W = sp.expand((l - 1) * W + l * y * W + y ** 2 * sp.diff(W, y))
    assert W.subs(y, 1) == l ** l
print("W_k(1) = k^k for k <= 15")
# characteristic solution: K = (x-1+y) e^(1/y)/y; F = G(K)/y with G((1-w)e^w) = 1/w; check PDE symbolically
x, w = sp.symbols('x w')
K = (x - 1 + y) * sp.exp(1 / y) / y
# verify that F(x,y) = 1/(y*w) with (1-w) e^w = K satisfies (1-x-xy) F_x = y F + y^2 F_y, using implicit derivatives
Phi = (1 - w) * sp.exp(w) - K
wx = -sp.diff(Phi, x) / sp.diff(Phi, w); wy = -sp.diff(Phi, y) / sp.diff(Phi, w)
F = 1 / (y * w)
Fx = sp.diff(F, w) * wx; Fy = sp.diff(F, y) + sp.diff(F, w) * wy
res = sp.simplify(((1 - x - x * y) * Fx - y * F - y ** 2 * Fy).subs(sp.exp(w), (K / (1 - w))))
print("PDE residual of the characteristic solution:", res)
assert res == 0
