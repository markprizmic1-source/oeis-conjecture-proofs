"""Checks for top1000 batch 7: A038505, A154146."""
from math import comb, isqrt
from ps import ratfun
def ok(n, c): print(('PASS ' if c else 'FAIL ') + n)
S = lambda r, n: sum(comb(n, k) for k in range(r, n+1, 4))
im = lambda n: ((1+1j)**n).imag
A009545 = [round(((1+1j)**n).imag) for n in range(60)]
ok('A038505 conj: 2a(n+2) = A038504(n+2) + A000749(n+2) + 2 A009545(n)', all(2*S(2, n+2) == S(1, n+2) + S(3, n+2) + 2*A009545[n] for n in range(58)))
ok('A000749 = S_3 (recurrence check)', all(S(3, n) == 4*S(3, n-1) - 6*S(3, n-2) + 4*S(3, n-3) for n in range(4, 60)) and [S(3, n) for n in range(4)] == [0, 0, 0, 1])
# A154146
ks = [k for k in range(0, 10**7) if isqrt(16 + k*(k+1)//2)**2 == 16 + k*(k+1)//2]
ok('A154146 data', ks[:9] == [0, 14, 17, 87, 104, 510, 609, 2975, 3552])
num = [0, 0, -14, -3, 14, 1]; den = [1, -1, -6, 6, 1, -1]   # (x-1)(x^2-2x-1)(x^2+2x-1) expanded
import sympy as sp
x = sp.symbols('x')
d = sp.Poly(sp.expand((x-1)*(x**2-2*x-1)*(x**2+2*x-1)), x).all_coeffs()[::-1]
g = ratfun(num, [int(c) for c in d], 40)
ok(f'A154146 g.f. matches all {len(ks)} terms below 10^7', g[1:len(ks)+1] == ks)
print(g[:10], ks[:10])
