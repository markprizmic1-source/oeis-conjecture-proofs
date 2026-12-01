from fractions import Fraction as Fr
from math import comb, factorial
def t(a,b,j): return comb(a+j,2*j)*comb(2*j,j)**2*comb(b+j,2*j) if j>=0 else 0
def G(x,y,j):
    # -2(x+y) j^4 C(x+j,2j) C(2j,j)^2 * (y-1+j)!/((2j)!(y-j)!) / (x+j), with 1/(negative)! = 0
    if j==0 or y-j<0 or x-j<0: return Fr(0)
    return Fr(-2*(x+y)*j**4*comb(x+j,2*j)*comb(2*j,j)**2*factorial(y-1+j), factorial(2*j)*factorial(y-j)*(x+j))
ok=True
for x in range(1,12):
  for y in range(1,12):
    K=(x+y)*(x*x+x*y+y*y)
    for j in range(0,max(x,y)+3):
      Fj=x**3*t(x-1,y-1,j)+y**3*t(x,y,j)-K*t(x,y-1,j)
      if G(x,y,j+1)-G(x,y,j)!=Fj: ok=False; print('fail',x,y,j)
print('telescoping verified' if ok else 'FAIL')
