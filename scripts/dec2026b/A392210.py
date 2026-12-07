# A392210: A(x) = x + A(x/(1-x))^2.  Claim: a(2n-1) even for n > 1.
from math import comb
N=200
a=[0]*(N+1); a[1]=1
for n in range(2,N+1):
    # b(k) = [x^k] A(x/(1-x)) = sum_j C(k-1,j-1) a(j) ; a(n) = sum_{k=1}^{n-1} b(k) b(n-k)
    b=[0]+[sum(comb(k-1,j-1)*a[j] for j in range(1,k+1)) for k in range(1,n)]
    a[n]=sum(b[k]*b[n-k] for k in range(1,n))
assert a[1:9]==[1,1,4,18,96,579,3834,27404]
assert all(a[m]%2==0 for m in range(3,N+1,2))
print("A392210: a(2n-1) even for 3 <= 2n-1 <=",N)
