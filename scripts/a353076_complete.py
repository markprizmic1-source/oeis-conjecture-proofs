"""Complete list of A353076: odd k >= 3 with sigma(k) > (e^gamma/2) * k * log(log(k)).

Washington and Yang (Int. J. Number Theory 17 (2021) 843-870, arXiv:2008.04787) proved that the
Riemann hypothesis is equivalent to sigma(n) < (e^gamma/2) n log log n for every odd
n >= N = 3^4 * 5^3 * 7^2 * 11 * 13 * ... * 67 = 18565284664427130919514350125 (= A110464(24)).
L. Alpoge's Lean proof of the Riemann hypothesis (20 November 2026) therefore makes A353076 finite,
with every term < N.  This script lists every odd k < N with sigma(k)/k > (e^gamma/2) log log k.

Method: depth-first search over k = p_1^a_1 * ... * p_r^a_r (odd primes p_1 < ... < p_r).  At a node m
whose prime factors are all below P[j], every descendant is m * r with r composed of primes >= P[j].
If such a descendant has s distinct new primes, then
    sigma(k)/k <= sigma(m)/m * prod_{i<s} P[j+i]/(P[j+i]-1)   and   k >= m * prod_{i<s} P[j+i],
because x/(x-1) decreases and the i-th smallest new prime is at least P[j+i].  As the threshold
(e^gamma/2) log log k increases with k, a branch is discarded only when, for every s with
m * prod_{i<s} P[j+i] < N, the first bound is at most the threshold at the second.  The same bound with
the factor q/(q-1) for the current prime q cuts the loop over exponents.  Both tests are monotone, so
the loops stop at the first failure.  Floats are used for the tests with a relative margin of 1e-9 in
favour of keeping a branch, and every candidate is then decided exactly: sigma(k)/k as a fraction,
the threshold to 80 significant digits.

Checks run below: brute force over all odd k < 10^7, the 470-term b-file of A353076 (terms up to
4059320265), and a second, cruder pruning rule over the full range.
"""
import math, sys, time
from decimal import Decimal, getcontext

sys.setrecursionlimit(10000)
GAMMA_STR = "0.57721566490153286060651209008240243104215933593992359880576723488486772677766467"
C = math.exp(float(GAMMA_STR)) / 2.0
getcontext().prec = 80
CD = Decimal(GAMMA_STR).exp() / 2

N_FULL = 3**4 * 5**3 * 7**2
for _p in [11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67]:
    N_FULL *= _p
assert N_FULL == 18565284664427130919514350125


def odd_primes(lim):
    s = bytearray([1]) * (lim + 1)
    s[0] = s[1] = 0
    for i in range(2, int(lim ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(3, lim + 1, 2) if s[i]]


P = odd_primes(1_000_000)
LP = [math.log(p) for p in P]
SG, SF = [0.0], [0.0]
for _p, _lp in zip(P, LP):
    SG.append(SG[-1] + _lp)
    SF.append(SF[-1] - math.log1p(-1.0 / _p))
NP = len(P)
EPS = 1e-9


def thr(lk):
    """(e^gamma/2) log log k, given lk = log k."""
    return C * math.log(lk)


def viable(logm, hb, j, logn, include_m):
    """Can some m*r (r: s >= 1 new distinct primes of index >= j) or, if include_m, m itself beat the threshold?"""
    if include_m and logm < logn and hb > thr(logm) * (1 - EPS):
        return True
    s = 1
    while True:
        if j + s > NP:
            raise RuntimeError("prime list too short")
        lk = logm + SG[j + s] - SG[j]
        if lk >= logn + 1e-12:
            return False
        if hb * math.exp(SF[j + s] - SF[j]) > thr(lk) * (1 - EPS):
            return True
        s += 1


def viable_crude(logm, hb, j, logn, include_m):
    """Cruder valid test: all new primes that fit at once, against the threshold at the smallest size."""
    if include_m and logm < logn and hb > thr(logm) * (1 - EPS):
        return True
    s = 0
    while j + s + 1 <= NP and logm + SG[j + s + 1] - SG[j] < logn + 1e-12:
        s += 1
    if s == 0:
        return False
    return hb * math.exp(SF[j + s] - SF[j]) > thr(logm + LP[j]) * (1 - EPS)


def search(n, test):
    logn = math.log(n)
    found, fac, stats = [], [], {"nodes": 0, "max_prime": 0}

    def dfs(m, hm, logm, idx):
        j = idx
        while True:
            if m * P[j] >= n or not test(logm, hm, j, logn, False):
                break
            q, lq = P[j], LP[j]
            stats["max_prime"] = max(stats["max_prime"], q)
            a, pa = 1, q
            while m * pa < n:
                m2, h2, logm2 = m * pa, hm * (pa * q - 1) / (pa * (q - 1)), logm + a * lq
                stats["nodes"] += 1
                fac.append((q, a))
                if h2 > thr(logm2) * (1 - EPS):
                    found.append((m2, tuple(fac)))
                dfs(m2, h2, logm2, j + 1)
                fac.pop()
                if not test(logm + (a + 1) * lq, hm * q / (q - 1), j + 1, logn, True):
                    break
                a, pa = a + 1, pa * q
            j += 1
            if j >= NP - 50:
                raise RuntimeError("ran out of primes")

    dfs(1, 1.0, 0.0, 0)
    return found, stats


def exact_gap(k, factors):
    num = den = 1
    for p, a in factors:
        num *= p ** (a + 1) - 1
        den *= p ** a * (p - 1)
    return Decimal(num) / Decimal(den) - CD * Decimal(k).ln().ln()


def terms_below(n, test=viable):
    found, stats = search(n, test)
    out, closest = [], None
    for k, f in found:
        g = exact_gap(k, f)
        if g > 0:
            out.append(k)
        if closest is None or abs(g) < abs(closest[1]):
            closest = (k, g)
    return sorted(out), stats, closest


def brute(b):
    import numpy as np
    sig = np.zeros(b + 1, dtype=np.int64)
    for d in range(1, b + 1, 2):
        sig[d::2 * d] += d          # all divisors of an odd k are odd, and k is an odd multiple of each
    ks = np.arange(3, b, 2)
    return [int(k) for k in ks[sig[ks] / ks > C * np.log(np.log(ks))]]


if __name__ == "__main__":
    import os
    t0 = time.time()
    assert terms_below(10 ** 7)[0] == brute(10 ** 7)
    if os.path.exists("b353076.txt"):   # the OEIS b-file, terms 1..470
        old = [int(l.split()[1]) for l in open("b353076.txt") if l.strip() and not l.startswith("#")]
        assert terms_below(old[-1] + 1)[0] == old
        print("matches the b-file:", len(old), "terms up to", old[-1])
    full, stats, closest = terms_below(N_FULL)
    crude, stats_c, _ = terms_below(N_FULL, viable_crude)
    assert crude == full
    assert exact_gap(N_FULL, [(3, 4), (5, 3), (7, 2)] + [(p, 1) for p in [11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67]]) < 0
    print("terms:", len(full), "largest:", full[-1], "nodes:", stats, "crude nodes:", stats_c)
    print("closest to the threshold: k = %d, sigma(k)/k - threshold = %.3e" % (closest[0], float(closest[1])))
    with open("b353076_complete.txt", "w") as fh:
        for i, k in enumerate(full, 1):
            fh.write("%d %d\n" % (i, k))
    print("time %.1f s" % (time.time() - t0))
