"""A330445: e.g.f. sum_{k>=1} log(1 + (e^x - 1)^k)/k.  Conjecture: a(n) ~ (n-1)!/log(2)^(n-1).
a(n) = sum_m delta(m) (m-1)! S(n,m), delta(m) = #odd divisors - #even divisors of m;
main term log2 * n![x^n](-log(2 - e^x)); remainder controlled by sum_{m<=M} delta(m) = M log 2 + O(M^(1/3))."""
from math import log, factorial
import mpmath as mp
from sympy import divisor_count
N = 420
# Stirling numbers of the second kind S(n,m) rows via recurrence (exact ints), keep only needed sums
def delta(m):
    e = 0
    while m % 2 == 0: m //= 2; e += 1
    return int(divisor_count(m)) * (1 - e)
dl = [0] + [delta(m) for m in range(1, N + 1)]
S = [1]                       # row n of S(n, m), m = 0..n
vals = {}
for n in range(1, N + 1):
    new = [0] * (n + 1)
    for m in range(1, n + 1):
        new[m] = (S[m - 1] if m - 1 < len(S) else 0) + m * (S[m] if m < len(S) else 0)
    S = new
    if n in (10, 20, 50, 100, 200, 300, 420) or n <= 12:
        fac = 1; a = 0; g = 0
        for m in range(1, n + 1):
            fac = fac * (m - 1) if m > 1 else 1          # (m-1)!
            t = fac * S[m]; a += dl[m] * t; g += t
        vals[n] = (a, g)
data_first = [vals[n][0] for n in range(1, 13)]
print("a(1..12) =", data_first)
mp.mp.dps = 30
for n in (50, 100, 200, 300, 420):
    a, g = vals[n]
    main = mp.factorial(n - 1) / mp.log(2) ** (n - 1)
    print("n=%d: a(n)/((n-1)!/log2^(n-1)) = %s ; (log2 * sum (m-1)!S(n,m))/a(n) = %s" %
          (n, mp.nstr(mp.mpf(a) / main, 12), mp.nstr(mp.log(2) * g / a, 12)))
# divisor-problem input: sum_{m<=M} delta(m) - M log 2 is small (Voronoi: O(M^(1/3)))
M = 200000; s = 0; worst = 0
dd = [0] * (M + 1)
for j in range(1, M + 1):
    sg = 1 if j % 2 else -1
    for m in range(j, M + 1, j): dd[m] += sg
for m in range(1, M + 1):
    s += dd[m]
    worst = max(worst, abs(s - m * log(2)) / m ** (1 / 3))
print("max_{m<=2e5} |sum_{k<=m} delta(k) - m log 2| / m^(1/3) = %.3f" % worst)
