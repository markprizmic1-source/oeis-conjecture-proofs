# Checks for the A120778 / A141244 note (exact rationals, n < 300).
from fractions import Fraction as Fr
from math import comb
N = 600
C = [comb(2*k, k)//(k+1) for k in range(N)]
r, s = [], Fr(0)
for k in range(N//2):
    s += Fr(C[k], 4**k); r.append(s)
print('r(n) = 2 - C(2n+2,n+1)/2^(2n+1):', all(r[n] == 2 - Fr(comb(2*n+2, n+1), 2**(2*n+1)) for n in range(N//2)))
print('numerator of r(n) is odd:', all(r[n].numerator % 2 == 1 for n in range(N//2)))
c = [sum(Fr(C[k], 2*4**k) for k in range(0, m//2)) for m in range(N)]   # coefficients of (1-sqrt(1-x^2))/(1-x)
print('A141244(2n) = A141244(2n+1) = A120778(n-1):', all(c[2*n].numerator == c[2*n+1].numerator == r[n-1].numerator for n in range(1, N//2)))
a120778 = [1,5,11,93,193,793,1619,26333,53381,215955,436109,3518265,7088533]
a141244 = [0,0,1,1,5,5,11,11,93,93,193,193,793,793,1619,1619,26333,26333,53381,53381,215955,215955,436109,436109,3518265,3518265,7088533,7088533]
print('data A120778:', [r[n].numerator for n in range(len(a120778))] == a120778, ' data A141244:', [c[m].numerator for m in range(len(a141244))] == a141244)
dd = lambda n: Fr(4**n, comb(2*n, n))   # (2n)!!/(2n-1)!!
print('Hernandez: numerator - denominator of (2n)!!/(2n-1)!! = A120778(n-1):', all(dd(n).numerator - dd(n).denominator == r[n-1].numerator for n in range(1, N//2)))
