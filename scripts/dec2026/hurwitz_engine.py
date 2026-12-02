# Hurwitz-series fixed-point verifier over Z/m (exact; numpy int64 with m < 2^20)
import numpy as np, sys
from math import comb
class H:
    def __init__(s,m,B):
        s.m=m; s.B=B
        C=np.zeros((B+1,B+1),dtype=np.int64); C[:,0]=1
        for n in range(1,B+1): C[n,1:n+1]=(C[n-1,0:n]+C[n-1,1:n+1])%m
        s.C=C
    def mul(s,u,v):
        m,B=s.m,s.B; r=np.zeros(B+1,dtype=np.int64)
        nz=np.nonzero(u)[0]
        for i in nz:
            L=B+1-i
            r[i:]= (r[i:] + (s.C[i:,i]*u[i])%m * v[:L])%m
        return r
    def shift(s,u):  # derivative
        r=np.zeros(s.B+1,dtype=np.int64); r[:-1]=u[1:]; return r
    def integ(s,u):  # antiderivative, zero const
        r=np.zeros(s.B+1,dtype=np.int64); r[1:]=u[:-1]; return r
    def one(s):
        r=np.zeros(s.B+1,dtype=np.int64); r[0]=1; return r
    def x(s):
        r=np.zeros(s.B+1,dtype=np.int64); r[1]=1; return r
    def pow(s,u,e):
        r=s.one()
        for _ in range(e): r=s.mul(r,u)
        return r
    def divpows(s,g,K):  # g^{[k]}, k=0..K ; requires g[0]=0
        assert g[0]%s.m==0
        gp=s.shift(g); P=[s.one()]
        for k in range(1,K+1): P.append(s.integ(s.mul(gp,P[-1])))
        return P
    def compose(s,a,g):  # sum a_k g^{[k]}
        K=max(np.nonzero(a)[0]) if np.any(a) else 0
        P=s.divpows(g,K); r=np.zeros(s.B+1,dtype=np.int64)
        for k in range(K+1):
            if a[k]: r=(r+a[k]*P[k])%s.m
        return r
