# Checks for the A136577 note: H-fractions (Han 2016) of S(x) = sum A136576(n+1) x^n and of P(x) = g.f. of A086616.
import sympy as sp
from fractions import Fraction as Fr
x = sp.symbols('x')
def run(D, F0, steps, label):
    def simp(p): return (sp.factor(sp.cancel(p[0])), sp.factor(sp.cancel(p[1])))
    def inv(p):
        a, b = p; den = sp.cancel(a*a - b*b*D); return simp((a/den, -b/den))
    def mul(p, q): return simp((p[0]*q[0] + p[1]*q[1]*D, p[0]*q[1] + p[1]*q[0]))
    F = [simp(F0)]
    ok = True
    for (k, v, u) in steps:
        cur = F[-1]
        ser = sp.series(cur[0] + cur[1]*sp.sqrt(D), x, 0, k+3).removeO()
        lead = [sp.Poly(ser, x).coeff_monomial(x**i) for i in range(k+1)]
        ok &= all(c == 0 for c in lead[:k]) and lead[k] == v          # F_j = v x^k (1 + ...)
        t = mul((sp.Integer(v)*x**k, 0), inv(cur))                     # v x^k / F_j
        ts = sp.series(t[0] + t[1]*sp.sqrt(D), x, 0, k+2).removeO()
        ok &= sp.expand(ts - (1 + u*x)) == 0 or sp.expand(sp.series(ts - 1 - u*x, x, 0, k+2).removeO()) == 0
        F.append(simp(((1 + u*x - t[0])/x**(k+2), -t[1]/x**(k+2))))
    period = all(sp.simplify(F[4][i] - F[1][i]) == 0 for i in range(2))
    print(label, ': steps consistent:', ok, '; F_4 = F_1 (period 3 from j = 1):', period)
    return ok and period
D1 = 1 + 4*x - 4*x**2
ok1 = run(D1, ((4*x**2 - 2*x - 1)/(8*x**3), 1/(8*x**3)),
          [(0, 1, 3), (0, 1, 3), (1, -4, 2 - 4*x), (0, -4, 3)], 'S = sum A136576(n+1) x^n')
D2 = 1 - 6*x + x**2
ok2 = run(D2, ((1 - x)/(2*x*(1 - x)), -1/(2*x*(1 - x))),
          [(0, 1, -3), (1, 4, -x - 4), (0, 4, -4), (0, 1, -4)], 'P = g.f. of A086616')
# Han's formula from the periodic data versus the closed form, and versus direct determinants
def han(kv, nmax):
    H = {}; s = [0]
    for (k, v) in kv: s.append(s[-1] + k + 1)
    for j in range(1, len(s)):
        eps = sum(kv[i][0]*(kv[i][0]+1)//2 for i in range(j))
        val = (-1)**eps
        for i in range(j): val *= Fr(kv[i][1])**(s[j] - s[i])
        H[s[j]] = val
    return [H.get(n, 0) if n > 0 else 1 for n in range(nmax)]
def closed(n): return 4**((n*n)//4)*[1, 1, 0, -1, -1, -1, 0, 1][n % 8]
kvS = [(0, 1)] + [[(0, 1), (1, -4), (0, -4)][(i-1) % 3] for i in range(1, 400)]
kvP = [(0, 1)] + [[(1, 4), (0, 4), (0, 1)][(i-1) % 3] for i in range(1, 400)]
HS = han(kvS, 400); HP = han(kvP, 400)
print('Han: H_{n+1}(S) = A136577(n) for n < 399:', all(HS[n+1] == closed(n) for n in range(399)))
print('Han: H_n(P) = A136577(n) for n < 400:', all(HP[n] == closed(n) for n in range(400)))
# direct determinants for small n
N = 40
from math import comb
S = sp.series((sp.sqrt(D1) + 4*x**2 - 2*x - 1)/(8*x**3), x, 0, N).removeO()
sc = [S.coeff(x, i) for i in range(N)]
Pc = [sum(comb(n+k+1, 2*k+1)*comb(2*k, k)//(k+1) for k in range(n+1)) for n in range(N)]
hank = lambda c, n: sp.Matrix(n, n, lambda i, j: c[i+j]).det() if n else 1
print('direct Hankel determinants agree (n <= 18):', all(hank(sc, n+1) == closed(n) and hank(Pc, n) == closed(n) for n in range(18)))
print('data A136576(1..):', sc[:8] == [1, -3, 10, -36, 136, -532, 2136, -8752], ' A086616:', Pc[:8] == [1, 3, 9, 31, 121, 515, 2321, 10879])
print('A136577 data:', [closed(n) for n in range(11)] == [1, 1, 0, -16, -256, -4096, 0, 16777216, 4294967296, 1099511627776, 0])
