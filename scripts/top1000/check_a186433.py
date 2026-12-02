"""A186433 = inverse of A186432 (T(n,k) = n!_S/(k!_S (n-k)!_S), S = squares); Bala's conjectural e.g.f. of row polynomials."""
import sympy as sp
from math import comb, factorial
def ok(n, c): print(('PASS ' if c else 'FAIL ') + n)
N = 11
def fS(n): return 1 if n == 0 else factorial(2*n)//2
T = sp.Matrix(N, N, lambda n, k: fS(n)//(fS(k)*fS(n-k)) if k <= n else 0)
ok('A186432 data', [T[n, k] for n in range(6) for k in range(n+1)][:21] == [1,1,1,1,12,1,1,30,30,1,1,56,140,56,1,1,90,420,420,90,1])
R = T.inv()
u, z = sp.symbols('u z')
E = sp.Rational(1, 2) + sp.Rational(1, 2)*(2*sp.cosh(sp.sqrt(u)*z) - 1)/(2*sp.cosh(z) - 1)
s = sp.expand(sp.series(E, z, 0, 2*N).removeO())
okk = True
for n in range(N):
    rowpoly = sp.expand(s.coeff(z, 2*n)*factorial(2*n))
    if sp.expand(rowpoly - sum(R[n, k]*u**k for k in range(n+1))) != 0: okk = False; print('mismatch row', n)
ok('Bala e.g.f. = row polynomials of the inverse, n <= 10', okk)
