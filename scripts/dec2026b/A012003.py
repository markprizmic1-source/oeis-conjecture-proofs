"""A012003: e.g.f. cos(log(cos x)), a(n) = [x^(2n)/(2n)!].  Claim (Stephan 2013): 3 | a(n) for n > 1.
Proof (Hurwitz series mod 3): tan == sin, so L = log cos x == v := cos x - 1;  v^2 == 0;
(C,S) = (cos L, sin L) is the unique solution of C' = -S L', S' = C L' with C(0)=1, S(0)=0, and (1, v) solves it mod 3.
2-adic claim (v2(a(n)) = v2(n-1) for odd n >= 3, i.e. v2(a(2m+1)) = A001511(m)) proved in notes/A012003.md:
(cos x)^i = exp(-i y) exp(-2 i z), y = x^2/2, z = sum_{j>=2} (T_{2j-1}/2) x^{2j}/(2j)!; the real part of the
(s=1, m=2) term is 2(-1)^((n-1)/2)(2n-5)!! C(2n,4), of valuation v2(n-1); every other term has larger valuation.
The checks at the end verify the decomposition and every valuation bound used."""
from fractions import Fraction
from math import comb
N = 2 * 160
# Hurwitz coefficients (integers): h[n] = n! [x^n] F
def hmul(a, b):
    return [sum(comb(n, k) * a[k] * b[n - k] for k in range(n + 1)) for n in range(N + 1)]
def hint(a):   # antiderivative
    return [0] + a[:N]
def hder(a):
    return a[1:] + [0]
cosx = [(-1) ** (n // 2) if n % 2 == 0 else 0 for n in range(N + 1)]
sinx = [(-1) ** ((n - 1) // 2) if n % 2 == 1 else 0 for n in range(N + 1)]
# tan via tan' = 1 + tan^2  (integer Hurwitz coefficients)
tan = [0] * (N + 1)
for n in range(0, N):
    sq = sum(comb(n, k) * tan[k] * tan[n - k] for k in range(n + 1))
    tan[n + 1] = (1 if n == 0 else 0) + sq
L = hint([-t for t in tan])            # log cos x
Lp = [-t for t in tan]                  # L'
# solve C' = -S L', S' = C L' exactly over Z
C = [0] * (N + 1); S = [0] * (N + 1); C[0] = 1
for n in range(N):
    C[n + 1] = -sum(comb(n, k) * S[k] * Lp[n - k] for k in range(n + 1))
    S[n + 1] = sum(comb(n, k) * C[k] * Lp[n - k] for k in range(n + 1))
a = [C[2 * n] for n in range(N // 2 + 1)]
assert a[:10] == [1, 0, -3, -30, -483, -12660, -492063, -26407290, -1854592743, -162954226920]
print("a(0..7) =", a[:8])
assert all(C[n] == 0 for n in range(1, N + 1, 2))
assert all(a[n] % 3 == 0 for n in range(1, len(a)))
# lemmas mod 3
assert all((tan[n] - sinx[n]) % 3 == 0 for n in range(N + 1))
v = [cosx[n] - (1 if n == 0 else 0) for n in range(N + 1)]
assert all((L[n] - v[n]) % 3 == 0 for n in range(N + 1))
assert all(x % 3 == 0 for x in hmul(v, v))
assert all((S[n] - v[n]) % 3 == 0 for n in range(N + 1))      # bonus: sin(log cos x) == cos x - 1 (mod 3)
print("mod 3: verified 3 | a(n), n = 1..%d, and the lemmas" % (N // 2))
def v2(m):
    c = 0
    while m % 2 == 0: m //= 2; c += 1
    return c
assert all(v2(a[n]) == v2(n - 1) for n in range(3, len(a), 2))
print("2-adic claim: v2(a(n)) = v2(n-1) for all odd n with 3 <= n < %d" % len(a))
# ---- proof ingredients ----
# (i) v2(T_{2j-1}) = 2j - 2 - v2(j)
assert all(v2(tan[2 * j - 1]) == 2 * j - 2 - v2(j) for j in range(1, N // 2 + 1))
# (ii) v2(C(n,m)) = k - v2(m) - v2(m-1) for odd n, k = v2(n-1), 2 <= m <= 2^k + 1
for n in range(3, 400, 2):
    k = v2(n - 1)
    assert all(v2(comb(n, m)) == k - v2(m) - v2(m - 1) for m in range(2, min(n, 2 ** k + 1) + 1))
# (iii) term-by-term decomposition for odd n <= 99
D = 2 * 99
z = [0] * (D + 1)
for j in range(2, D // 2 + 1):
    z[2 * j] = tan[2 * j - 1] // 2
def hm(a_, b_):
    return [sum(comb(n, q) * a_[q] * b_[n - q] for q in range(n + 1)) for n in range(D + 1)]
zdiv = [[1] + [0] * D]                    # z^[0], z^[1], ...  (divided powers, exact)
for s_ in range(1, D // 4 + 1):
    p = hm(z, zdiv[-1])
    assert all(x % s_ == 0 for x in p)
    zdiv.append([x // s_ for x in p])
def dfact(r):
    out = 1
    for t in range(2 * r - 1, 0, -2):
        out *= t
    return out
for n in range(3, 100, 2):
    k = v2(n - 1)
    total = 0
    for s_ in range(0, len(zdiv)):
        for m in range(0, n + 1):
            Zc = zdiv[s_][2 * m]
            if Zc == 0:
                continue
            r = n - m
            if (r + s_) % 2:
                continue                  # purely imaginary
            R = (-1) ** r * (-2) ** s_ * (-1) ** ((r + s_) // 2) * dfact(r) * comb(2 * n, 2 * r) * Zc
            total += R
            if (s_, m) == (1, 2):
                assert R == 2 * (-1) ** ((n - 1) // 2) * dfact(n - 2) * comb(2 * n, 4) and v2(R) == k
            else:
                assert R == 0 or v2(R) >= k + 1, (n, s_, m)
    assert total == a[n]
print("decomposition of a(n) into (s,m) terms verified for odd n <= 99: leading term has v2 = v2(n-1), all others more")
