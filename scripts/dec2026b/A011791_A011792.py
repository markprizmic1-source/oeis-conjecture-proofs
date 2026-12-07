"""A011791 (L_4) and A011792 (L_6), and general even k: half-plane directed animals on L_k satisfy
P^2 = 1 + x + x P^{k+1}, P = 1 + sum_{n>=0} a(n) x^{n+1}.
Proof (notes/A011791_A011792.md): Viennot heaps with concurrency x~x' iff x=x' or |x-x'| odd <= k-1 (basis x<=0),
strict pyramids, inversion lemma => P = F(x/(1+x)) with F = lim D_{n-1}/D_n, and the gap (renewal) g.f. gives
(1-s)F^2 = 1 + s F^{k+1}.  Checks: brute-force animal counts; heap/transfer series; D_n recurrence; final equation."""
from fractions import Fraction
from itertools import combinations
import sys
def animals(k, N):
    res = [0] * (N + 1)
    def ok(c): return 2 * c[0] <= (k - 1) * c[1]
    def ch(c): return [(c[0] + t, c[1] + 1) for t in range(k)]
    def rec(size, untried, seen):
        res[size] += 1
        if size == N: return
        untried = list(untried)
        while untried:
            s0 = untried.pop()
            new = [c for c in ch(s0) if ok(c) and c not in seen]
            rec(size + 1, untried + new, seen | set(new))
    src = (0, 0); c0 = [c for c in ch(src) if ok(c)]
    rec(1, c0, set(c0) | {src})
    return res[1:]
def series_P(k, N):
    """P = 1 + sum a(n) x^{n+1} from the algebraic equation P^2 = 1 + x + x P^{k+1} (fixed point)."""
    P = [Fraction(1)] + [Fraction(0)] * N
    def mul(a, b): return [sum(a[i] * b[j - i] for i in range(j + 1)) for j in range(N + 1)]
    for _ in range(N + 2):
        Pk = [Fraction(1)] + [Fraction(0)] * N
        for _ in range(k + 1): Pk = mul(Pk, P)
        rhs = [Fraction(0)] * (N + 1); rhs[0] = 1; rhs[1] += 1
        for j in range(1, N + 1): rhs[j] += Pk[j - 1]
        # P = sqrt(rhs): solve P^2 = rhs with P0 = 1
        Q = [Fraction(1)] + [Fraction(0)] * N
        for j in range(1, N + 1):
            Q[j] = (rhs[j] - sum(Q[i] * Q[j - i] for i in range(1, j))) / 2
        P = Q
    return P
def D_segment(k, n, s_val=None):
    """independence-type polynomial coefficients for a segment of n positions (list of coefficients in s)."""
    # DP over positions with state = gap to last chosen (capped)
    FREE = k + 1
    from collections import defaultdict
    st = {FREE: [Fraction(1)]}
    def add(a, b):
        m = max(len(a), len(b)); return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(m)]
    for _ in range(n):
        new = defaultdict(lambda: [Fraction(0)])
        for g, poly in st.items():
            g1 = FREE if g >= k else g + 1
            new[g1] = add(new[g1], poly)
            if g1 % 2 == 0 or g1 >= k + 1:
                new[0] = add(new[0], [Fraction(0)] + [-c for c in poly])
        st = dict(new)
    tot = [Fraction(0)]
    for poly in st.values(): tot = add(tot, poly)
    return tot
def check_k(k, Nb, Ns):
    data = animals(k, Nb)
    P = series_P(k, Ns)
    assert [int(P[n + 1]) for n in range(Nb)] == data, (k, data, P[:Nb + 1])
    # D_n satisfies the recurrence from denominator Q(z)/(1+z), Q = 1 - (1-s) z^2 + s z^{k+1}
    import sympy as sp
    z, s = sp.symbols('z s')
    Qt = sp.cancel((1 - (1 - s) * z**2 + s * z**(k + 1)) / (1 + z))
    Rnum = sp.cancel((1 - s * z - z**2 + s * z**(k + 1)) / ((1 - z) * (1 + z)))
    Dz = sp.series(Rnum / Qt, z, 0, 14).removeO()
    for n in range(0, 14):
        poly = D_segment(k, n)
        expr = sum(c * s**i for i, c in enumerate(poly))
        assert sp.expand(Dz.coeff(z, n) - expr) == 0, (k, n)
    return data
for k in (2, 4, 6, 8):
    Nb = {2: 10, 4: 9, 6: 7, 8: 6}[k]
    print(k, check_k(k, Nb, 14))
P4 = series_P(4, 17); P6 = series_P(6, 14)
assert [int(P4[n + 1]) for n in range(16)] == [1,2,8,35,169,862,4575,24999,139700,794684,4586377,26788423,158054285,940603900,5639481930,34032324940]
assert [int(P6[n + 1]) for n in range(13)] == [1,3,18,121,896,7028,57406,483080,4159169,36462855,324391132,2921210383,26576350332]
print("A011791 terms:", [int(P4[n + 1]) for n in range(15)])
print("A011792 terms:", [int(P6[n + 1]) for n in range(12)])
