from fractions import Fraction as Fr
from math import comb
def vp(x,p):
    if x==0: return 99
    x=Fr(x); n,d=x.numerator,x.denominator; v=0
    while n%p==0: n//=p; v+=1
    while d%p==0: d//=p; v-=1
    return v
def Hn(n): return sum(Fr(1,s) for s in range(1,n+1))
def term(n,k): return Fr((-1)**k,k)*comb(n,k)*comb(n+k,k)*(Hn(n+k)-Hn(n-k))
for p in [7,11,13]:
    n=2*p-1
    I=sum(term(n,k) for k in range(1,p)); II=term(n,p); III=sum(term(n,k) for k in range(p+1,2*p))
    W=I+II+III
    print(p,'vI',vp(I,p),'vII',vp(II,p),'vIII',vp(III,p),'vW',vp(W,p))
