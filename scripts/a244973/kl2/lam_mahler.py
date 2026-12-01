# Compute Lambda = L(f1)+L(f2) via Mahler expansion, L(C(j,r)) = (-1)^r C(2r,r)/5^r.
# f1(j) = (C(2pj,pj)/C(2j,j) - 1)/j^2 , f2(j) = p^2 * sum_{i=1}^{p-1} (-1)^i c(pj+i)/C(2j,j), c(k)=C(2k,k)/k^2.
import sys
from fractions import Fraction as Fr
from math import comb
from sympy import primerange
def vp(fr,p):
    if fr==0: return 10**9
    n,d=fr.numerator,fr.denominator; v=0
    while n%p==0: n//=p; v+=1
    while d%p==0: d//=p; v-=1
    return v
def c(k): return Fr(comb(2*k,k),k*k)
def run(p,R):
    f=[]
    for j in range(R+1):
        f1 = Fr(0) if j==0 else (Fr(comb(2*p*j,p*j),comb(2*j,j))-1)/(j*j)
        f2 = p*p*sum((-1)**i*c(p*j+i) for i in range(1,p))/comb(2*j,j)
        f.append(f1+f2)
    lam=Fr(0); vs=[]
    for r in range(R+1):
        d=sum((-1)**(r-i)*comb(r,i)*f[i] for i in range(r+1))
        vs.append(vp(d,p))
        lam+=d*Fr((-1)**r*comb(2*r,r),5**r)
    return lam,vs
if __name__=='__main__':
    R=int(sys.argv[1]); pmax=int(sys.argv[2])
    for p in primerange(7,pmax):
        lam,vs=run(p,R)
        print(p,'v(Lambda_R)=',vp(lam,p),' v(Delta^r f(0)) r=0..:',vs[:12],'... last',vs[-3:])
