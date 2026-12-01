from sympy import symbols, legendre, series, Rational, binomial, primerange
from fractions import Fraction
from math import comb
def V(n):  # coeffs of P_n((1+x)/(1-x)) in y=x/(1-x): sum C(n,k)C(n+k,k) y^k
    return [comb(n,k)*comb(n+k,k) for k in range(n+1)]
def polmul(a,b,N):
    c=[0]*(N+1)
    for i,x in enumerate(a[:N+1]):
        if x:
            for j,y in enumerate(b[:N+1-i]): c[i+j]+=x*y
    return c
def polpow(a,e,N):
    # e may be negative; a[0]=1
    if e<0:
        inv=[0]*(N+1); inv[0]=1
        for m in range(1,N+1): inv[m]=-sum(a[k]*inv[m-k] for k in range(1,min(m,len(a)-1)+1))
        a=inv; e=-e
    r=[1]+[0]*N
    for _ in range(e): r=polmul(r,a,N)
    return r
def A(n,e,sign):
    # a(n)=sign^n [x^n] 1/(1-x) P_n((1+x)/(1-x))^e  = sign^n [y^n](1+y)^n V^e
    N=n; v=V(n); ve=polpow(v,e,N)
    s=sum(comb(n,n-j)*ve[j] for j in range(n+1))
    return sign**n*s
seqs={'A364116':(lambda n:n,1),'A364117':(lambda n:n+1,1),'A364301':(lambda n:-n,-1),'A364302':(lambda n:-n-1,-1)}
for name,(ef,sg) in seqs.items():
    print(name,[A(n,ef(n),sg) for n in range(6)])
for name,(ef,sg) in seqs.items():
    for p in primerange(3,40):
        ap=A(p,ef(p),sg); am=A(p-1,ef(p-1),sg)
        print(name,p,'a(p)-?:',[ (ap-t)%p**4==0 for t in (2*p-1,2*p+1,2*p+3)],[ (ap-t)%p**3==0 for t in (2*p-1,2*p+1,2*p+3)],'a(p-1)-1 mod p^3,p^4:',(am-1)%p**3==0,(am-1)%p**4==0)
