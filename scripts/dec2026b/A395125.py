# A395125: a(n) = [x^n] F(x)^2, F = 2F1(1/3,1/3;1;27x/(1-4x)^3).
# Checks: 3 | a(n) (n>0); a(n) odd  <=>  n = 2k with k in A000695 (= A145849 +- 1).
from fractions import Fraction
N=400
# u_k = 3^k * (prod_{j<k}(3j+1)/k!)^2, integer
u=[1]; c=Fraction(1)
for k in range(1,N+1):
    c*=Fraction(3*k-2,k); v=3**k*c*c; assert v.denominator==1; u.append(int(v))
# F(x) = sum_k u_k x^k (1-4x)^(-3k)  (exact integers, truncated at N)
from math import comb
F=[0]*(N+1)
for k in range(0,N+1):
    if u[k]==0: continue
    m=3*k
    for i in range(0,N-k+1):
        F[k+i]+=u[k]*comb(m+i-1,i)*4**i if m>0 else (u[k] if i==0 else 0)
A=[sum(F[i]*F[n-i] for i in range(n+1)) for n in range(N+1)]
assert A[:6]==[1,6,153,3912,108042,3161196]
moser=set(m for m in range(N) if all(((m>>b)&1)==0 for b in range(1,20,2)))
for n in range(N+1):
    if n>0: assert A[n]%3==0
    assert (A[n]%2==1) == (n%2==0 and (n//2) in moser), n
print("A395125: checked n <= %d: 3|a(n) (n>0) and parity rule hold"%N)
