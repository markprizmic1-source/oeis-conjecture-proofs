"""A002067: Callan conjectures (Hafnian and Dyck-path weight). Checks the recurrence,
brute-force Hafnian, Dyck weight and B'=exp(B^2/2) coefficients agree. See notes/a002067_callan.md."""
from math import comb
from itertools import combinations
N=9
a=[1]
for n in range(1,N): a.append(sum(comb(2*n,2*k)*a[k]*a[n-k-1] for k in range(n)))
def haf(n):  # sum over perfect matchings of [1..2n] of prod min(pair)
    from functools import lru_cache
    @lru_cache(None)
    def f(rem):
        if not rem: return 1
        i=rem[0]; tot=0
        for j in rem[1:]:
            r=tuple(e for e in rem if e not in (i,j)); tot+=i*f(r)
        return tot
    return f(tuple(range(1,2*n+1)))
def dyck(n):
    tot=0
    for A in combinations(range(1,2*n+1),n):
        if all(A[i-1]<=2*i-1 for i in range(1,n+1)):
            w=1
            for i in range(1,n+1): w*=A[i-1]*(2*i-A[i-1])
            tot+=w
    return tot
# ODE B'=exp(B^2/2) coefficients via series
from fractions import Fraction as Fr
M=2*N+2
B=[Fr(0)]*M
for it in range(M):
    # compute exp(B^2/2) series
    sq=[sum(B[i]*B[m-i] for i in range(m+1))/2 for m in range(M)]
    E=[Fr(0)]*M; E[0]=Fr(1)
    for m in range(1,M): E[m]=sum(Fr(j)*sq[j]*E[m-j] for j in range(1,m+1))/m
    B=[Fr(0)]+[E[m-1]/m for m in range(1,M)]
from math import factorial
bseq=[B[m]*factorial(m) for m in range(M)]
for n in range(N if N<8 else 8):
    print(n,a[n],haf(n) if n<=7 else '-',dyck(n),bseq[2*n+1])
