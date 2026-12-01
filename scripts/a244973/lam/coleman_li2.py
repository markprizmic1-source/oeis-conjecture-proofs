# Coleman p-adic Li_2 at z0 = phi^{-2} (p with (5/p)=1, so phi in Z_p), check Li2(z0) + log_p(phi)^2 == 0.
import sys
from math import comb
from sympy import sqrt_mod
from sympy.functions.combinatorial.numbers import stirling
p=int(sys.argv[1]); M=int(sys.argv[2])          # target precision p^M
W=M+40; m=p**W
def inv(a): return pow(a%m,-1,m)
def vp(n):
    v=0
    while n%p==0: n//=p; v+=1
    return v
def hensel_sqrt5():
    r=int(sqrt_mod(5,p))
    for _ in range(W.bit_length()+2):
        r=(r - (r*r-5)*inv(2*r))%m
    return r
s5=hensel_sqrt5()
phi=(1+s5)*inv(2)%m
z0=pow(inv(phi),2,m)
def teich(z):
    w=z%m
    for _ in range(W+2): w=pow(w,p,m)
    return w
def logp(u):  # u unit; log(u)=log(u^(p-1))/(p-1)
    x=(pow(u,p-1,m)-1)%m   # divisible by p
    assert x%p==0
    s=0; xn=1
    for n in range(1,4*W):
        xn=xn*x%m
        v=vp(n)
        # xn/n : xn divisible by p^n
        s=(s+(-1)**(n+1)*(xn//p**v)*inv(n//p**v))%m if xn%p**v==0 else None
    return s*inv(p-1)%m
# ell(z) = sum_{p not | n} z^n/n^2 as analytic element at |z|=1, z^p != 1 mod p
KMAX=M+6
fact=[1]*(KMAX+2)
for i in range(1,KMAX+2): fact[i]=fact[i-1]*i
def S(k,w):  # sum_m m^k w^m = sum_j j! S(k,j) w^j/(1-w)^{j+1}
    tot=0; d=inv(1-w)
    for j in range(0,k+1):
        tot+=fact[j]*int(stirling(k,j))*pow(w,j,m)*pow(d,j+1,m)
    return tot%m
def ell(z):
    w=pow(z,p,m)
    Sk=[S(k,w) for k in range(KMAX+1)]
    tot=0
    for a in range(1,p):
        ia=inv(a)
        inner=0
        for k in range(KMAX+1):
            inner+= (-1)**k*(k+1)*pow(p,k,m)*pow(ia,k,m)*Sk[k]
        tot+= pow(z,a,m)*ia*ia%m*inner
    return tot%m
w0=teich(z0)
L=ell(w0)
Li2w=p*p*L%m*inv(p*p-1)%m    # Li2(w)(1-p^-2)=ell(w)
# integral from w0 to z0 of -log(1-t)/t dt, t=w0+h
h0=(z0-w0)%m; assert h0%p==0
c=logp(1-w0)   # log(1-w0)
# -log(1-t) = -log(1-w0) - log(1 - h/(1-w0)) = -c + sum_{k>=1} (h/(1-w0))^k/k
# 1/t = (1/w0) sum_j (-h/w0)^j
# integrand coefficients in h: f_n
N=4*M+20
iw=inv(w0); i1=inv(1-w0)
A=[0]*(N+1); A[0]=(-c)%m
for k in range(1,N+1): A[k]=None
# keep rational coefficients as (num,den-power-of-p) -> use fractions mod m with p-adic care: store as exact fractions via Python Fraction on integers mod? simpler: coefficient k: i1^k/k
from fractions import Fraction
Af=[Fraction(-c)]+[Fraction(pow(i1,k,m),k) for k in range(1,N+1)]
Bf=[Fraction(pow(-iw,j,m)*iw%m) for j in range(N+1)]
integ=Fraction(0)
hpow=[pow(h0,n,m) for n in range(N+2)]
for n in range(N+1):
    coeff=sum(Af[k]*Bf[n-k] for k in range(n+1))
    integ+=coeff*hpow[n+1]/(n+1)
def red(fr):
    num,den=fr.numerator,fr.denominator
    v=vp(den); assert num%p**v==0 or True
    return (num*pow(p,0,m))*pow(den//p**v,-1,m)%m, v
num,v=red(integ)
mod=p**M
integ_val=(num//p**v if num%p**v==0 else None)
Li2z0=(Li2w+integ_val)%mod
lphi=logp(phi)
print('p',p,'Li2(phi^-2) + log(phi)^2 mod p^%d ='%M,(Li2z0+lphi*lphi)%mod, '  (log phi mod p^M =',lphi%mod,')')
