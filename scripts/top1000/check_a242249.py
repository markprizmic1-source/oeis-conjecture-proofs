"""A242249: rooted trees with k-colored non-root nodes, T_k(x) = x exp(k sum_{j>=1} T_k(x^j)/j).
Kotesovec: column k ~ c(k) d(k)^n / n^(3/2); conjecture d(k) ~ k e.  Proof: at the radius rho,
k T(rho) = 1 and d(k) = 1/rho = k e B(rho), B(x) = exp(k sum_{j>=2} T(x^j)/j), 1 <= B(rho) <= exp(rho/(2(1-rho)))."""
import mpmath as mp
mp.mp.dps = 30
def coeffs(k, N):
    # t[n] = number of k-colored-nonroot rooted trees with n nodes; T = x * Euler transform with weights k*t
    t = [0, 1] + [0] * (N - 1)
    # standard recurrence: n t(n+1) = sum_{i=1..n} (sum_{d|i} d k t(d)) t(n-i+1)
    s = [0] * (N + 1)
    for n in range(1, N):
        s[n] = sum(d * k * t[d] for d in range(1, n + 1) if n % d == 0)
        t[n + 1] = sum(s[i] * t[n - i + 1] for i in range(1, n + 1)) // n
    return t
kot = {1: '2.9557652856519949747148175', 2: '5.6465426162329497128927135', 3: '8.3560268792959953682760695',
       4: '11.0699628777593263124193026', 5: '13.7856511100846851989303249', 6: '16.5022088446930015657112211',
       7: '19.2192613290638657575973462', 8: '21.9366222112987115910888213'}
for k in range(1, 9):
    N = 160
    t = coeffs(k, N)
    if k == 1: assert t[1:11] == [1, 1, 2, 4, 9, 20, 48, 115, 286, 719]
    # solve for rho: k*rho*e*B(rho) = 1, with B from truncated T (T(rho^j) for j>=2 converges fast)
    def T(x): return sum(mp.mpf(t[n]) * x ** n for n in range(1, N + 1))
    def B(x): return mp.exp(k * sum(T(x ** j) / j for j in range(2, 60)))
    rho = mp.findroot(lambda r: k * r * mp.e * B(r) - 1, (mp.mpf(1) / (k * mp.e * 2), 1 / (k * mp.e)), solver='illinois')
    d = 1 / rho
    lo, hi = k * mp.e, k * mp.e * mp.exp(rho / (2 * (1 - rho)))
    assert lo <= d <= hi
    assert abs(d - mp.mpf(kot[k])) < mp.mpf(10) ** -12, (k, d)
    print("k=%d: d(k) = %s (Kotesovec %s); k*e = %s; d - k*e = %s; upper bound %s" %
          (k, mp.nstr(d, 16), kot[k][:18], mp.nstr(lo, 10), mp.nstr(d - lo, 8), mp.nstr(hi, 10)))
print("1/(2e) =", mp.nstr(1 / (2 * mp.e), 10), "(predicted limit of d(k) - k e)")
