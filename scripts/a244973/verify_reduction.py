from fractions import Fraction as Fr
from math import comb
def vp(x,p):
    if x==0: return 999
    if isinstance(x,Fr): return vp(x.numerator,p)-vp(x.denominator,p)
    v=0
    while x%p==0: x//=p; v+=1
    return v
a=lambda n: sum((-1)**k*comb(n,k)**2*comb(2*k,k) for k in range(n+1))
c=lambda k: Fr(comb(2*k,k),k*k)
def F(q,p): return c(q+1)+p*p*sum((-1)**i*c(p*q+i) for i in range(1,p+1))
def H(n): return sum(Fr((-1)**k*comb(2*k,k),k*k) for k in range(1,n+1))
ok=True
for p in [7,11]:
    for N in [1,2,3,4,p,2*p,3*p]+([p*p] if p==7 else []):
        D=a(p*N)-a(N)
        R=N*N*sum((-1)**q*comb(N-1,q)**2*F(q,p) for q in range(N))
        d=vp(D-R,p); need=3+3*vp(N,p)
        print(p,N,'v(D-R)=',d,'need',need,'v(D)=',vp(D,p), 'OK' if d>=need else 'FAIL')
        ok&= d>=need
    # Bl identity
    Phi=lambda x: p*p*H(p*x)-H(x)
    for t in [0,1]:
        for Q in [0,1,2]:
            Bl=sum((-1)**u*F(p**t*Q+u,p) for u in range(p**t))
            rhs=(-1)**Q*(Phi(p**t*(Q+1))-Phi(p**t*Q))
            assert Bl==rhs, (p,t,Q)
print('Bl identity exact; reduction ok:',ok)
