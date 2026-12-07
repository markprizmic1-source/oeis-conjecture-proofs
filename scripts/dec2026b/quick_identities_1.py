# Quick identity checks: A001790, A028361, A098402, A004780, A055596, A052551, A001865, A119243, A119244
from math import comb, factorial, prod
from fractions import Fraction
def s2(n): return bin(n).count('1')
# A001790: numerator(C(2n,n)/4^n) = A060818(n)*A001147(n)/n!
for n in range(300):
    num=Fraction(comb(2*n,n),4**n).numerator
    df=prod(range(1,2*n,2))
    assert Fraction(2**(n-s2(n))*df, factorial(n))==num
# A028361: prod_{i<n}(2^i+1) = 2^(n(n-1)/2) prod_{k>=0}(1+2^-k)/prod_{k>=0}(1+2^-(n+k))  (telescoping, exact finite form)
for n in range(60):
    assert prod(2**i+1 for i in range(n))==2**(n*(n-1)//2)*prod(Fraction(2**k+1,2**k) for k in range(n))
# A098402: ordered pairs (u,v) of +-1 vectors of length 2n with u.v=0, counted unordered: 4^n C(2n,n)/2 (n>=1); brute force small n
import itertools
for n in range(1,4):
    L=2*n; V=list(itertools.product((1,-1),repeat=L))
    cnt=sum(1 for u in V for v in V if sum(a*b for a,b in zip(u,v))==0)
    assert cnt//2==4**n*comb(2*n,n)//2 and cnt%2==0
# A004780: n has two adjacent 1 bits  <=>  C(3n,n) even
for n in range(1,5000):
    assert ((n & (n>>1))!=0) == (comb(3*n,n)%2==0)
# A055596 (offset 1): a(1)=1, a(n)=n a(n-1)+2(-1)^(n+1); Detlefs' representation with A(1)=a, A(2)=b
E=[None,1]
for n in range(2,40): E.append(n*E[-1]+2*(-1)**(n+1))
assert E[1:8]==[1,0,2,6,32,190,1332]
D=[1,0]
for n in range(2,40): D.append((n-1)*(D[-1]+D[-2]))
for a,b in ((1,0),(0,1),(3,-2),(5,7)):
    A=[None,a,b]
    for n in range(3,40): A.append((n-1)*(A[-1]+A[-2]))
    for n in range(1,40): assert A[n]==b*D[n]+a*E[n]
    for n in range(2,40): assert A[n]==n*A[n-1]+(2*a-b)*(-1)**(n+1)
# A052551 generalization: [x^n] 1/((1-x)(1-m x^2)) = (m^(floor(n/2)+1)-1)/(m-1)
for m in range(2,9):
    c=[0]*60
    for n in range(60): c[n]=sum(m**j for j in range(n//2+1))
    assert all(c[n]==(m**(n//2+1)-1)//(m-1) for n in range(60))
# A001865: a(n)=sum_{k=1..n} n! n^(n-k-1)/(n-k)!; (n-1)!*sum_{j<n} n^j/j! form, and the k^2 tail identity
# tail identity: sum_{m>=n} n^(m-1)(n-(m-n)^2)/m! = 0 via T(m)=(m-n) n^(m-1)/(m-1)!, T(m+1)-T(m)= n^(m-1)(n-(m-n)^2)/m!
for n in range(1,30):
    for m in range(n,n+40):
        T=lambda m: Fraction((m-n)*n**(m-1),factorial(m-1))
        assert T(m+1)-T(m)==Fraction(n**(m-1)*(n-(m-n)**2),factorial(m))
    a=sum(Fraction(factorial(n)*n**(n-k),factorial(n-k)*n) for k in range(1,n+1))
    assert a==factorial(n-1)*sum(Fraction(n**j,factorial(j)) for j in range(n))
# A119243/A119244: eigenvector equations <=> Bala's functional equations (substitution x = C(z)-1); numeric check of Bala's form
def eig(kind,N):
    a=[1]
    for n in range(1,N):
        if kind==3: s=sum(a[k]*(2*k+1)*comb(2*n+2,n-2*k)//(n+1) for k in range(1,n//2+1)); c0=comb(2*n+2,n)//(n+1)
        else:       s=sum(a[k]*(4*k+1)*comb(2*n+1,n-2*k)//(2*n+1) for k in range(1,n//2+1)); c0=comb(2*n+1,n)//(2*n+1)
        # a(n) = c0*a(0) + s  (k=0 term uses a(0); n>=1 so k ranges 0..floor(n/2) excluding k=n which never happens)
        a.append(c0*a[0]+s)
    return a
A3=eig(3,40); A4=eig(4,40)
assert A3[:8]==[1,2,7,26,103,422,1768,7520] and A4[:8]==[1,1,3,10,37,144,579,2379]
def ser_comp_check(A,power,N=30):
    # check A(x^2) == (1+x)^(-power) * A(x/(1+x)^2) up to x^N, exact rationals
    lhs=[0]*(N+1)
    for k in range(N//2+1): lhs[2*k]=A[k]
    rhs=[Fraction(0)]*(N+1)
    for k in range(N+1):
        # x^k (1+x)^(-2k-power)
        e=-2*k-power
        for j in range(N+1-k):
            c=Fraction(1)
            for t in range(j): c*=Fraction(e-t,t+1)
            rhs[k+j]+=A[k]*c
    return all(lhs[i]==rhs[i] for i in range(N+1))
assert ser_comp_check(A3,2) and ser_comp_check(A4,1)
print("quick identities 1: all checks passed")
