from math import comb, gcd
from fractions import Fraction
# A371787: sum_{k<=n/2} (-1)^k C(5n-k,n-2k) == sum_{k<=n} C(3n+2k-1,k) == [u^n](1+u)^(5n+1)/(1+u+u^2)
def series_coeff_div(num_coeffs, n):  # [u^n] P(u)/(1+u+u^2)
    q=[0]*(n+1)
    for i in range(n+1):
        q[i]=(num_coeffs[i] if i<len(num_coeffs) else 0)-(q[i-1] if i>=1 else 0)-(q[i-2] if i>=2 else 0)
    return q[n]
for n in range(0,120):
    a=sum((-1)**k*comb(5*n-k,n-2*k) for k in range(n//2+1))
    b=sum(comb(3*n+2*k-1,k) for k in range(n+1)) if n>0 else 1
    c=series_coeff_div([comb(5*n+1,i) for i in range(n+1)],n)
    assert a==b==c,(n,a,b,c)
# A186262: b(m,n)=C(m+n,m)C(m+n+2,m)(m+3)/C(m+3,3) is an integer and symmetric
for m in range(0,150):
    for n in range(0,150):
        num=comb(m+n,m)*comb(m+n+2,m)*(m+3); den=comb(m+3,3)
        assert num%den==0
        assert num//den==comb(m+n,n)*comb(m+n+2,n)*(n+3)//comb(n+3,3)
# A300296: b(n)/a(n) in {1,2,4}
for n in range(1,20000):
    a=Fraction(n*(5+3*n),8*(1+3*n)*(4+3*n)).numerator
    b=sum_=Fraction(n*(3*n+5),4*(n+1)*(n+2)).numerator
    assert b%a==0 and b//a in (1,2,4)
s=Fraction(0)
for i in range(1,300):
    s+=Fraction(1,i*(i+2)); assert s==Fraction(i*(3*i+5),4*(i+1)*(i+2))
print("A371787, A186262, A300296: checks passed")
