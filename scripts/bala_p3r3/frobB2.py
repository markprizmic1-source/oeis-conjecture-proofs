# B' (A005259): frakB'(pN) = sum_j F'(N,j) Phi'(N,j); Phi' = exp(Psi') P'(pN,pj)
# Reduce moments to basis {B=frakB'(N), Bm=frakB'(N-1), M1=M'_1(N)}; print Taylor coeff valuations of U,V,W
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
def lin(cN,cj,c0):
    R={}
    if c0: R[(0,0)]=Fr(c0)
    if cN: R[(1,0)]=Fr(cN)
    if cj: R[(0,1)]=Fr(cj)
    return R
def Lser(cN,cj):
    R={}; base=lin(cN,cj,0)
    for t in d:
        if t%2==1 and t>=3: R=add(R,scal(powr(base,t),d[t]))
    return R
Psi=add(add(scal(Lser(1,1),2),scal(Lser(0,1),-4)),scal(Lser(1,-1),-2))
expPsi=dict(one); term=dict(one)
for k in range(1,D//3+2):
    term=scal(mul(term,Psi),Fr(1,k)); expPsi=add(expPsi,term)
def invpow(i,e):
    R={}
    for m in range(D+1): R[(0,m)]=Fr(comb(m+e-1,e-1)*(-1)**m*p**m, i**(m+e))
    return R
Pm1={}
for s in range(1,p):
    prod=dict(one)
    for i in range(1,s+1):
        f=lin(p,-p,-(i-1)); g=lin(p,p,i)
        prod=mul(prod,mul(mul(f,f),mul(g,g))); prod=mul(prod,invpow(i,4))
    Pm1=add(Pm1,prod)
Phim1=add(mul(expPsi,add(one,Pm1)),one,-1)
# univariate N-series; moments as triples (B,Bm,M1)
def u_mul(a,b):
    r=[Fr(0)]*(D+1)
    for i,x in enumerate(a):
        if x:
            for k,y in enumerate(b[:D+1-i]): r[i+k]+=x*y
    return r
def P(*cs):
    r=[Fr(0)]*(D+1)
    for i,c in enumerate(cs):
        if i<=D: r[i]=Fr(c)
    return r
def tadd(x,y,s=1): return tuple([a+s*b for a,b in zip(x[i],y[i])] for i in range(3))
def tmul(c,x): return tuple(u_mul(c,x[i]) for i in range(3))
Z=P(0)
M={0:(P(1),Z,Z),1:(Z,Z,P(1))}
# M2 = 2N(N+1) M1 - N^2(17N+12)/12 B + N^3/12 Bm
M[2]=(P(0,0,-1,Fr(-17,12)),P(0,0,0,Fr(1,12)),P(0,2,2))
W=P(0,1,1); W2=u_mul(W,W)  # N^2+N
for m in range(0,D-2):
    # -(m+2)M_{m+3} + [C(m,2)-1+2W] M_{m+2} + [-C(m,3)+2W] M_{m+1} - W^2 M_m + sum_{k>=4} (-1)^k C(m,k) M_{m+4-k} = 0
    s=tmul(u_mul(P(comb(m,2)-1),[Fr(1)]+[Fr(0)]*D) if False else [Fr(comb(m,2)-1)+2*W[0]]+[2*x for x in W[1:]],M[m+2])
    s=tadd(s,tmul([Fr(-comb(m,3))+2*W[0]]+[2*x for x in W[1:]],M[m+1]))
    s=tadd(s,tmul([-x for x in W2],M[m]))
    for k in range(4,m+1): s=tadd(s,tmul(P((-1)**k*comb(m,k)),M[m+4-k]))
    M[m+3]=tmul(P(Fr(1,m+2)),s)
U=[Fr(0)]*(D+1);V=[Fr(0)]*(D+1);Wc=[Fr(0)]*(D+1)
for (a,b),c in Phim1.items():
    if c==0 or b not in M: continue
    sh=[Fr(0)]*a+[Fr(1)]+[Fr(0)]*(D-a)
    for arr,i in ((U,0),(V,1),(Wc,2)):
        t=u_mul(sh,M[b][i])
        for k in range(D+1): arr[k]+=c*t[k]
# substitute M1 ~ N(5B-Bm)/6 into effective U,V, then compare with target d3/2 N^3 (17B - Bm)
d3=d[3]
Ue=[U[k]+(Fr(5,6)*Wc[k-1] if k>=1 else 0) for k in range(D+1)]
Ve=[V[k]+(Fr(-1,6)*Wc[k-1] if k>=1 else 0) for k in range(D+1)]
Ue[3]-=Fr(17,2)*d3; Ve[3]+=Fr(1,2)*d3
print('p=',p)
for k in range(D+1):
    f=lambda x: v(x,p) if x else 'inf'
    print(f' N^{k}: v(W)={f(Wc[k])}  v(Ueff-tgt)={f(Ue[k])}  v(Veff-tgt)={f(Ve[k])}  need {9-k}')
