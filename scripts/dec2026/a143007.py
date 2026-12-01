from fractions import Fraction as Fr
from math import comb
from functools import lru_cache
@lru_cache(None)
def T(n,k): return sum(comb(n+j,2*j)*comb(2*j,j)**2*comb(k+j,2*j) for j in range(n+1))
def H3(n): return sum(Fr(1,j**3) for j in range(1,n+1))
@lru_cache(None)
def F(x,y): return H3(x)+sum(Fr(1,j**3*T(x,j-1)*T(x,j)) for j in range(1,y+1))
okc=all(F(x,y)-F(x-1,y)==Fr(1,x**3*T(x-1,y)*T(x,y)) for x in range(1,9) for y in range(0,9))
print('column step identity:',okc)
ok3=all(x**3*T(x-1,y-1)+y**3*T(x,y)==(x+y)*(x*x+x*y+y*y)*T(x,y-1) for x in range(1,9) for y in range(1,9))
print('3-term relation:',ok3)
# direct check of Bala's claim partial sums against F
ok=all(F(n,n+k)-F(n-1,n-1+k)==Fr((2*n+k)*(3*n*n+3*n*k+k*k),n**3*(n+k)**3*T(n-1,n+k-1)*T(n,n+k)) for n in range(1,9) for k in range(0,8))
print('diagonal step:',ok)
