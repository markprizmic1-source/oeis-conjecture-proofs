# A284753: positions a(n) of 1 in the fixed point x of mu: 0 -> 01, 1 -> 0001.  Conjecture: -2 < n*r - a(n) < 3, r = 1+sqrt(3).
# D(w) = |w|/r - |w|_1 satisfies D(mu(w)) = lam*D(w), lam = 1 - sqrt(3) (left eigenvector of the incidence matrix).
# n*r - a(n) = -r * D(P) for the prefix P of x ending at the n-th 1.  The exact sup/inf of D over prefixes of mu^k(c)
# that end in 1 obey a finite recursion; they are monotone in k and converge geometrically (|lam| < 1), with an
# explicit tail bound, giving the exact range of n*r - a(n).
import mpmath as mp
mp.mp.dps = 50
r = 1 + mp.sqrt(3); f1 = 1 / r; lam = 1 - mp.sqrt(3)
mu = {'0': '01', '1': '0001'}
Dl = {'0': f1, '1': f1 - 1}                     # D of single letters
NEG, POS = -mp.inf, mp.inf
# level 0: prefixes of the one-letter word c that end in '1'
Mx = {c: (Dl[c] if c == '1' else NEG) for c in '01'}
Mn = {c: (Dl[c] if c == '1' else POS) for c in '01'}
hist = []
for k in range(1, 260):
    scale = lam ** (k - 1)                      # D(mu^(k-1)(c)) = scale * D(c)
    nMx, nMn = {}, {}
    for c in '01':
        acc = mp.mpf(0); best, worst = NEG, POS
        for ch in mu[c]:
            best = max(best, acc + Mx[ch]); worst = min(worst, acc + Mn[ch])
            acc += scale * Dl[ch]
        nMx[c], nMn[c] = best, worst
    Mx, Mn = nMx, nMn
    hist.append((k, Mx['0'], Mn['0']))
# x = lim mu^k(0); every prefix of x ending in 1 is a prefix of mu^k(0) for k large, and conversely.
supD, infD = Mx['0'], min(Mn.values())   # upper bound: min over all letters (a long prefix ends in a prefix of mu^k(c), any c)
# tail: one more level changes the values by at most 3*f1*|lam|^k/(1-|lam|); at k = 259 this is < 1e-33
tail = 3 * f1 * abs(lam) ** 259 / (1 - abs(lam))
print('sup of n*r - a(n) =', mp.nstr(-r * infD, 30), ' (conjectured bound 3)')
print('inf of n*r - a(n) =', mp.nstr(-r * supD, 30), ' (conjectured bound -2)')
print('tail bound on these values:', mp.nstr(r * tail, 5))
assert -r * infD + r * tail < 3   # upper bound with margin; the lower bound is exact (see the induction below)
# brute-force comparison on a long prefix
w = '0'
while len(w) < 3_000_000: w = ''.join(mu[c] for c in w)
n = 0; lo = hi = None
for L, ch in enumerate(w, 1):
    if ch == '1':
        n += 1; v = n * float(r) - L
        lo = v if lo is None or v < lo else lo; hi = v if hi is None or v > hi else hi
print('brute force for n <=', n, ': min', lo, ' max', hi)

# ---------- exact induction for the lower bound (sup of D is 2/r, never attained) ----------
import sympy as sp
s3 = sp.sqrt(3); R_ = 1 + s3; F1 = sp.radsimp(1 / R_); LAM = 1 - s3
def closed0(k): return 2 / R_ - LAM ** (2 * (k // 2))
def closed1(k): return 2 / R_ - (LAM ** (k - 2) if k % 2 == 0 else (2 - s3) * LAM ** (k - 1))
L = sp.symbols('L')   # L = lam^k
def as_coeff(expr, k):
    # rewrite lam^(k+e) as L*lam^e and return coefficient c in expr = 2/r + c*L
    e = sp.expand(expr)
    return sp.radsimp(sp.expand((e - 2 / R_)))
ok = True
for parity in (0, 1):
    # symbolic: closed forms at level k with L = lam^k
    if parity == 0:
        M0 = 2 / R_ - L                       # k even: lam^(2*floor(k/2)) = lam^k
        M1 = 2 / R_ - L / LAM ** 2            # k even: lam^(k-2)
    else:
        M0 = 2 / R_ - L / LAM                 # k odd: lam^(k-1)
        M1 = 2 / R_ - (2 - s3) * L / LAM      # k odd: (2-sqrt3) lam^(k-1)
    D0, D1 = F1, F1 - 1
    opts0 = [M0, L * D0 + M1]                                  # mu(0) = 01
    opts1 = [M0, L * D0 + M0, 2 * L * D0 + M0, 3 * L * D0 + M1]  # mu(1) = 0001
    # targets at level k+1
    if parity == 0:   # k+1 odd
        T0 = 2 / R_ - L                       # lam^(2*floor((k+1)/2)) = lam^k
        T1 = 2 / R_ - (2 - s3) * L            # (2-sqrt3) lam^k
    else:             # k+1 even
        T0 = 2 / R_ - L * LAM                 # lam^(k+1)
        T1 = 2 / R_ - L / LAM                 # lam^(k-1)
    for opts, T in ((opts0, T0), (opts1, T1)):
        cs = [sp.radsimp(sp.expand(sp.diff(o, L))) for o in opts]     # each option = 2/r + c*L
        assert all(sp.simplify(sp.expand(o - (2 / R_ + c * L))) == 0 for o, c in zip(opts, cs))
        cT = sp.radsimp(sp.expand(sp.diff(T, L)))
        # L > 0 for k even, L < 0 for k odd: max picks largest c (even) or smallest c (odd)
        pick = max(cs, key=lambda c: float(c)) if parity == 0 else min(cs, key=lambda c: float(c))
        ok &= sp.simplify(pick - cT) == 0
print('induction step for the closed forms of the maxima holds for both parities:', ok)
# base: direct values at k = 1, 2 (from the recursion above, recomputed exactly)
def Mxk(kmax):
    M = [{'0': None, '1': F1 - 1}]
    for k in range(1, kmax + 1):
        sc = LAM ** (k - 1); nM = {}
        for c in '01':
            acc = 0; best = None
            for x_ in mu[c]:
                if M[k - 1][x_] is not None:
                    v = sp.expand(acc + M[k - 1][x_]); best = v if best is None or float(v) > float(best) else best
                acc = acc + sc * (F1 if x_ == '0' else F1 - 1)
            nM[c] = best
        M.append(nM)
    return M
M = Mxk(4)
print('base cases:', [sp.simplify(M[k]['0'] - closed0(k)) == 0 and sp.simplify(M[k]['1'] - closed1(k)) == 0 for k in (1, 2, 3, 4)])
