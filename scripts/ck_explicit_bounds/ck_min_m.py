"""Exact integer check for the Betts-Corwin-Leonhardt (BCL) bound.
Computes the least m with sum_{i<=m} c^glob_i < sum_{i<=m} c^loc_i, using
 HS_loc  = (1-gt)/(1-2gt-(n-1)t^2)                                   BCL Lemma 2.6
 HS_glob = (1-t)^(-r)(1-t^2)^(rho+d-1-s) HS_loc / HS_R               BCL Lemma 2.11
 HS_R^2  = (1-2gt^2-(n-1)t^4)/((1-(n1-1)t^2)(1-2gt-(n-1)t^2)) HS_R(t^2)  Lemma 2.12
g genus, n degree of D, n1=#D(R), d=#closed points of D, s=#S, rho=rank NS(Q).
HS_glob is rebuilt independently from the dimensions of V_k as a cross-check.
Standard library only; all arithmetic is on integers."""
import math, sys

def rat(num, den, N):
    "power series num/den mod t^N, den[0]=1"
    out=[]
    for i in range(N):
        v=num[i] if i<len(num) else 0
        for j in range(1,min(i,len(den)-1)+1): v-=den[j]*out[i-j]
        out.append(v)
    return out
def mul(a,b,N):
    out=[0]*N
    for i,x in enumerate(a[:N]):
        if x:
            for j in range(min(len(b),N-i)): out[i+j]+=x*b[j]
    return out
def pmul(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): out[i+j]+=x*y
    return out
def onefactor(A,k,e,N):
    "A*(1-t^k)^e, integer e of either sign (generalised binomial series)"
    B=[0]*N; c=1; j=0
    while k*j<N:
        # c = coefficient of x^j in (1-x)^e = (-1)^j binom(e,j)
        for i in range(N-k*j): B[i+k*j]+=c*A[i]
        c=c*(j-e)//(j+1) if True else 0
        j+=1
    return B
def plusfactor(A,k,b,N):
    "A*(1+t^k)^b"
    B=[0]*N; c=1; j=0
    while k*j<N:
        for i in range(N-k*j): B[i+k*j]+=c*A[i]
        c=c*(b-j)//(j+1); j+=1
    return B
def HSR(g,n,n1,N):
    F=rat([1,0,-2*g,0,-(n-1)], pmul([1,0,-(n1-1)],[1,-2*g,-(n-1)]), N)
    R=[1]; P=[1]           # P = F(t)*R(t^2), R^2=P
    for i in range(1,N):
        p=sum(F[i-2*j]*R[j] for j in range(i//2+1))
        v=p-sum(R[j]*R[i-j] for j in range(1,i))
        assert v%2==0; R.append(v//2)
    return R
def series(g,n,n1,d,r,s,rho,N):
    loc=rat([1,-g],[1,-2*g,-(n-1)],N)
    R=HSR(g,n,n1,N)
    q=[]                   # loc/R
    for i in range(N): q.append(loc[i]-sum(R[j]*q[i-j] for j in range(1,i+1)))
    q=onefactor(q,1,-r,N); q=onefactor(q,2,rho+d-1-s,N)
    return loc,q
def least(loc,gl):
    a=b=0
    for i,(x,y) in enumerate(zip(loc,gl)):
        a+=x;b+=y
        if b<a: return i
    return None
def dims(H,N):
    "exponents e_k with H=prod (1-t^k)^(-e_k)"
    e=[0]*N; H=H[:]
    for k in range(1,N):
        e[k]=H[k]; H=onefactor(H,k,e[k],N)
    return e
def crosscheck(g,n,n1,d,r,s,rho,N=14):
    full=rat([1],[1,-2*g,-(n-1)],N); dv=dims(full,N)
    sg=rat([1],[1,0,n1-1],N)         # sgn image: prod (1-t^k)^(-a_k)(1+t^k)^(-b_k)
    plus=[0]*N; H=sg[:]
    for k in range(1,N):             # dim V=a+b, coefficient of t^k is a-b
        tr=H[k]; a=(dv[k]+tr)//2; b=dv[k]-a; assert (dv[k]+tr)%2==0 and a>=0 and b>=0
        plus[k]=a; H=onefactor(H,k,a,N)
        # multiply by (1+t^k)^b
        H=plusfactor(H,k,b,N)
    loc,gl=series(g,n,n1,d,r,s,rho,N)
    hl=dims(loc,N); e=[0]*N
    for k in range(1,N): e[k]=hl[k]-plus[k]
    e[1]=r; e[2]+=1-rho-d+s
    H=[1]+[0]*(N-1)
    for k in range(1,N): H=onefactor(H,k,-e[k],N)
    assert H==gl,(g,n,n1,d,r,s,rho,H,gl)
def log10B(g,n,m):
    c=rat([1,-g],[1,-2*g,-(n-1)],m+1)
    def lg(x):
        k=max(0,x.bit_length()-60); return math.log10(x>>k)+k*math.log10(2)
    return m*math.log10(4*g+2*n-2)+sum(lg(c[i]+1) for i in range(1,m))
if __name__=="__main__":
    for a in [(2,0,0,0,2,0,1),(3,0,0,0,1,0,2),(1,1,1,1,1,1,1),(1,3,1,2,2,2,1),(0,3,3,3,0,1,0),(2,2,0,1,1,1,1)]: crosscheck(*a)
    print("cross-check of HS_glob against dim V_k: ok")
    print("PROJECTIVE  rho  g  r   m   M=4^(r+2)  log10B(m)  log10 BCL")
    for rho in (1,2):
        for g in (2,3,4,5):
            for r in range(0,6):
                N=60
                while True:
                    m=least(*series(g,0,0,0,r,0,rho,N))
                    if m is not None: break
                    N*=2
                    if N>1000: break
                M=4**(r+2)
                bcl=M*math.log10(4*g-2)+2**(4*r+7)*math.log10(2*g)
                print(rho,g,r,m,M,None if m is None else round(log10B(g,0,m),1),"%.3g"%bcl,flush=True)
                assert m is None or m<=M
    print("PUNCTURED ELLIPTIC (g=n=1, rho=1)  r s m M log10B")
    for r in range(0,4):
        for s in range(0,4):
            sb=max(s-1,0);N=60
            while True:
                m=least(*series(1,1,1,1,r,s,1,N))
                if m is not None or N>1000: break
                N*=2
            print(r,s,m,4**(r+sb+2),None if m is None else round(log10B(1,1,m),1),flush=True)
