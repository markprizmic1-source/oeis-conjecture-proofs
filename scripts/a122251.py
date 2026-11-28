#!/usr/bin/env python3
"""Checks for the proof of the conjecture in OEIS A122251 / A122250 (Hankel transform of 1/(pn+1)).
Standard library only."""
from fractions import Fraction as Fr
from math import factorial
ok=True
def check(c,m):
    global ok
    if not c: ok=False; print("FAIL",m)
def det(M):
    n=len(M); M=[row[:] for row in M]; d=Fr(1)
    for c in range(n):
        r=next((i for i in range(c,n) if M[i][c]!=0),None)
        if r is None: return Fr(0)
        if r!=c: M[c],M[r]=M[r],M[c]; d=-d
        d*=M[c][c]
        for i in range(c+1,n):
            f=M[i][c]/M[c][c]
            if f: M[i]=[a-f*b for a,b in zip(M[i],M[c])]
    return d
def vq(x,q):
    c=0
    while x%q==0: x//=q; c+=1
    return c
def conj(p,n): return (p*p)**sum(sum(k//p**j for j in range(n+1)) for k in range(1,n+1))
check([det([[Fr(1,3*(i+j)+1) for j in range(N)] for i in range(N)]).numerator for N in range(1,7)]==[1,9,729,4782969,282429536481,150094635296999121],"A122251 data")
for p in [2,3,5,7,11]:
    for N in range(1,13):
        h=det([[Fr(1,p*(i+j)+1) for j in range(N)] for i in range(N)])
        # Cauchy formula
        num=p**(N*(N-1)); 
        for k in range(N): num*=factorial(k)**2
        den=1
        for i in range(N):
            for j in range(N): den*=p*(i+j)+1
        check(h==Fr(num,den),f"Cauchy p={p} N={N}")
        check(h.numerator==conj(p,N-1),f"conjecture p={p} n={N-1}")
# the counting inequality, for many q, Q=q^e, N, residue c
for Q in [2,3,4,5,7,8,9,25,27]:
    for N in range(1,80):
        R=2*sum(k//Q for k in range(N))
        for c in range(Q):
            L=sum(1 for i in range(N) for j in range(N) if (i+j-c)%Q==0)
            check(L>=R,f"inequality Q={Q} N={N} c={c}")
print("all checks passed" if ok else "SOME CHECKS FAILED")
