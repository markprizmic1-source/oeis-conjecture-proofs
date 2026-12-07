# A357804 (S, 12^n | a(n)) and A357805 (C = (1+S^4)^(1/4), 6^n | b(n)).
# Proof ingredients checked: d_m = C(3/2,m)(4m)!/12^m and e_m = C(1/4,m)(4m)!/6^m are integers.
from fractions import Fraction
from math import factorial
def binom_frac(a,m):
    r=Fraction(1)
    for j in range(m): r*=(a-j)
    return r/factorial(m)
for m in range(0,301):
    d=binom_frac(Fraction(3,2),m)*factorial(4*m)/Fraction(12)**m
    e=binom_frac(Fraction(1,4),m)*factorial(4*m)/Fraction(6)**m
    assert d.denominator==1 and e.denominator==1, m
# direct check of the sequences: S' = (1+S^4)^{3/2}, derivative polynomials
N=50
P={0:1}; a=[1]
for k in range(1,4*N+2):
    Q={}
    for j,c in P.items():
        if j>0: Q[j-1]=Q.get(j-1,0)+c*j
        Q[j+3]=Q.get(j+3,0)+c*(j+2*k+4)
    P=Q
    if (k+1)%4==1: a.append(P.get(0,0))
assert a[:4]==[1,36,87696,1483707456]
for n,x in enumerate(a[:N+1]): assert x%(12**n)==0
# C = (1+S^4)^(1/4): C^(k) = (1+S^4)^{(k+1)/2 - 1/4 ...}; use power series with exact rationals instead
M=4*N+1
from fractions import Fraction as F
S=[F(0)]*(M+1)
for n,x in enumerate(a):
    if 4*n+1<=M: S[4*n+1]=F(x,factorial(4*n+1))
def mul(A,B):
    C=[F(0)]*(M+1)
    for i,x in enumerate(A):
        if x:
            for j in range(0,M+1-i):
                if B[j]: C[i+j]+=x*B[j]
    return C
S2=mul(S,S); S4=mul(S2,S2)
# (1+u)^(1/4) with u=S4 (u has valuation 4)
res=[F(0)]*(M+1); res[0]=F(1); term=[F(1)]+[F(0)]*M
for m in range(1,M//4+1):
    term=mul(term,S4); coef=binom_frac(F(1,4),m)
    res=[r+coef*t for r,t in zip(res,term)]
b=[res[4*n]*factorial(4*n) for n in range(N+1)]
assert all(x.denominator==1 for x in b)
b=[int(x) for x in b]
assert b[:4]==[1,6,8316,98843976], b[:4]
for n,x in enumerate(b): assert x%(6**n)==0
print("A357804: 12^n | a(n) for n<=%d; A357805: 6^n | b(n) for n<=%d; d_m,e_m integral m<=300"%(N,N))
