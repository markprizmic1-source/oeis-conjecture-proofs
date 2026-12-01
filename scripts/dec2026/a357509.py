from math import comb
from fractions import Fraction as F
def u(j,k,n): return k*k*(k-1)*comb(j*n,n)-j*j*(j-1)*comb(k*n,n)
for p,r in [(5,2),(5,3),(7,2),(7,3),(11,2),(13,2)]:
    res=[]
    for j,k in [(3,2),(5,2),(4,3),(7,5),(6,4)]:
        d=u(j,k,p**r)-u(j,k,p**(r-1))
        v=0
        while d%p==0 and d: d//=p; v+=1
        res.append((j,k,v>=3*r+3,v))
    print(p,r,res)
# lemma check: log ratio vs lambda_r*AB(A-B), via ratio-1-lambda*AB(A-B) mod p^(5r) (p>=7)
p,r=7,2; N=p**r
S2=sum(F(1,u*u) for u in range(1,N) if u%p)
lam=-F(N*N,2)*S2
M=p**(3*r+3)
for A,B in [(2,1),(3,1),(5,2)]:
    R=F(comb(A*N,B*N),comb(A*N//p,B*N//p))
    x=R-1-lam*A*B*(A-B)
    print(A,B,(x.numerator*pow(x.denominator,-1,M))%M)
