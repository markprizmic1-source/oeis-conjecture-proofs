#!/usr/bin/env python3
"""Checks for independent proofs of Bala's congruences for A049505 and A005157 (standard library only)."""
from fractions import Fraction as Fr
from collections import Counter
from math import factorial as F
ok=True
def check(c,m):
    global ok
    if not c: ok=False; print("FAIL",m)
def v(x,p):
    x=Fr(x)
    if x==0: return 10**9
    a,b,c=x.numerator,x.denominator,0
    while a%p==0:a//=p;c+=1
    while b%p==0:b//=p;c-=1
    return c
def primes(lo,hi): return [q for q in range(lo,hi) if q>1 and all(q%d for d in range(2,int(q**.5)+1))]
def SPP(n):
    r=Fr(1)
    for i in range(1,n+1):
        for j in range(i,n+1): r*=Fr(i+j+n-1,i+j-1)
    return int(r)
def TSPP(n):
    r=Fr(1)
    for i in range(1,n+1):
        for j in range(i,n+1):
            for k in range(j,n+1): r*=Fr(i+j+k-1,i+j+k-2)
    return int(r)
check([SPP(n) for n in range(6)]==[1,2,10,112,2772,151008],"A049505 data")
check([TSPP(n) for n in range(8)]==[1,2,5,16,66,352,2431,21760],"A005157 data")
# A049505: grouping by t=i+j-1, exponent e_t(N)=floor((t+1)/2) for t<=N, symmetric e_{2N-t}=e_t
for N in range(1,30):
    E=Counter(i+j-1 for i in range(1,N+1) for j in range(i,N+1))
    check(all(E[t]==((t+1)//2 if t<=N else E[2*N-t]) for t in range(1,2*N)),f"SPP exponents N={N}")
    check(all(E[t]==E[2*N-t] for t in range(1,2*N)),"SPP symmetry")
# pair-series coefficients: log(1+x)+log(1-x/(1-2x)) = -3x^2-6x^3+...
for k in range(1,12):
    ck=Fr((-1)**(k+1)+2**k-3**k,k)
    if k==2: check(ck==-3,"c2")
    if k==3: check(ck==-6,"c3")
# Theorem A (A049505 conj 1): a(p) == 2^((p+1)/2) mod p^3, p>=3; and a(p^r) == 2^((p^r+1)/2) mod p^3
for p in primes(3,60): check((SPP(p)-2**((p+1)//2))%p**3==0,f"conj1 p={p}")
for p in [3,5,7]:
    check((SPP(p*p)-2**((p*p+1)//2))%p**3==0,f"a(p^2) p={p}")
    sg=(-1)**((p*p-1)//8)
    check((SPP(p*p)-sg*SPP(p)**(p*p-p+1))%p**3==0,f"conj2 p={p}")
for p in [2,3]:
    check((SPP(p**3)-SPP(p*p)**((p**3-p*p+2)//2))%p**3==0,f"conj3 p={p}")
check((SPP(125)-SPP(25)**((125-25+2)//2))%125==0,"conj3 p=5")
for p in primes(3,200):
    D=p*p*(p-1)**2*(p+1)
    check(D%4==0 and (D//4)%(p*p*(p-1))==0,"exponent D")
# key sum: sum_{u<p} E_u/u^2 == 0 mod p where E_u = floor((u+1)/2) or [u odd]/2 type
for p in primes(5,200):
    s=sum(Fr((u+1)//2,u*u) for u in range(1,p)); check(v(s,p)>=1,f"SPP key sum p={p}")
    s2=sum(Fr(1,2*u*u) for u in range(1,p,2)); check(v(s2,p)>=1,f"odd sum p={p}")
# A005157: d_m exponents, antisymmetry, formulas, e_r=0, f_r symmetric, -d_p = q(p-1)
def q(N): return 0 if N<0 else N//6+1-(1 if N%6==1 else 0)
for n in range(1,20):
    # q counts partitions into 2s and 3s
    pass
for N in range(0,60): check(q(N)==sum(1 for b in range(N//3+1) if (N-3*b)%2==0),f"q({N})")
for p in primes(5,50):
    C=Counter(i+j+k for i in range(1,p+1) for j in range(i,p+1) for k in range(j,p+1))
    d={m:C[m+1]-C[m+2] for m in range(1,3*p)}
    check(all(d[3*p-m]==-d[m] for m in range(1,3*p)),"antisym")
    check(all(d[m]==-q(m-1) for m in range(1,p+1)),"d small")
    check(all(d[m]==-q(m-1)+(m+1-p)//2 for m in range(p+1,2*p+1)),"d middle")
    check(all(d[r]+d[p+r]+d[2*p+r]==0 for r in range(1,p)),"e_r=0")
    f=[d[p+r]+2*d[2*p+r] for r in range(1,p)]
    check(all(f[r-1]==f[p-r-1] for r in range(1,p)),"f symmetric")
    check(-d[p]==q(p-1)==((p+5)//6 if p%6==1 else (p+1)//6),"exponent")
    check((TSPP(p)-2**q(p-1))%(p*p)==0,f"TSPP p={p}")
# the residue-class identities used for e_r=0 and f_r=f_{p-r} (finite check over r mod 6, p mod 6)
for pm in (1,5):
  for p in [x for x in primes(5,400) if x%6==pm][:6]:
    for r in range(1,p):
        check(q(p-r-1)+(r+1)//2==q(r-1)+q(p+r-1),"identity e")
        check(-q(p+r-1)+(r+1)//2+2*q(p-r-1)==-q(2*p-r-1)+(p-r+1)//2+2*q(r-1),"identity f")
print("all checks passed" if ok else "SOME CHECKS FAILED")
