# Check script for the A025358 note: even N with exactly two partitions into four positive squares.
# Exact p4(N) for N <= X via Burnside over S4 + FFT convolution (rounded, then verified), plus the
# analytic bound for N > X (p4(N) >= 3 when 8 does not divide N and N is even).
import numpy as np, math, itertools, sys
X = 4_300_000
r = int(math.isqrt(X))
sq = np.zeros(X + 1, dtype=np.int64); sq[np.arange(1, r + 1)**2] = 1       # positive squares
# O2(m) = #{(a,b) >= 1 : a^2 + b^2 = m}  (ordered)
O2 = np.zeros(X + 1, dtype=np.int64)
for a in range(1, r + 1):
    b = np.arange(1, r + 1); v = a*a + b*b; v = v[v <= X]; np.add.at(O2, v, 1)
# O4 = O2 * O2 via real FFT, rounded
n = 1 << (2*X + 1).bit_length()
F = np.fft.rfft(O2.astype(np.float64), n)
O4f = np.fft.irfft(F*F, n)[:X + 1]
O4 = np.rint(O4f).astype(np.int64)
err = np.max(np.abs(O4f - O4)); assert err < 0.05, err
# exact check of the total sum_{N<=X} O4(N) = sum_m O2(m) * prefix(O2)(X - m)
P = np.cumsum(O2); tot = int(np.sum(O2[1:] * P[X - np.arange(1, X + 1)]))
assert tot == int(O4.sum()), (tot, int(O4.sum()))
# Burnside terms
T211 = np.zeros(X + 1, dtype=np.int64)          # a=b: 2a^2 + c^2 + d^2
a = 1
while 2*a*a < X:
    s = 2*a*a; T211[s:] += O2[:X + 1 - s]; a += 1
T22 = np.zeros(X + 1, dtype=np.int64); T22[0::2] = O2[: X//2 + 1]            # 2a^2 + 2c^2
T31 = np.zeros(X + 1, dtype=np.int64)           # 3a^2 + d^2
a = 1
while 3*a*a < X:
    s = 3*a*a; T31[s:] += sq[:X + 1 - s]; a += 1
T4 = np.zeros(X + 1, dtype=np.int64)
for a in range(1, r):
    if 4*a*a <= X: T4[4*a*a] = 1
num = O4 + 6*T211 + 3*T22 + 8*T31 + 6*T4
assert np.all(num % 24 == 0)
p4 = num // 24
# brute-force cross-check for small N
def brute(N):
    c = 0; m = int(math.isqrt(N))
    for a in range(1, m + 1):
        for b in range(a, m + 1):
            for cc in range(b, m + 1):
                d2 = N - a*a - b*b - cc*cc
                if d2 < cc*cc: break
                d = math.isqrt(d2)
                if d*d == d2: c += 1
    return c
for N in range(0, 1500): assert brute(N) == p4[N], N
# Lemma A: p4(N) = p4(N/4) when 8 | N
idx = np.arange(8, X + 1, 8); assert np.all(p4[idx] == p4[idx // 4])
# even N, 8 not dividing N, with p4 = 2
ev = [N for N in range(2, X + 1, 2) if N % 8 != 0 and p4[N] == 2]
assert ev == [34, 36, 50, 54, 68, 74, 86, 94, 116], ev
# A025358 DATA (odd and even) up to the shown range
data = [31,34,36,37,39,43,45,47,49,50,54,57,61,68,69,71,74,77,81,83,86,94]
assert [N for N in range(1, 95) if p4[N] == 2] == data
# analytic tail: d(m) <= c m^(1/4), c = prod_{p<=13} max_k (k+1)/p^(k/4)
c = 1.0
for p in (2, 3, 5, 7, 11, 13):
    c *= max((k + 1)/p**(k/4) for k in range(0, 100))
f = lambda N: 6*N + 16 - 4*(2*math.sqrt(N) + 1)*4*c*N**0.25 - 24*c*N**0.25 - 768
assert f(X) > 0
# f is increasing on [X, inf): f'(N) = 6 - 32c*(3/4)N^(-1/4)... check derivative bound at X
fp = lambda N: 6 - 4*4*c*(2*0.75*N**-0.25 + 0.25*N**-0.75) - 24*c*0.25*N**-0.75
assert fp(X) > 0
print('A025358: p4 exact for N <= %d (FFT err %.2e); even N (8 does not divide N) with p4=2: %s; c = %.4f, f(X) = %.1f' % (X, err, ev, c, f(X)))
