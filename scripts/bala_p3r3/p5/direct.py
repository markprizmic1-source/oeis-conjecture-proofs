# direct big-integer verification of Q* and Q*' at p=5, N=+-5^nu, nu=1..NUMAX
import pickle,sys
from fractions import Fraction as Fr
p=5; NUMAX=int(sys.argv[1]) if len(sys.argv)>1 else 4
D=pickle.load(open('kappa_80_50.pkl','rb')); d3=D['d'][3]; MOD=p**80
def B(n):  # A005258 at n>=0
    s=0;c1=1;c2=1  # C(n,k), C(n+k,k)
    for k in range(n+1):
        if k>0: c1=c1*(n-k+1)//k; c2=c2*(n+k)//k
        s+=c1*c1*c2
    return s
def Bp(n):
    s=0;c1=1;c2=1
    for k in range(n+1):
        if k>0: c1=c1*(n-k+1)//k; c2=c2*(n+k)//k
        s+=(c1*c2)**2
    return s
def fB(x):   # 𝔅(x): 𝔅(-1-n)=(-1)^n B(n)
    return B(x) if x>=0 else (-1)**(-1-x)*B(-1-x)
def fBp(x):  # 𝔅'(-1-n)=B'(n)
    return Bp(x) if x>=0 else Bp(-1-x)
def v(x):
    if x==0: return 10**9
    c=0
    while x%p==0: x//=p;c+=1
    return c
for nu in range(1,NUMAX+1):
    for N in (p**nu,-p**nu):
        need=3*nu+6
        E=fB(p*N)-fB(N)-3*d3*N**3*(2*fB(N)-fB(N-1))
        Ep=2*(fBp(p*N)-fBp(N))-d3*N**3*(17*fBp(N)-fBp(N-1))   # times 2 (unit)
        print('nu=%d N=%d  v(E)=%d  v(E\')=%d  need %d'%(nu,N,v(E%MOD),v(Ep%MOD),need), 'OK' if min(v(E%MOD),v(Ep%MOD))>=need else 'FAIL')
# base facts and the three conjectures directly, r=2..
print('B(5)%125,B(4)%125,Bp(5)%125,Bp(4)%125:',B(5)%125,B(4)%125,Bp(5)%125,Bp(4)%125)
for r in range(2,NUMAX+2):
    q=p**r;q1=p**(r-1);m=p**(3*r+3)
    a1=lambda n:Fr(B(n)+B(n-1),2)
    x=a1(q)-a1(q1); x=x.numerator*pow(x.denominator,-1,m)%m
    y=(B(q)**3*B(q-1)-B(q1)**3*B(q1-1))%m
    z=(Bp(q)**5*Bp(q-1)**7-Bp(q1)**5*Bp(q1-1)**7)%m
    print('r=%d: A352655 %s, A357506 %s, A357507 %s (mod 5^%d)'%(r,x==0,y==0,z==0,3*r+3))
