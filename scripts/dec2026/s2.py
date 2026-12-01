from math import comb
from fractions import Fraction as F
def S(n,m,e): return sum(comb(n+k-1,k)**e for k in range(m*n+1)) if n>0 else 1
def lam(p,r):
    N=p**r; return -F(N*N,2)*sum(F(1,u*u) for u in range(1,N) if u%p)
def modp(x,p,M):
    return (x.numerator*pow(x.denominator,-1,M))%M
for e in (2,3):
  for m in (1,2,3):
    out=[]
    for p,r in [(7,1),(11,1),(13,1),(7,2)]:
        N=p**r
        a=S(N,m,e); b=S(N//p,m,e) if r>1 else S(1,m,e)
        R=F(a,b)-1
        L=lam(p,r)
        q=R/L
        out.append((p,r,modp(q,p,p**2) if q.denominator%p else 'den'))
    print('e',e,'m',m, out, 'S(1)=',S(1,m,e))
