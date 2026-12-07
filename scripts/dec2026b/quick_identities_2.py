from fractions import Fraction
from math import comb, factorial, isqrt
# A078595: a(n)=#{x<=y<=n: 1/x+1/y+1/n=1/2}; zero for n>=43 (checked to 3000; proof in note)
def a078595(n): return sum(1 for x in range(1,n+1) for y in range(x,n+1) if Fraction(1,x)+Fraction(1,y)+Fraction(1,n)==Fraction(1,2))
data=[0,0,0,0,0,1,0,1,0,1,0,2,0,0,1,0,0,1,0,1,0,0,0,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0]
assert [a078595(n) for n in range(1,44)]==data
def fast(n): # only x in {3,4} possible for n>10
    c=0
    for x in (3,4):
        num=Fraction(1,2)-Fraction(1,n)-Fraction(1,x)
        if num>0 and num.numerator==1 and x<=num.denominator<=n: c+=1
    return c
assert all(fast(n)==0 for n in range(43,3000))
# A034256: sqrt(2-(1-16x)^(1/4)) has integer coefficients; coefficients of 1-(1-16x)^(1/4) divisible by 4
N=80
c=[Fraction(1)]+[Fraction(0)]*N
t=Fraction(1)
for k in range(1,N+1):
    t*=Fraction(1,4)-(k-1); t/=k
    c[k]=-t*(-16)**k
assert all(c[k].denominator==1 and c[k]%4==0 for k in range(1,N+1))
A=[Fraction(1)]+[c[k] for k in range(1,N+1)]   # 2-(1-16x)^{1/4} = 1 + (1-(1-16x)^{1/4})
s=[Fraction(1)]+[Fraction(0)]*N
for n in range(1,N+1): s[n]=(A[n]-sum(s[i]*s[n-i] for i in range(1,n)))/2
assert all(x.denominator==1 for x in s) and [int(x) for x in s[:7]]==[1,2,10,92,998,11868,149316]
# A061006: (n-1)! mod n == n! H_n mod n
for n in range(1,400):
    Hn=sum(Fraction(1,k) for k in range(1,n+1)); v=factorial(n)*Hn; assert v.denominator==1
    assert factorial(n-1)%n==int(v)%n
# A113473: floor(log2(2n)) = #{0<=k<n: Catalan(k) odd}
cat=[comb(2*k,k)//(k+1) for k in range(600)]
for n in range(1,600): assert (2*n).bit_length()-1==sum(1 for k in range(n) if cat[k]%2)
# A123591: a(n)=((2^n-1)^(2^n)-1)/4^n ; mod 5 and last digit
for n in range(1,14):
    N2=2**n; v=(pow(N2-1,N2)-1)//(N2*N2); assert (pow(N2-1,N2)-1)%(N2*N2)==0
    assert v%5==(4 if n%4==0 else 0)
    if n>1: assert v%10 in (5,9)
# A182435: a(n) = 6a(n-1)-a(n-2)-2; A143608(n) | a(n); prime claims
P=[0,1]; 
for i in range(2,700): P.append(2*P[-1]+P[-2])
def A143608(n): return 2*P[n] if n%2==0 else P[n]+P[n-1]
a=[0,1]
for n in range(2,700): a.append(6*a[-1]-a[-2]-2)
for n in range(1,699):
    assert a[n]%A143608(n)==0
    if n%2==0: assert a[n]==2*P[n]*P[n-1]
    else: assert 4*a[n]==4*(P[n]+P[n-1])*(P[n-1]+P[n-2]) if n>1 else True
primes=[p for p in range(3,340) if all(p%q for q in range(2,isqrt(p)+1))]
for p in primes:
    if p%8 in (3,5): assert a[p+1]%p==0
    else: assert a[p-1]%p==0
print("quick identities 2: all checks passed")
