# A069741: numerator of det[1/(2^i+2^j)]_{i,j=1..n}. Claims: always a square; 7-adic valuation pattern.
from fractions import Fraction
from math import isqrt
def det(n):
    # Cauchy: det = prod_{i<j}(2^j-2^i)^2 / prod_{i,j}(2^i+2^j)
    num=1; den=1
    for i in range(1,n+1):
        for j in range(1,n+1):
            den*=2**i+2**j
            if i<j: num*=(2**j-2**i)**2
    return Fraction(num,den)
def v(n,p):
    k=0
    while n%p==0: n//=p; k+=1
    return k
data=[1,1,1,49,2401,113060689,260871824431729,9708455965188246321478801]
seq7=[0,0,0,2,4,6,10,14,18,24,30,36,44,52,60,70,80,90,102,114,126,142,158,174,192]
for n in range(0,40):
    d=det(n) if n>0 else Fraction(1)
    N=d.numerator
    if 1<=n<=len(data): assert N==data[n-1],(n,N)
    r=isqrt(N); assert r*r==N
    # 7-adic formula: 2*sum_{1<=m<n, 3|m} (n-m)(1+v_7(m/3))
    f=2*sum((n-m)*(1+v(m//3,7)) for m in range(3,n,3))
    assert v(N,7)==f,(n,v(N,7),f)
    if 1<=n<=len(seq7): assert f==seq7[n-1]
# small brute-force check of the Cauchy formula
import itertools
def brute(n):
    M=[[Fraction(1,2**i+2**j) for j in range(1,n+1)] for i in range(1,n+1)]
    # fraction-exact Gaussian elimination
    D=Fraction(1)
    for c in range(n):
        piv=next(r for r in range(c,n) if M[r][c]!=0)
        if piv!=c: M[c],M[piv]=M[piv],M[c]; D=-D
        D*=M[c][c]
        for r in range(c+1,n):
            f=M[r][c]/M[c][c]
            for k in range(c,n): M[r][k]-=f*M[c][k]
    return D
for n in range(1,8): assert brute(n)==det(n)
print("A069741: numerators are squares and 7-adic formula holds for n<40")
