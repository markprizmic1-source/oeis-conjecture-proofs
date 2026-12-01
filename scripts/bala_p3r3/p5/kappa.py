# Certified 5-adic coefficients kappa_ab of Phi-1 = e^Psi * P(5N,5j) - 1  (A005258)  and Phi'-1 (A005259)
# All coefficients are 5-adic integers; stored as ints mod 5^PREC (precision tracked).
from fractions import Fraction as Fr
from math import comb, factorial
from sympy import bernoulli
import pickle, sys
p=5
PREC=int(sys.argv[1]) if len(sys.argv)>1 else 60
T=int(sys.argv[2]) if len(sys.argv)>2 else 40
MOD=p**PREC
def v(x):
    if x==0: return 10**9
    x=Fr(x); a,b=x.numerator,x.denominator; c=0
    while a%p==0: a//=p;c+=1
    while b%p==0: b//=p;c-=1
    return c
def tomod(x):
    x=Fr(x); assert v(x)>=0, x
    return x.numerator*pow(x.denominator,-1,MOD)%MOD
def Hs(n): return sum(Fr(1,k**n) for k in range(1,p))
# d_t, t>=2 ; truncation: term n has v >= n-1-v(n(n+1)) (B has v>=-1, H(n) integral)
NMAX=PREC+12
Bn=[Fr(int(bernoulli(t).p),int(bernoulli(t).q)) for t in range(0,NMAX+2)]; Bn[1]=Fr(-1,2)
d={}
for t in range(2,T+2):
    s=Fr(0)
    for n in range(t-1,NMAX+1):
        u=n+1-t
        if u>1 and u%2==1: continue
        s+=(-1)**(n+1)*Fr(p**n)*Hs(n)*comb(n+1,t)*Bn[u]/(n*(n+1))
    d[t]=s
# certify truncation: min over n>NMAX of n-1-v(n(n+1)) >= PREC
assert all(n-1-v(n*(n+1))>=PREC for n in range(NMAX+1,NMAX+200))
dv={t:v(d[t]) for t in d}
# bivariate series ops (truncated total degree T)
def mul(A,B):
    C={}
    for (a1,b1),x in A.items():
        for (a2,b2),y in B.items():
            if a1+b1+a2+b2<=T:
                k=(a1+a2,b1+b2); C[k]=(C.get(k,0)+x*y)%MOD
    return {k:c for k,c in C.items() if c}
def add(A,B,s=1):
    C=dict(A)
    for k,y in B.items(): C[k]=(C.get(k,0)+s*y)%MOD
    return {k:c for k,c in C.items() if c}
def inv(A):  # A[0,0] unit
    a0=A[(0,0)]; ia=pow(a0,-1,MOD)
    R={(0,0):ia}; Ared=add(A,{(0,0):a0},-1)  # A - a0
    # R = ia * sum (-(A-a0)*ia)^k
    X={k:(-c*ia)%MOD for k,c in Ared.items()}
    term={(0,0):ia}; R={(0,0):ia}
    for _ in range(T):
        term=mul(term,X)
        if not term: break
        R=add(R,term)
    return R
def lin(cN,cj,c0=0):  # c0 + cN*N + cj*j
    D={}
    if c0%MOD: D[(0,0)]=c0%MOD
    if cN%MOD: D[(1,0)]=cN%MOD
    if cj%MOD: D[(0,1)]=cj%MOD
    return D
def powser(Lin,n):
    R={(0,0):1}
    for _ in range(n): R=mul(R,Lin)
    return R
def Lof(cN,cj):  # L(cN*N+cj*j) = sum_{t odd>=3} d_t (.)^t
    out={}; base=lin(cN,cj); pw=mul(base,mul(base,base))
    sq=mul(base,base)
    for t in range(3,T+1,2):
        out=add(out,{k:c*tomod(d[t])%MOD for k,c in pw.items()})
        pw=mul(pw,sq)
    return out
def kernels(which):
    if which=='B':   # A005258: L(N)+L(N+j)-3L(j)-2L(N-j)
        Psi=add(add(add(Lof(1,0),Lof(1,1)),Lof(0,1),-3),Lof(1,-1),-2)
    else:            # A005259: 2L(N+j)-4L(j)-2L(N-j)
        Psi=add(add({k:2*c%MOD for k,c in Lof(1,1).items()},Lof(0,1),-4),Lof(1,-1),-2)
    # exp(Psi)
    E={(0,0):1}; pw={(0,0):1}; vloss=0
    for m in range(1,T//3+1):
        pw=mul(pw,Psi)
        k=v(factorial(m)); vloss=max(vloss,k)
        f=factorial(m)//p**k; fi=pow(f,-1,MOD)
        term={kk:((c//p**k)*fi)%MOD for kk,c in pw.items()}
        assert all(c%p**k==0 for c in pw.values())
        E=add(E,term)
    # P(5N,5j)
    X=lin(5,0); Y=lin(0,5)
    P={}
    for s in range(0,p):
        num1={(0,0):1}
        for i in range(s): num1=mul(num1,add(add(X,Y,-1),{(0,0):(-i)%MOD}))  # (X-Y)(X-Y-1)...
        den={(0,0):1}
        for i in range(1,s+1): den=mul(den,add(Y,{(0,0):i}))
        num2={(0,0):1}
        for i in range(1,s+1): num2=mul(num2,add(add(X,Y),{(0,0):i}))
        idn=inv(den)
        r2=mul(num2,idn)
        Ps=mul(mul(mul(num1,idn),mul(num1,idn)),r2 if which=='B' else mul(r2,r2))
        P=add(P,Ps)
    Phi=mul(E,P)
    Phi=add(Phi,{(0,0):1},-1)
    return Phi, PREC-vloss, Psi
if __name__=='__main__':
    out={'d':{t:tomod(d[t]) for t in d},'dv':dv,'PREC':PREC,'T':T}
    for w in ['B','Bp']:
        Phi,prec,Psi=kernels(w)
        out[w]=Phi; out[w+'prec']=prec; out[w+'Psi']=Psi
        print(w,'precision',prec)
    pickle.dump(out,open('kappa_%d_%d.pkl'%(PREC,T),'wb'))
    print('v(d_t):',dv)
