"""Rigorous evaluation of L'''(J,1) for J = Jac X0dyn(6) (Stoll's genus-4 curve), and
functional-equation tests.  Needs: python-flint (Arb), cypari2, and the output of count_fp.c.

    gcc -O2 -o count_fp count_fp.c && ./count_fp 60000 > N1_upto_60000.txt
    python3 lvalue.py

Conventions.  L(J,s) = sum a_n n^{-s}, centre s = 1.  A = sqrt(N)/(2 pi)^4 with N = 4*8029187,
Lambda(s) = A^s Gamma(s)^4 L(J,s) = eps Lambda(2-s).  With eps = -1:
    Lambda'''(1) = 12 sum a_n F_4(A/n),  Lambda'(1) = 2 sum a_n F_2(A/n),
    F_m(X) = (1/2 pi i) int_{(2)} Gamma(z)^4 X^z (z-1)^{-m} dz  (sum of residues at z = 1, 0, -1, ...).
"""
import json, math, time
import cypari2
from flint import arb, acb, ctx

ctx.prec = 320
M = 60000
P0 = 8029187

# ---------- point counts ----------
N1 = {int(a): int(b) for a, b in (l.split() for l in open('N1_upto_60000.txt'))}
assert all(abs(p + 1 - n) <= 8 * math.sqrt(p) for p, n in N1.items())
pari = cypari2.Pari(); pari.allocatemem(2 * 10**9)
pari("cntq(p,k)=my(q=p^k,g=ffgen(ffinit(p,k),'a),N=3,B=vector(k,j,g^(j-1)));"
     "forvec(c=vector(k,j,[0,p-1]),my(w=sum(j=1,k,c[j]*B[j])+0*g,a3=w^3+w^2,a2=-(5*w^2+w+1),"
     "a1=-w^3+2*w^2+7*w,a0=w^2-2*w-3,f);if(a3!=0,f=a3*'x^3+a2*'x^2+a1*'x+a0,N+=1;f=a2*'x^2+a1*'x+a0);"
     "if(f!=0&&poldegree(f)>0,my(F=factor(f)[,1]);N+=sum(j=1,#F,poldegree(F[j])==1)));N")
cnt = lambda p, k: int(pari('cntq(%d,%d)' % (p, k)))
assert all(cnt(p, 1) == N1[p] for p in N1 if p <= 150)

def kmax(p):
    k = 0
    while p ** (k + 1) <= M: k += 1
    return k
Nk = {p: [N1[p]] + [cnt(p, k) for k in range(2, min(4, kmax(p)) + 1)] for p in sorted(N1) if kmax(p) >= 2}

def inv_series(P, n):
    h = [1] + [0] * n
    for j in range(1, n + 1): h[j] = -sum(P[i] * h[j - i] for i in range(1, min(j, len(P) - 1) + 1))
    return h
def full_P(p, Ns):
    s = [p ** (k + 1) + 1 - Ns[k] for k in range(4)]; e = [1]
    for j in range(1, 5): e.append(sum((-1) ** (i - 1) * e[j - i] * s[i - 1] for i in range(1, j + 1)) // j)
    c = [(-1) ** j * e[j] for j in range(5)]
    return c + [p ** (4 - j) * c[j] for j in (3, 2, 1, 0)]
def polymul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] += x * y
    return r
assert full_P(5, Nk[5]) == [1, 3, 6, 6, -8, 30, 150, 375, 625]          # Stoll, proof of Lemma 2
assert full_P(7, Nk[7]) == [1, 7, 28, 94, 276, 658, 1372, 2401, 2401]

P2 = polymul(polymul([1, 1, 2], [1, 1, 2]), polymul([1, 1], [1, 1]))     # Stoll, Lemma 1
apk = {2: inv_series(P2, kmax(2))}
for p in N1:
    km = kmax(p)
    if p in Nk and len(Nk[p]) == 4: apk[p] = inv_series(full_P(p, Nk[p]), km)
    elif p in Nk:
        s = [p ** (k + 1) + 1 - Nk[p][k] for k in range(len(Nk[p]))]; h = [1]
        for j in range(1, km + 1): h.append(sum(s[i - 1] * h[j - i] for i in range(1, j + 1)) // j)
        apk[p] = h
    else: apk[p] = [1, p + 1 - N1[p]]
spf = list(range(M + 1))
for i in range(2, int(M ** .5) + 1):
    if spf[i] == i:
        for j in range(i * i, M + 1, i):
            if spf[j] == j: spf[j] = i
def coefficients(ap):
    a = [0] * (M + 1); a[1] = 1
    for n in range(2, M + 1):
        p = spf[n]; m = n; e = 0
        while m % p == 0: m //= p; e += 1
        a[n] = ap[p][e] * a[m]
    return a
a = coefficients(apk)
print('a_1..a_12:', a[1:13])

# ---------- kernels by residues ----------
L = 4
def smul(x, y): return [sum((x[i] * y[j - i] for i in range(j + 1)), arb(0)) for j in range(L)]
g = arb.const_euler()
lg = [arb(0), -g] + [(-1) ** k * arb(k).zeta() / k for k in range(2, L)]
G1 = [arb(1)] + [arb(0)] * (L - 1)                       # Taylor series of Gamma(1+t)
for n in range(1, L): G1[n] = sum((k * lg[k] * G1[n - k] for k in range(1, n + 1)), arb(0)) / n
G4 = smul(smul(G1, G1), smul(G1, G1))
def invlin(c, m):                                         # series of (t - c)^(-m)
    base = [-(arb(1) / c) ** (n + 1) for n in range(L)]; r = [arb(1)] + [arb(0)] * (L - 1)
    for _ in range(m): r = smul(r, base)
    return r
K = 80
Q = [G4]                                                  # Gamma(-k+t)^4 = t^-4 Q_k(t)
for k in range(1, K + 1): Q.append(smul(Q[-1], invlin(arb(k), 4)))
Pk = [arb(1)]
for k in range(1, K + 2): Pk.append(Pk[-1] * (arb(k) - arb(0.5)))

def make_F(m):
    R = [smul(Q[k], invlin(arb(k + 1), m)) for k in range(K + 1)]
    def F(X):
        assert X * (arb(K) + 0.5) ** 4 > 2
        lX = X.log(); pw = [arb(1), lX, lX * lX / 2, lX * lX * lX / 6]
        r = X * sum((G4[m - 1 - i] * pw[i] for i in range(m)), arb(0))
        Xi = 1 / X; Xk = arb(1)
        for k in range(K + 1):
            r += Xk * sum((R[k][3 - i] * pw[i] for i in range(4)), arb(0)); Xk *= Xi
        b = Xk * 8 * arb.pi() ** 2 * abs(lX).exp() / (Pk[K + 1] ** 4 * (arb(K) + 1.5) ** m)
        return r + arb(0, (2 * b).upper())
    return F
F2, F4 = make_F(2), make_F(4)

def phi(x):                                               # inverse Mellin transform of Gamma(s)^4
    assert x < (arb(K) + 0.5) ** 4 / 2
    lx = x.log(); pw = [arb(1), -lx, lx * lx / 2, -lx * lx * lx / 6]
    r = arb(0); xk = arb(1)
    for k in range(K + 1):
        r += xk * sum((Q[k][3 - i] * pw[i] for i in range(4)), arb(0)); xk *= x
    b = xk * 8 * arb.pi() ** 2 * abs(lx).exp() / Pk[K + 1] ** 4
    return r + arb(0, (2 * b).upper())

def F4_integral(X):                                       # independent check
    f = lambda z, an: z.gamma() ** 4 * acb(X) ** z / (z - 1) ** 4
    return (acb.integral(f, acb(2, -60), acb(2, 60)) / (2 * acb.pi() * acb(0, 1))).real

def best_tail(expr):
    return min((expr(arb(c)) for c in range(6, 60)), key=lambda t: t.upper())

N = 4 * P0
A = arb(N).sqrt() / (2 * arb.pi()) ** 4
for X in (A, A / 7, A / 300):
    print('F4 at X=%s: residues %s, integral %s' % (X.str(8), F4(X).str(15), F4_integral(X).str(15)))

S2 = arb(0); S4 = arb(0)
for n in range(1, M + 1):
    if a[n]: S2 += a[n] * F2(A / n); S4 += a[n] * F4(A / n)
# tail: |a_n| <= d_8(n) sqrt(n);  |F_m(X)| <= X^c Gamma(c)^4 c / (4 (c-1)^m)
for m, Sname in ((2, 'S2'), (4, 'S4')):
    tb = best_tail(lambda c: c.gamma() ** 4 * c / (4 * (c - 1) ** m) * A ** c * arb(2).zeta() ** 8 * arb(M) ** (arb(2.5) - c))
    if m == 2: S2 += arb(0, tb.upper())
    else: S4 += arb(0, tb.upper())
Lam1 = 2 * S2; Lam3 = 12 * S4
print("Lambda'(1)     =", Lam1.str(12))
print("Lambda'''(1)   =", Lam3.str(20))
print("Lambda'''(1)/A =", (Lam3 / A).str(20), "  (= L'''(J,1) when ord_{s=1} L(J,s) >= 3)")
print("Lambda'''(1) > 0 certified:", bool(Lam3 > 0))

# ---------- functional-equation tests ----------
def theta(t, coef, Nmax):
    s = arb(0)
    for n in range(1, Nmax + 1):
        if coef[n]: s += coef[n] * phi(t * n)
    tb = best_tail(lambda c: c.gamma() ** 4 * c / 4 * t ** (-c) * arb(2).zeta() ** 8 * arb(Nmax) ** (arb(1.5) - c))
    return s + arb(0, tb.upper())
def fe_defect(Ncond, coef, eps, lam=arb('1.2'), Nmax=M):
    Av = arb(Ncond).sqrt() / (2 * arb.pi()) ** 4
    return theta(lam / Av, coef, Nmax) - eps * theta(1 / (lam * Av), coef, Nmax) / lam ** 2
print('FE defect, N=4p, eps=-1:', fe_defect(N, a, -1).str(8))
print('FE defect, N=4p, eps=+1:', fe_defect(N, a, +1).str(8))
for e2 in (0, 1, 3, 4, 5, 6):
    for eps in (-1, 1):
        d = fe_defect(2 ** e2 * P0, a, eps)
        print('N=2^%d p, eps=%+d: defect %s, excludes 0: %s' % (e2, eps, d.str(6), not d.contains(0)))
for name, P2alt in [('(1+T+2T^2)^2(1-T)^2', polymul(polymul([1, 1, 2], [1, 1, 2]), polymul([1, -1], [1, -1]))),
                    ('(1+T+2T^2)^2', polymul([1, 1, 2], [1, 1, 2])),
                    ('(1+T+2T^2)^2(1-T^2)', polymul(polymul([1, 1, 2], [1, 1, 2]), [1, 0, -1]))]:
    ap = dict(apk); ap[2] = inv_series(P2alt, kmax(2)); b = coefficients(ap)
    for eps in (-1, 1):
        d = fe_defect(N, b, eps)
        print('2-factor %s, eps=%+d: defect %s, excludes 0: %s' % (name, eps, d.str(6), not d.contains(0)))
