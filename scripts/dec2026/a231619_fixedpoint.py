# Rigorous fixed-point check in Hurwitz series over Z/m for A'(x)=A(x*A'(x)^d), A(0)=1.
# recurrence: a(n+1) = sum_k C(n,k) a(k) E_{dk}(n-k), E_j(t)= t![x^t] A'^j  (binomial convolution powers)
from math import comb
import sys
def hmul(u,v,m,L):
    r=[0]*(L+1)
    for i,x in enumerate(u):
        if x and i<=L:
            for j,y in enumerate(v):
                if i+j>L: break
                if y: r[i+j]=(r[i+j]+comb(i+j,i)*x*y)%m
    return r
def truecoefs(d,M,m):
    a=[1]
    for n in range(M):
        ap=a[1:]  # Hurwitz coefs of A' known up to n-1
        L=n; P=[1]+[0]*L; tot=a[n]*0
        pw={0:P}; cur=P
        for j in range(1,d*n+1):
            cur=hmul(cur,ap,m,L); pw[j]=cur
        tot=sum(comb(n,k)*a[k]*pw[d*k][n-k] for k in range(n+1) if n-k<=L)%m
        a.append(tot)
    return a
def check(d,m,N):
    # candidate: true values mod m for n<=N, zero beyond. verify recurrence for all n.
    s=truecoefs(d,N,m)[:N+1]
    sp=s[1:]
    B=N*(1+d*(N-1))+1
    pw=[[1]+[0]*B]
    for j in range(1,d*N+1): pw.append(hmul(pw[-1],sp,m,B))
    for n in range(B+1):
        rhs=sum(comb(n,k)*s[k]*pw[d*k][n-k] for k in range(min(n,N)+1))%m
        lhs=s[n+1] if n+1<=N else 0
        if rhs!=lhs: return False,n
    return True,B
d,m,N=map(int,sys.argv[1:])
print(d,m,N,check(d,m,N))
