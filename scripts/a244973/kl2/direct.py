from math import comb
from fractions import Fraction as Fr
def a(n): return sum((-1)**k*comb(n,k)**2*comb(2*k,k) for k in range(n+1))
def v(x,p):
    c=0
    while x%p==0: x//=p;c+=1
    return c
p=7
for n in [49,98,147,196]:
    d=a(p*n)-a(n); print('Sun p=7 n=%d: v=%d need %d'%(n,v(d,p),3*v(p*n,p)))
# KL_2 for general y: Phi(p^2 y) mod p^5
def H(n): return sum(Fr((-1)**k*comb(2*k,k),k*k) for k in range(1,n+1))
def vf(fr,p):
    n,d=fr.numerator,fr.denominator; vv=0
    if n==0: return 99
    while n%p==0: n//=p; vv+=1
    while d%p==0: d//=p; vv-=1
    return vv
for y in [1,2,3]:
    N=49*y; Phi=p*p*H(p*N)-H(N); print('Phi(49*%d) v='%y,vf(Phi,p))
