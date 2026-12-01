# Test lemma: for f analytic with nonconstant coeffs in p^3 Z_p, sum_{j<N} t_j f(j) == L(f) M0(N) mod p^3 N.
from fractions import Fraction as Fr
from math import comb
def vp(fr,p):
    if fr==0: return 99
    n,d=fr.numerator,fr.denominator; v=0
    while n%p==0: n//=p; v+=1
    while d%p==0: d//=p; v-=1
    return v
p=7
f=lambda j: Fr(5,1)+Fr(p**3,1+p*j)+Fr(p**3*j*j,1-2*p*j)   # nonconst coeffs in p^3 (actually p^4)
R=40
vals=[f(j) for j in range(R+1)]
L=sum(sum((-1)**(r-i)*comb(r,i)*vals[i] for i in range(r+1))*Fr((-1)**r*comb(2*r,r),5**r) for r in range(R+1))
t=lambda j:(-1)**j*comb(2*j,j)
bad=0
for N in list(range(1,60))+[49,98,147,343]:
    S=sum(t(j)*f(j) for j in range(N)); M0=sum(t(j) for j in range(N))
    need=3+vp(Fr(N),p)
    if vp(S-L*M0,p)<need: bad+=1; print('fail',N,vp(S-L*M0,p),need)
print('v(L)=',vp(L,p),'failures',bad)
