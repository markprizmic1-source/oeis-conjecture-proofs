from fractions import Fraction
from math import comb, isqrt
# A255165: sum_{k=2..n} floor(log_k n) = A089361(n) + n - 1
def flog(n,k):
    e=0; v=k
    while v<=n: e+=1; v*=k
    return e
for n in range(1,3000):
    a=sum(flog(n,k) for k in range(2,n+1))
    b=sum(1 for i in range(2,n+1) for j in range(2,64) if i**j<=n)
    assert a==b+n-1
# A077025: A077024(n) - a(n) = n
for n in range(1,4000):
    A77024=sum((2*n+k)//(2*k) for k in range(1,n+1))
    a=sum((2*n)//(2*k+1) for k in range(1,n+1))
    assert A77024-a==n
# A350670: (2n+2) sum_{k=0}^{2n+1} (-2)^k C(2n+1,k)/(k+1)^2 == sum_{j=0}^n 1/(2j+1) exactly
for n in range(0,60):
    lhs=(2*n+2)*sum(Fraction((-2)**k*comb(2*n+1,k),(k+1)**2) for k in range(2*n+2))
    assert lhs==sum(Fraction(1,2*j+1) for j in range(n+1))
# A092054: the three forms agree (Suchenek's proved form a(n-1)=2n-2s(n)-v2(n))
def s(n): return bin(n).count('1')
def v2(n): return (n & -n).bit_length()-1
def A001511(m): return v2(2*m)
for n in range(1,5000):
    f1=sum(A001511((k+1)//2) for k in range(1,n+1))
    f2=2*n+1-s(n)-s(n+1)
    f3=2*(n+1)-2*s(n+1)-v2(n+1)
    assert f1==f2==f3
# A008617: Layman's claims fail exactly at multiples of 7; correct versions are a(n-2)
N=400
a=[0]*N
for i in range(0,N,2):
    for j in range(i,N,7): a[j]+=1
for n in range(N):
    ap=sum(1 for d in range(0,n//7+1) for A in [ (n-7*d)//2 ] if A>=1 and 2*A+7*d==n)
    fl=n//2-(3*n)//7
    assert ap==fl==(a[n-2] if n>=2 else 0)
    assert (a[n]==ap)==(n%7!=0)
# A060639: 2*C(n)-1 where C = connected bicolored multigraphs (pairs of partitions with full join) up to color swap
data60639=[1,1,3,15,119,1343,19905,369113,8285261,219627683,6746244739]
data1188=[1,2,8,60,672,9953,184557,4142631,109813842,3373122370,118280690398]
for n in range(1,11): assert data60639[n]==2*data1188[n-1]-1
print("quick identities 3: all checks passed")
