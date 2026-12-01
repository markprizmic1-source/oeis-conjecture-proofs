from math import comb
from fractions import Fraction as F
from sympy import primerange
def S(n,m,e): return sum(comb(n+k-1,k)**e for k in range(m*n+1))
def S1(n,m): return comb((m+1)*n,n)
ok=True
for p in primerange(7,48):
    M=p**5
    for m in range(1,5):
        s1p,s1=S1(p,m),S1(1,m); s2p,s21=S(p,m,2),S(1,m,2); s3p,s31=S(p,m,3),S(1,m,3)
        lin=[(2*m*s1p+(m+1)*s2p)-(2*m*s1+(m+1)*s21), ((m+2)*s2p+2*m*s3p)-((m+2)*s21+2*m*s31)]
        prod=[s1p**(2*m)*s2p**(m+1)-s1**(2*m)*s21**(m+1), s2p**(m+2)*s3p**(2*m)-s21**(m+2)*s31**(2*m)]
        if any(x%M for x in lin+prod): ok=False; print('FAIL',p,m)
    # identity 2pH(1,2) == 3H2 mod p^3
    H2=sum(F(1,j*j) for j in range(1,p)); H12=F(0); h=F(0)
    for j in range(1,p): H12+=h/(j*j); h+=F(1,j)
    x=2*p*H12-3*H2
    if (x.numerator*pow(x.denominator,-1,p**3))%p**3: ok=False; print('ID FAIL',p)
print('all ok' if ok else 'failures')
