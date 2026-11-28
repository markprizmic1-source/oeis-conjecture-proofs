#!/usr/bin/env python3
"""Checks for the proof of P. Bala's congruences for OEIS A277060. Standard library only.
a(n) = (1/2) sum_k (C(n,k) C(n+k,k+1))^2.  Claims: a(p-1) = 1 mod p^4 (p>=5), a(p^2-1) = 1 mod p^5 (p>=3)."""
from math import comb
from fractions import Fraction as Fr
ok=True
def check(c,msg):
    global ok
    if not c: ok=False; print("FAIL",msg)
def vp(x,p):
    x=Fr(x)
    if x==0: return 10**9
    a,b,c=x.numerator,x.denominator,0
    while a%p==0:a//=p;c+=1
    while b%p==0:b//=p;c-=1
    return c
def a(n): return sum((comb(n,k)*comb(n+k,k+1))**2 for k in range(n+1))//2
PR=[3,5,7,11,13,17,19,23,29,31,37,41,43]
# the theorem
for p in PR:
    if p>=5: check((a(p-1)-1)%p**4==0,f"a(p-1) p={p}")
for p in PR[:7]: check((a(p*p-1)-1)%p**5==0,f"a(p^2-1) p={p}")
# Lemma 1: closed form of b_k
for N in range(2,40):
    for k in range(1,N):
        P=Fr(1)
        for i in range(1,k): P*=1-Fr(N*N,i*i)
        check(comb(N-1,k)*comb(N+k-1,k+1)==(-1)**(k-1)*Fr(N*(N-1)*(N-k),k*k*(k+1))*P,f"b_k N={N} k={k}")
# partial fractions used for a(p-1)
from fractions import Fraction as F
for k in range(1,50):
    check(F(1,k*k*(k+1)**2)==F(1,k*k)+F(1,(k+1)**2)-F(2,k)+F(2,k+1),"pf1")
    check(F(1,k**3*(k+1)**2)==F(1,k**3)-F(2,k*k)+F(3,k)-F(3,k+1)-F(1,(k+1)**2),"pf2")
# intermediate congruences for N=p^2 (p>=7): class sums
for p in [7,11,13,17]:
    N=p*p; b=lambda k: comb(N-1,k)*comb(N+k-1,k+1)
    S2=sum(Fr(1,k*k) for k in range(1,p))
    A=sum(b(k)**2 for k in range(1,N-1) if k%p and (k+1)%p)
    BC=sum(b(p*j)**2 for j in range(1,p))+sum(b(p*m-1)**2 for m in range(1,p))
    D=b(N-1)**2
    check(A%p**5==0,f"class A p={p}")
    check(vp(BC-(2*p*p*S2-6*p**4),p)>=5,f"B+C p={p}")
    check(vp(D-(1+2*p*p+5*p**4-2*p*p*S2),p)>=5,f"D p={p}")
    S3=sum(Fr(1,k**3) for k in range(1,p)); check(vp(S3,p)>=2,f"S3 p={p}")
# intermediate congruences for N=p (p>=5)
for p in [5,7,11,13,17,19]:
    S2=sum(Fr(1,k*k) for k in range(1,p))
    A=sum((comb(p-1,k)*comb(p+k-1,k+1))**2 for k in range(1,p-1))
    D=comb(2*p-2,p)**2
    check(vp(A-p*p*(2*S2-6-12*p),p)>=4,f"A(p) p={p}")
    check(vp(D-(1+2*p+5*p*p+12*p**3-2*p*p*S2),p)>=4,f"D(p) p={p}")
print("all checks passed" if ok else "SOME CHECKS FAILED")
