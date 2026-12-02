import numpy as np, sys, time
from hurwitz_engine import H
from math import factorial
def partitions(J):
    p=[1]+[0]*J
    for k in range(1,J+1):
        for n in range(k,J+1): p[n]+=p[n-k]
    return p
def R(h,A,eq):
    m=h.m
    if eq[0]=='d':   # A' = A(x A'^d)
        d=eq[1]; Ap=h.shift(A); g=h.mul(h.x(),h.pow(Ap,d)); return h.compose(A,g)
    if eq[0]=='e':   # A' = A(x A')^e
        e=eq[1]; Ap=h.shift(A); g=h.mul(h.x(),Ap); return h.pow(h.compose(A,g),e)
    if eq[0]=='P':   # A' = prod 1/(1-A^n) = sum_j p(j) j! A^{[j]},  A(0)=0
        J=1
        while factorial(J)%m: J+=1     # j! == 0 mod m for j>=J
        p=partitions(J); P=h.divpows(A,J); r=np.zeros(h.B+1,dtype=np.int64)
        for j in range(J): r=(r+ (p[j]*factorial(j))%m * P[j])%m
        return r
def truevals(eq,m,N,a0):
    h=H(m,N+1); A=np.zeros(N+2,dtype=np.int64); A[0]=a0%m
    for _ in range(N+1):
        A=h.integ(R(h,A,eq)); A[0]=a0%m
    return A[:N+1]
def bound(eq,m,N):
    if eq[0]=='d': return N*(1+eq[1]*(N-1))+2
    if eq[0]=='e': return eq[1]*N*N+2
    if eq[0]=='P':
        J=1
        while factorial(J)%m: J+=1
        return J*N+2
def check(eq,m,N,a0):
    s=truevals(eq,m,N,a0); B=bound(eq,m,N); h=H(m,B)
    A=np.zeros(B+1,dtype=np.int64); A[:N+1]=s
    lhs=h.shift(A); rhs=R(h,A,eq)
    bad=np.nonzero((lhs-rhs)%m)[0]
    return (len(bad)==0, B, (int(bad[0]) if len(bad) else None), list(s[:12]))
if __name__=='__main__':
    eq=(sys.argv[1],int(sys.argv[2])); m=int(sys.argv[3]); N=int(sys.argv[4]); a0=int(sys.argv[5])
    t=time.time(); print(sys.argv[1:],check(eq,m,N,a0),'%.0fs'%(time.time()-t),flush=True)
