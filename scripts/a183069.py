#!/usr/bin/env python3
"""Checks for the proof of Bala's supercongruences for OEIS A183069 and A333592.
a(N) = sum_k ((N-k)/N) C(N+k-1,k)^2,  u(N) = sum_{k<=N} C(N+k-1,k)^2.
Standard library only."""
from math import comb
from fractions import Fraction as Fr
ok=True; nchk=0
def check(c,msg):
    global ok,nchk
    nchk+=1
    if not c: ok=False; print("FAIL",msg)
def v(x,p):
    x=Fr(x)
    if x==0: return 10**9
    a,b,c=x.numerator,x.denominator,0
    while a%p==0:a//=p;c+=1
    while b%p==0:b//=p;c-=1
    return c
def a(N): return sum(Fr((N-k)*comb(N+k-1,k)**2,N) for k in range(N+1))
def u(N): return sum(comb(N+k-1,k)**2 for k in range(N+1))
def U(N,j): return comb(N-1,j)*comb(N+j-1,j)*comb(2*N,N-j)
A183069=[1,3,19,163,1626,17769,206487,2508195,31504240,406214878,5349255726]
A333592=[2,14,146,1742,22252,296438]
check([a(N) for N in range(1,12)]==A183069,"A183069 data")
check([u(N) for N in range(1,7)]==A333592,"A333592 data")
for N in range(1,80):
    # Lemma 1 (Pfaff): u(N) = sum_j U(N,j);  termwise U = C(2N,N) C(N,j)^2 (N-j)/(N+j)
    check(u(N)==sum(U(N,j) for j in range(N+1)),f"Pfaff N={N}")
    for j in range(N+1):
        check(U(N,j)==comb(2*N,N)*comb(N,j)**2*Fr(N-j,N+j),f"termwise N={N} j={j}")
    # Lemma 2 (telescoping): sum_{k<=K} C(N+k-1,k)^2 (N+2k)/N = C(N+K,K)^2
    for K in range(N+1):
        check(sum(comb(N+k-1,k)**2*Fr(N+2*k,N) for k in range(K+1))==comb(N+K,K)**2,f"telescope N={N} K={K}")
    check(a(N)==Fr(3*u(N)-comb(2*N,N)**2,2),f"a=(3u-C^2)/2 N={N}")
# S_3 identity (cited): S_3(2N-1) = C(2N-1,N) a(N)
def S3(m): return sum((comb(m,k)-(comb(m,k-1) if k else 0))**3 for k in range(m//2+1))
for N in range(1,60): check(S3(2*N-1)==comb(2*N-1,N)*a(N),f"S3 N={N}")
# Jacobsthal in the form used
for p in [5,7,11,13]:
    for A_ in range(1,40):
        for B_ in range(0,A_+1):
            rho=Fr(comb(p*A_,p*B_),comb(A_,B_))
            e=3+v(A_*B_*(A_-B_),p) if 0<B_<A_ else 10**9
            check(v(rho-1,p)>=min(e,10**8),f"Jacobsthal p={p} {A_},{B_}")
# Lemma M (multiples, termwise) and Lemma NM (non-multiples) and the theorem
for p in [5,7,11]:
    for r in [1,2,3]:
        for n in range(1,6):
            N=n*p**r
            if N>800: break
            Np=N//p; nu=v(N,p)
            for j in range(Np+1):
                check(v(U(N,p*j)-U(Np,j),p)>=3*r,f"M p={p} N={N} j={j}")
            check(v(sum(U(N,j) for j in range(N+1) if j%p),p)>=3*nu,f"NM p={p} N={N}")
            check(v(sum(comb(N,j)**2 for j in range(N+1) if j%p),p)>=3*nu,f"sum C(N,j)^2 p∤j p={p} N={N}")
            check(v(u(N)-u(Np),p)>=3*r,f"A333592 p={p} N={N}")
            check(v(a(N)-a(Np),p)>=3*r,f"A183069 p={p} N={N}")
print(f"{nchk} checks;", "all checks passed" if ok else "SOME CHECKS FAILED")
