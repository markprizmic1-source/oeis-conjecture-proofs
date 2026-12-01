# Fast: frakB(pN) - frakB(N) = A(N)frakB(N) + C(N)frakB(N-1) - frakB(N); coefficients of N^k
import sys
from fractions import Fraction as Fr
from math import comb
from gammap import dcoeffs, v
p=int(sys.argv[1]); D=int(sys.argv[2]) if len(sys.argv)>2 else 7
def mul(A,B):
    R={}
    for (a,b),x in A.items():
        for (c,e),y in B.items():
            if a+b+c+e<=D: R[(a+c,b+e)]=R.get((a+c,b+e),0)+x*y
    return R
def add(A,B,s=1):
    R=dict(A)
    for k,x in B.items(): R[k]=R.get(k,0)+s*x
    return R
def scal(A,c): return {k:c*x for k,x in A.items()}
one={(0,0):Fr(1)}
def powr(A,n):
    R=one
    for _ in range(n): R=mul(R,A)
    return R
d=dcoeffs(p,D,D+14)
def lin(cN,cj,c0): # c0 + cN*N + cj*j
    R={}
    if c0: R[(0,0)]=Fr(c0)
    if cN: R[(1,0)]=Fr(cN)
    if cj: R[(0,1)]=Fr(cj)
    return R
def Lser(cN,cj):  # L(cN*N + cj*j) = sum_t d_t (cN N + cj j)^t
    R={}; base=lin(cN,cj,0)
    for t in d:
        if t%2==1 and t>=3: R=add(R,scal(powr(base,t),d[t]))
    return R
Psi=add(add(Lser(1,0),Lser(1,1)),add(scal(Lser(0,1),-3),scal(Lser(1,-1),-2)))
Psi={k:x for k,x in Psi.items() if x!=0}
expPsi=dict(one); term=dict(one)
for k in range(1,D//3+2):
    term=scal(mul(term,Psi),Fr(1,k)); expPsi=add(expPsi,term)
# P(pN,pj)
def invpow3(i): # (1 + p j / i)^{-3} / i^3
    R={}
    for m in range(D+1): R[(0,m)]=Fr(comb(m+2,2)*(-1)**m*p**m, i**(m+3))
    return R
Pm1={}
for s in range(1,p):
    prod=dict(one)
    for i in range(1,s+1):
        f=lin(p,-p,-(i-1)); prod=mul(prod,mul(f,f)); prod=mul(prod,lin(p,p,i)); prod=mul(prod,invpow3(i))
    Pm1=add(Pm1,prod)
Phim1=add(mul(expPsi,add(one,Pm1)),one,-1)
# moments as univariate N-series pairs
def u_mul(a,b):
    r=[Fr(0)]*(D+1)
    for i,x in enumerate(a):
        if x:
            for k,y in enumerate(b[:D+1-i]): r[i+k]+=x*y
    return r
def u_add(a,b,s=1): return [x+s*y for x,y in zip(a,b)]
def poly(cs): r=[Fr(0)]*(D+1); 
def P(*cs):
    r=[Fr(0)]*(D+1)
    for i,c in enumerate(cs):
        if i<=D: r[i]=Fr(c)
    return r
def inv_lin(c): # 1/(N - c)
    return [-(Fr(1,c))*Fr(1,c**i) for i in range(D+1)]
Mb={0:(P(1),P(0)), 1:(P(0,Fr(3,5)),P(0,Fr(1,5)))}
def comb_pair(coef,pair): return (u_mul(coef,pair[0]),u_mul(coef,pair[1]))
def pair_add(x,y,s=1): return (u_add(x[0],y[0],s),u_add(x[1],y[1],s))
for m in range(0,D-1):
    s=comb_pair(P(comb(m,2),2,1),Mb[m+1])
    s=pair_add(s,comb_pair(P(-comb(m,3),0,-1,-1),Mb[m]))
    for k in range(4,m+1): s=pair_add(s,comb_pair(P((-1)**k*comb(m,k)),Mb[m+3-k]))
    iv=inv_lin(1+m)
    Mb[m+2]=(u_mul(iv,[-x for x in s[0]]),u_mul(iv,[-x for x in s[1]]))
A=[Fr(0)]*(D+1); C=[Fr(0)]*(D+1)
for (a,b),c in Phim1.items():
    if b>D or c==0: continue
    sh=[Fr(0)]*a+[Fr(1)]+[Fr(0)]*(D-a)
    A=u_add(A,[c*x for x in u_mul(sh,Mb[b][0])]); C=u_add(C,[c*x for x in u_mul(sh,Mb[b][1])])
d3=d[3]; A[3]-=6*d3; C[3]+=3*d3
print('p=',p,'D=',D)
for k in range(D+1):
    print(f' N^{k}: v(A-6d3N^3)={v(A[k],p) if A[k] else "inf"}  v(C+3d3N^3)={v(C[k],p) if C[k] else "inf"}  need>={9-k}')
