"""A258900 (p=4) and A258924 (p=5): S = inverse of Integral (1-t^p)^(-1/p) dt, S(x) = sum a(n) x^(pn+1)/(pn+1)!.
Kotesovec's constants c follow from singularity analysis at the p points K*w^j, K = (pi/p)/sin(pi/p),
where S = 1 - (1/p)*((p-1)(K-x))^(p/(p-1)) + O((K-x)^(2p/(p-1)))."""
from fractions import Fraction as Fr
from math import factorial
import mpmath as mp
mp.mp.dps = 50
def series(p, M):
    # T' = 1 + T^p, T = x V; W = V^p via Miller; then Y = (1+U)^(-1/p), U = T^p = x^p W; S = T*Y
    t = [Fr(0)] * (M + 2); t[1] = Fr(1)
    v = lambda k: t[k + 1]
    w = [Fr(1)]                                   # W = V^p
    def next_w(k):                                # Miller: k v0 w_k = sum_{j=1..k} (p*j - k + j) v_j w_{k-j}
        return sum(((p + 1) * j - k) * v(j) * w[k - j] for j in range(1, k + 1)) / (k * v(0))
    for m in range(1, M + 1):                     # t_{m+1} = (u_m)/(m+1), u_m = w_{m-p}
        if m - p >= 1 and len(w) <= m - p: w.append(next_w(m - p))
        u_m = w[m - p] if m - p >= 0 else Fr(0)
        if m + 1 <= M + 1: t[m + 1] = u_m / (m + 1)
    while len(w) <= M: w.append(next_w(len(w)))
    U = [Fr(0)] * (M + 1)
    for k in range(M + 1 - p): U[k + p] = w[k]
    # Y = (1+U)^(-1/p): (1+U) Y' = -(1/p) U' Y
    Y = [Fr(1)] + [Fr(0)] * M
    for m in range(1, M + 1):                     # m*y_m + sum_{j>=1} (m-j) u_j y_{m-j} = -(1/p) sum_{j>=1} j u_j y_{m-j}
        s = sum((Fr(-1, p) * j - (m - j)) * U[j] * Y[m - j] for j in range(1, m + 1))
        Y[m] = s / m
    S = [sum(t[i] * Y[m - i] for i in range(1, m + 1)) for m in range(M + 1)]
    return S
def a_seq(p, nmax):
    S = series(p, p * nmax + 1)
    out = []
    for n in range(nmax + 1):
        val = S[p * n + 1] * factorial(p * n + 1)
        assert val.denominator == 1
        out.append(int(val))
    return out
A4 = a_seq(4, 45); A5 = a_seq(5, 36)
assert A4[:6] == [1, -6, -1764, -7700616, -147910405104, -8310698364852576]
assert A5[:5] == [1, -24, -169344, -25255286784, -23089632627769344]
print("series reproduce the A258900 and A258924 data")
def Cconst(p):
    p = mp.mpf(p); K = (mp.pi / p) / mp.sin(mp.pi / p)
    return ((p - 1) ** (p / (p - 1)) * K ** (1 / (p - 1)) * p ** (-(2 * p - 1) / (p - 1)) * p * mp.sqrt(2 * mp.pi * p)
            * (2 * mp.pi) ** (-p / 2) / mp.gamma(-p / (p - 1)))
c4 = mp.gamma(mp.mpf(1) / 3) / (2 ** (mp.mpf(8) / 3) * 3 ** (mp.mpf(1) / 6) * mp.pi ** (mp.mpf(13) / 6))
c5 = mp.gamma(mp.mpf(1) / 4) / (2 ** (mp.mpf(29) / 8) * (5 - mp.sqrt(5)) ** (mp.mpf(1) / 8) * mp.pi ** (mp.mpf(11) / 4))
print("p=4: derived c =", mp.nstr(Cconst(4), 30), " conjectured", mp.nstr(c4, 30))
print("p=5: derived c =", mp.nstr(Cconst(5), 30), " conjectured", mp.nstr(c5, 30))
assert abs(Cconst(4) - c4) < mp.mpf(10) ** -40 and abs(Cconst(5) - c5) < mp.mpf(10) ** -40
def main(p, n):
    p_ = mp.mpf(p); K = (mp.pi / p_) / mp.sin(mp.pi / p_)
    e = -(2 * p_ - 1) / (p_ - 1) + mp.mpf(3) / 2 - p_ / 2
    return -Cconst(p) * (p_ / K) ** (p * n) * mp.factorial(n) ** p * mp.mpf(n) ** e
for p, A in ((4, A4), (5, A5)):
    rs = [(n, mp.mpf(A[n]) / main(p, n)) for n in (10, 20, len(A) - 1)]
    print("p=%d: a(n)/main term:" % p, ", ".join("n=%d: %s" % (n, mp.nstr(r, 10)) for n, r in rs))
# local expansion check at x -> K (p=4): S(x) vs 1 - (1/4)(3(K-x))^(4/3), using mpmath ODE for T' = 1 + T^4 from the inverse integral
for p in (4, 5):
    p_ = mp.mpf(p); K = (mp.pi / p_) / mp.sin(mp.pi / p_)
    for eps in (mp.mpf('1e-3'), mp.mpf('1e-5')):
        # w = 1/T solves K - x = int_0^w s^(p-2)/(1+s^p) ds; S = (1+w^p)^(-1/p)
        w = mp.findroot(lambda w: mp.quad(lambda s: s ** (p - 2) / (1 + s ** p), [0, w]) - eps, eps ** (1 / (p_ - 1)))
        S = (1 + w ** p) ** (-1 / p_)
        approx = 1 - ((p_ - 1) * eps) ** (p_ / (p_ - 1)) / p_
        print("p=%d, K-x=%s: S = %s, two-term expansion %s" % (p, mp.nstr(eps, 2), mp.nstr(S, 20), mp.nstr(approx, 20)))
