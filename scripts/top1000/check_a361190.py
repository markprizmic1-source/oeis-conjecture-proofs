"""A361190: excursions of 4n steps in the wedge 0 <= y <= x, steps (1,1), (1,-1), (-1,0).
Exponent alpha = 1 + Pi/arctan(sqrt 2): exact tilt identity + Denisov-Wachtel (2015) local limit theorem."""
import numpy as np, math, re
from fractions import Fraction
def exact(nmax):
    out = [1]; cur = {(0, 0): 1}
    for step in range(1, 4 * nmax + 1):
        nxt = {}
        for (x, y), c in cur.items():
            for dx, dy in ((1, 1), (1, -1), (-1, 0)):
                X, Y = x + dx, y + dy
                if 0 <= Y <= X: nxt[(X, Y)] = nxt.get((X, Y), 0) + c
        cur = nxt
        if step % 4 == 0: out.append(cur.get((0, 0), 0))
    return out
data = [1, 1, 9, 153, 3579, 101630, 3288871, 116951012, 4465824585, 180310624841]
ex = exact(12)
assert ex[:len(data)] == data
print("exact DP reproduces the A361190 data:", ex[:10])
# exact tilt identity: a(n) = 64^n * P(tilted walk stays in wedge 4n steps, returns to 0), probabilities 1/4, 1/4, 1/2
def tilted(nmax):
    out = [Fraction(1)]; cur = {(0, 0): Fraction(1)}
    P = {(1, 1): Fraction(1, 4), (1, -1): Fraction(1, 4), (-1, 0): Fraction(1, 2)}
    for step in range(1, 4 * nmax + 1):
        nxt = {}
        for (x, y), c in cur.items():
            for (dx, dy), p in P.items():
                X, Y = x + dx, y + dy
                if 0 <= Y <= X: nxt[(X, Y)] = nxt.get((X, Y), 0) + c * p
        cur = nxt
        if step % 4 == 0: out.append(cur.get((0, 0), 0))
    return out
tl = tilted(8)
assert all(tl[n] * 64 ** n == ex[n] for n in range(9))
print("tilt identity a(n) = 64^n * P_tilted(excursion) verified for n <= 8")
# drift and covariance of the tilted step
steps = [((1, 1), .25), ((1, -1), .25), ((-1, 0), .5)]
mx = sum(p * s[0] for s, p in steps); my = sum(p * s[1] for s, p in steps)
cxx = sum(p * s[0] ** 2 for s, p in steps); cyy = sum(p * s[1] ** 2 for s, p in steps); cxy = sum(p * s[0] * s[1] for s, p in steps)
print("tilted drift", (mx, my), "covariance", [[cxx, cxy], [cxy, cyy]])
theta = math.atan2(1.0 / math.sqrt(cyy), 1.0 / math.sqrt(cxx))   # image of the diagonal direction (1,1) under diag(1/sqrt cxx, 1/sqrt cyy)
print("decorrelated wedge angle theta = %.15f, arctan(sqrt2) = %.15f" % (theta, math.atan(math.sqrt(2))))
alpha = 1 + math.pi / math.atan(math.sqrt(2))
# numerical exponent (floating DP with renormalisation)
N = 300
L = 4 * N + 2
A = np.zeros((L, L)); A[0, 0] = 1.0; logscale = 0.0; vals = {}
for step in range(1, 4 * N + 1):
    B = np.zeros_like(A)
    B[1:, 1:] += 0.25 * A[:-1, :-1]          # (1,1)
    B[1:, :-1] += 0.25 * A[:-1, 1:]          # (1,-1)
    B[:-1, :] += 0.5 * A[1:, :]              # (-1,0)
    x = np.arange(L)[:, None]; y = np.arange(L)[None, :]
    B[(y > x)] = 0.0
    s = B.sum(); B /= s; logscale += math.log(s); A = B
    if step % 4 == 0: vals[step // 4] = math.log(A[0, 0]) + logscale
est = []
for n in (100, 150, 200, 250, 300):
    h = n // 10
    est.append((n, -(vals[n] - vals[n - h]) / math.log(n / (n - h))))
print("local slope estimates of alpha:", ["n=%d: %.5f" % e for e in est], " conjectured %.11f" % alpha)
(n1, s1), (n2, s2) = est[-2], est[-1]
b = (s2 - s1) / (1 / n1 - 1 / n2)
print("Richardson (slope = alpha - b/n): alpha ~ %.5f" % (s2 + b / n2))
# irrationality of pi/theta: cos(2 theta) = -1/3 is not in {0, +-1/2, +-1}, so theta/pi is irrational (Niven)
assert abs(math.cos(2 * math.atan(math.sqrt(2))) + 1 / 3) < 1e-15
print("cos(2*theta) = -1/3, so theta/pi is irrational and alpha is irrational")
