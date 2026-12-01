# Calibrate: Lambda_s = lim Phi_s(p^t)/M0(p^t), Phi_s(N)=p^s H_s(pN)-H_s(N), H_s(N)=sum_{k<=N} t_k/k^s, t_k=(-1)^k C(2k,k)
# Prediction (s=1): Lambda_1 = -2*(5/p)*(p-(5/p))*sqrt5*log_p(phi)  [sqrt5=2phi-1]
import sys
from functools import lru_cache
from sympy import legendre_symbol
def run(p,t,s,K):
    S=s*(t+2)+2
    MM=p**(K+S)
    N=p**(t+1)
    u=[1]*(2*N+1); e=[0]*(2*N+1)
    for x in range(1,2*N+1):
        y=x; v=0
        while y%p==0: y//=p; v+=1
        e[x]=e[x-1]+v; u[x]=u[x-1]*(x if v==0 else 1)%MM
    @lru_cache(None)
    def U(x):
        if x==0: return 1
        return u[x]*U(x//p)%MM
    def c(k):
        y=k; vk=0
        while y%p==0: y//=p; vk+=1
        E=e[2*k]-2*e[k]-s*vk+S
        assert E>=0
        unit=U(2*k)*pow(U(k)*U(k)*pow(y,s,MM)%MM,-1,MM)%MM
        return ((-1)**k)*pow(p,E,MM)*unit%MM
    tot=0
    for k in range(1,N+1): tot+=p**s*c(k)
    for j in range(1,N//p+1): tot-=c(j)
    tot%=MM
    assert tot%p**S==0
    Phi=(tot//p**S)%p**K
    # M0(p^t)=sum_{j<p^t} t_j
    M0=0
    for j in range(0,N//p):
        y=j
        M0+=((-1)**j)*pow(p,e[2*j]-2*e[j],p**K)*U(2*j)*pow(U(j)*U(j),-1,p**K)
    M0%=p**K
    return Phi*pow(M0,-1,p**K)%p**K
# arithmetic in Z/p^K[sqrt5]
def mul(a,b,m): return ((a[0]*b[0]+5*a[1]*b[1])%m,(a[0]*b[1]+a[1]*b[0])%m)
def pw(a,n,m):
    r=(1,0)
    while n:
        if n&1: r=mul(r,a,m)
        a=mul(a,a,m); n>>=1
    return r
def logp(a,p,K):  # a = 1 + p*z, log(1+x)=sum (-1)^{n+1} x^n/n, work mod p^(K+10)
    m=p**(K+12)
    x=((a[0]-1)%m,a[1]%m)
    r=(0,0); xn=(1,0)
    from fractions import Fraction
    res=[Fraction(0),Fraction(0)]
    xn=(1,0)
    for n in range(1,4*K+40):
        xn=mul(xn,x,m)
        res[0]+=Fraction((-1)**(n+1)*xn[0],n); res[1]+=Fraction((-1)**(n+1)*xn[1],n)
    return res
def pred(p,K):
    ls=legendre_symbol(5,p)
    m=p**(K+12)
    inv2=pow(2,-1,m)
    phi=(inv2,inv2)  # (1+sqrt5)/2
    Q=p*p-1
    a=pw(phi,Q,m)
    L=logp(a,p,K)  # log(phi^Q)
    from fractions import Fraction
    # log phi = L/Q ; sqrt5*log phi = (5*L1 + L0*sqrt5)/Q
    r0=Fraction(5)*L[1]/Q; r1=L[0]/Q
    mod=p**K
    def red(fr): return fr.numerator*pow(fr.denominator,-1,mod)%mod
    val=-2*ls*(p-ls)
    return (red(r0)*val%mod, red(r1)*val%mod)
p=int(sys.argv[1]); K=int(sys.argv[2])
print('pred (rational part, sqrt5 part):',pred(p,K))
for t in range(1,int(sys.argv[3])+1):
    print('t',t,'Lambda_1 ~',run(p,t,1,K),' Lambda_2 ~',run(p,t,2,K))
