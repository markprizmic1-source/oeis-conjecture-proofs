# A281270 (closed BCK lambda terms). O.g.f. y satisfies 0 = 2x^4 y' + (x-x^2) y^2 - (1-x)^2 y + x^2 (entry formula).
# Bala: a(n+T) == a(n) (mod p) for n >= 1 with (p,T) = (5,5), (7,266), (11,330), (17,4896).
# Proof: R = sum_{n=1}^{T} a(n) x^n / (1-x^T) satisfies the Riccati equation mod p exactly (finite polynomial check);
# the x^n-coefficient of the equation contains -a(n) with coefficient -1, so the solution mod p is unique.
import sys
N=6000
a=[0,0,1]
for n in range(3,N):
    s=1+a[n-1]+2*sum(k*a[k] for k in range(2,n-2))+sum(a[k]*a[n-1-k] for k in range(2,n-2))
    a.append(s)
assert a[:12]==[0,0,1,2,3,9,30,81,242,838,2799,9365]
def pmul(A,B,p):
    C=[0]*(len(A)+len(B)-1)
    for i,x in enumerate(A):
        if x:
            for j,y in enumerate(B):
                if y: C[i+j]=(C[i+j]+x*y)%p
    return C
def padd(*Ps,p):
    L=max(len(P) for P in Ps); C=[0]*L
    for P in Ps:
        for i,x in enumerate(P): C[i]=(C[i]+x)%p
    return C
def check(p,T):
    A=[0]+[a[n]%p for n in range(1,T+1)]          # numerator: sum_{n=1}^T a(n) x^n
    one_mT=[1]+[0]*(T-1)+[p-1]                     # 1 - x^T
    dA=[(i*A[i])%p for i in range(1,len(A))]       # A'
    x4=[0,0,0,0,1]; xx=[0,1,p-1]; om=[1,p-2,1]
    t1=pmul(pmul([2],x4,p),pmul(dA,one_mT,p),p)    # 2x^4 A'(1-x^T)   [the T x^(T-1) A term vanishes since p|T]
    t2=pmul(xx,pmul(A,A,p),p)
    t3=pmul(om,pmul(A,one_mT,p),p); t3=[(-v)%p for v in t3]
    t4=pmul([0,0,1],pmul(one_mT,one_mT,p),p)
    tot=padd(t1,t2,t3,t4,p=p)
    assert T%p==0
    return all(v%p==0 for v in tot)
for p,T in ((5,5),(7,38*7),(11,30*11),(17,288*17)):
    ok=check(p,T)
    emp=all((a[n+T]-a[n])%p==0 for n in range(1,N-T))
    print(p,T,"exact check:",ok,"empirical:",emp)
    assert ok
# consistency of the entry's ODE with the recurrence over Z (first 60 coefficients)
M=60
y=a[:M]
lhs=[0]*M
for n in range(M):
    v=0
    if n>=4: v+=2*(n-3)*y[n-3]
    v+=sum(y[k]*y[n-1-k] for k in range(0,n)) if n>=1 else 0
    v-=sum(y[k]*y[n-2-k] for k in range(0,n-1)) if n>=2 else 0
    v-=y[n]
    if n>=1: v+=2*y[n-1]
    if n>=2: v-=y[n-2]
    if n==2: v+=1
    lhs[n]=v
assert all(v==0 for v in lhs)
print("ODE consistent with recurrence over Z for n <",M)
