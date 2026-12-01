from math import comb
from fractions import Fraction as F
from sympy import primerange
def B(n): return sum(comb(n,k)**2*comb(n+k,k) for k in range(n+1))
def S(k,x): return sum(comb(k,j)*comb(x,j)*comb(x+j,j) for j in range(k+1))
def a(n): 
    t=sum((2*k+1)*S(k,n)**2 for k in range(n)); assert t%(n*n)==0; return t//(n*n)
def vh(n): return F((n+10)*B(n)**2-(11*n+5)*B(n)*B(n-1)-n*B(n-1)**2,25*(n+1))
assert all(a(n)==vh(n) for n in range(1,120))
print("van Hoeij identity verified for 1<=n<120")
print("a(p-1) mod p^3 == 1 failures:",[p for p in primerange(5,120) if (a(p-1)-1)%p**3])
