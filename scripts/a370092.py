#!/usr/bin/env python3
"""Checks for the proof of P. Bala's periodicity conjecture for OEIS A370092. Standard library only."""
from math import comb, gcd, log2, floor
from fractions import Fraction as Fr
ok=True
def check(c,msg):
    global ok
    if not c: ok=False; print("FAIL",msg)
N=900
a=[1]
for n in range(1,N):
    s=sum((1-(-1)**j-(-2)**j)*comb(n,j)*a[n-j] for j in range(1,n+1))
    a.append((-1)**n+s//2)
check(a[:10]==[1,1,3,16,105,856,8433,96916,1272225,18789136],"data")
# psi_k: 1/(1-w^2-w^3/2)
K=N+5; psi=[Fr(1),Fr(0)]
for k in range(2,K): psi.append(psi[k-2]+(psi[k-3]/2 if k>=3 else 0))
def Dk_pow(n,k): return sum((-1)**(k-j)*comb(k,j)*(1+j)**n for j in range(k+1))
for n in range(0,40): check(sum(psi[k]*Dk_pow(n,k) for k in range(n+1))==a[n],f"representation n={n}")
def v2(x):
    x=Fr(x)
    if x==0: return 10**9
    p,q,c=x.numerator,x.denominator,0
    while p%2==0:p//=2;c+=1
    while q%2==0:q//=2;c-=1
    return c
check(all(v2(psi[k])>=-(k//3) for k in range(1,K)),"psi valuation")
# Waring form of E(k,m)
for k in range(1,60):
    for m in range(1,k//2+1):
        check(2*sum(comb(k,2*i)*comb(i,m) for i in range(k//2+1))==2**(k-2*m)*(comb(k-m,m)+comb(k-m-1,m-1)),"E")
# B(k) >= floor(k/3) except k=3 (finite check, k<400; k>=16 analytic)
def vf(m): return m-bin(m).count('1')
def E(k,m): return 2**(k-2*m-1)*(comb(k-m,m)+comb(k-m-1,m-1)) if 2*m<k else 1
for k in range(2,400):
    B=min(m-1-floor(log2(m))+vf(m)+v2(E(k,m)) for m in range(1,k//2+1))
    check(B>=k//3 or k==3, f"B({k})")
# Main 2-adic claim: n >= 2^(e-1)+2e  =>  a(n+2^(e-1)) == a(n) mod 2^e
for e in range(2,9):
    M=2**(e-1); n0=M+2*e
    check(all((a[n+M]-a[n])%2**e==0 for n in range(n0,N-M)),f"2-adic e={e}")
# Odd prime powers: period divides phi(p^e) eventually (n>=e)
for q,ph in [(3,2),(9,6),(27,18),(5,4),(25,20),(7,6),(49,42),(11,10),(13,12)]:
    check(all((a[n+ph]-a[n])%q==0 for n in range(10,N-ph)),f"odd {q}")
# Full statement for all k in 3..200: eventually periodic with period dividing phi(k)
def phi(k): return sum(1 for i in range(1,k+1) if gcd(i,k)==1)
for k in range(3,201):
    P=phi(k)
    check(all((a[n+P]-a[n])%k==0 for n in range(300,N-P)),f"conjecture k={k}")
# General theorem (Bala at A000670): b(n)=sum_j g_j j! S(n,j), period divides Carmichael lambda(k)
from sympy import reduced_totient as lam
import random
random.seed(1)
def stir_row(Nmax,J):
    S=[[0]*(J+1) for _ in range(Nmax)]; S[0][0]=1
    for n in range(1,Nmax):
        for j in range(1,J+1): S[n][j]=j*S[n-1][j]+S[n-1][j-1]
    return S
NN=260; JJ=NN; St=stir_row(NN,JJ)
from math import factorial
fac=[factorial(j) for j in range(JJ+1)]
for trial in range(4):
    g=[1]+[random.randint(-3,3) for _ in range(JJ)] if trial else [1]*(JJ+1)  # trial 0: Fubini numbers
    b=[sum(g[j]*fac[j]*St[n][j] for j in range(n+1)) for n in range(NN)]
    for k in range(1,60):
        L=int(lam(k)); check(all((b[n+L]-b[n])%k==0 for n in range(10,NN-L)),f"general thm trial={trial} k={k}")

print("all checks passed" if ok else "SOME CHECKS FAILED")
