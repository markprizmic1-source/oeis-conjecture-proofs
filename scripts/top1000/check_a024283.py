"""A024283: Bala's continued fraction x/(1+x-9x/(1-8x/(1+x-25x/(1-24x/...)))) vs the e.g.f. (1/2)tan^2."""
from fractions import Fraction as Fr
from math import factorial
import sympy as sp
from sfrac import jfrac, sfrac
from ps import mul, inv
def ok(n, c): print(('PASS ' if c else 'FAIL ') + n)
N = 26
x = sp.symbols('x')
ts = sp.series(sp.tan(x), x, 0, 2*N+4).removeO()
T = [int(ts.coeff(x, 2*n+1)*factorial(2*n+1)) for n in range(N+2)]     # tangent numbers T_{2n+1}
ok('tangent numbers: S-fraction alpha_k = k(k+1)', sfrac([Fr(t) for t in T[:N]]) == [Fr(k*(k+1)) for k in range(1, N)])
G = [Fr(T[n+1], 2) for n in range(N)]        # G = sum_{n>=1} a(n) x^{n-1}, a(n) = T_{2n+1}/2
B, L = jfrac(G)
ok('G: J-fraction b_n = 8(n+1)^2, l_n = 4n(n+1)(2n+1)^2', B == [Fr(8*(n+1)**2) for n in range(len(B))] and L == [Fr(4*n*(n+1)*(2*n+1)**2) for n in range(1, len(L)+1)])
M = N
val = [Fr(1)] + [Fr(0)]*(M-1)
seq = []
for j in range(1, 14): seq += [('plus', (2*j+1)**2), ('one', 4*j*(j+1))]
for kind, c in reversed(seq):
    t = mul([Fr(0), Fr(c)] + [Fr(0)]*(M-2), inv(val, M), M)
    base = [Fr(1), Fr(1) if kind == 'plus' else Fr(0)] + [Fr(0)]*(M-2)
    val = [base[i] - t[i] for i in range(M)]
ok('Bala CF = G to 26 terms', inv(val, M) == G)
