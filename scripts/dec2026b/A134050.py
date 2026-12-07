"""A134050 = column 0 of A134049.  Claim: for n > 1, a(n) odd iff n = 2^k + 1.
Proof (notes/A134050.md): T = exp(L), L(n,k) = c_{n-k} 2^{(n-k+1)k}; c_n fixed by [exp(L/2^{n-1})](n,0) = 1.
Valuation lemma: for a chain n=i_0>...>i_r=0 (steps d_s), Y - (r-1) = sum_{s<r} d_s (i_s - (r-s)) >= 0,
Y = sum_{s<r} (d_s+1) i_s - (n-1)(r-1).  Hence c_n in Z_(2), a(n) == c_n (mod 2), c_n == sum_j c_{n-2^j+1} (mod 2)."""
from fractions import Fraction
from math import factorial
from itertools import combinations
NMAX = 70
c = {}
Vt = [[Fraction(0)] * (NMAX + 1) for _ in range(NMAX + 1)]
Vt[0][0] = Fraction(1)
a = [Fraction(1)]
for n in range(1, NMAX + 1):
    for r in range(2, n + 1):
        s = Fraction(0)
        for d in range(1, n):
            if Vt[r - 1][n - d]:
                s += c[d] * Fraction(2) ** ((d + 1) * (n - d)) * Vt[r - 1][n - d]
        Vt[r][n] = s
    tot = sum(Vt[r][n] / factorial(r) / Fraction(2) ** ((n - 1) * r) for r in range(2, n + 1))
    c[n] = Fraction(2) ** (n - 1) * (1 - tot)
    Vt[1][n] = c[n]
    a.append(sum(Vt[r][n] / factorial(r) for r in range(1, n + 1)))
data = [1, 1, 3, 23, 512, 34939, 7637688, 5539372954, 13703105571256]
assert [int(x) for x in a[:9]] == data and all(x.denominator == 1 for x in a)
assert all(c[n].denominator % 2 == 1 for n in c)                       # 2-integrality
par = lambda q: (q.numerator % 2) if q.denominator % 2 else None
for n in range(1, NMAX + 1):
    assert par(a[n]) == par(c[n])                                        # a(n) == c_n mod 2
    if n >= 2:
        s = sum(par(c[n - 2 ** j + 1]) for j in range(1, 10) if 2 ** j <= n) % 2
        assert par(c[n]) == s                                            # mod-2 recursion
odd = [n for n in range(2, NMAX + 1) if a[n].numerator % 2 == 1]
assert odd == [2 ** k + 1 for k in range(0, 7) if 2 ** k + 1 <= NMAX]
# valuation lemma, all chains for n <= 14
for n in range(2, 15):
    for r in range(2, n + 1):
        for cuts in combinations(range(1, n), r - 1):
            i = [n] + sorted(cuts, reverse=True) + [0]
            d = [i[s - 1] - i[s] for s in range(1, r + 1)]
            Y = sum((d[s - 1] + 1) * i[s] for s in range(1, r)) - (n - 1) * (r - 1)
            assert Y - (r - 1) == sum(d[s - 1] * (i[s] - (r - s)) for s in range(1, r)) >= 0
print("A134050: a(n) odd for n in", odd, "(n<=%d); lemma and recursions verified" % NMAX)
