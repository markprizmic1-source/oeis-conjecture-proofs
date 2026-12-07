from math import comb
from sympy import primerange, divisors
# A114220: exponents of sum_{n>=0} q^(3n-3) prod_{k>=n}(1-q^(2k)) = (1-q) psi(q)
N=400
F=[0]*(N+1)
# compute (q^2;q^2)_inf / (q^3;q^2)_inf directly
num=[1]+[0]*N
for k in range(1,N//2+1):
    for i in range(N,2*k-1,-1): num[i]-=num[i-2*k]
den_inv=num[:]
for j in range(3,N+1,2):          # divide by (1-q^j), j odd >= 3
    for i in range(j,N+1): den_inv[i]+=den_inv[i-j]
F=den_inv
# direct series of the original sum for comparison (truncated)
G=[0]*(N+1)
for n in range(1,N//3+2):
    e=3*n-3
    if e>N: break
    P=[1]+[0]*N
    for k in range(n,N//2+1):
        for i in range(N,2*k-1,-1): P[i]-=P[i-2*k]
    for i in range(N+1-e): G[i+e]+=P[i]
assert G==F
T=set(m*(m+1)//2 for m in range(0,40))
for i in range(N+1):
    expect=(1 if i in T else 0)-(1 if (i-1) in T else 0)
    assert F[i]==expect
A=[ (2*n*n-2*n+7+(9-2*n)*(-1)**n)//16 for n in range(60)]
supp=[i for i in range(1,N+1) if F[i]!=0]
assert supp[:40]==A[4:44]
# A107863: b(n)=C((n-1)(n+2)/2, n-1); b(3p) == (81p^2-1)/8, 3b(4p) == -4p (mod p^3); general b(kp) == C(k(kp+1)/2-1,k-1)
def b(n): return comb((n-1)*(n+2)//2, n-1)
for p in primerange(2,60):
    m=p**3
    if p>2: assert (b(3*p)-(81*p*p-1)*pow(8,-1,m))%m==0
    assert (3*b(4*p)+4*p)%m==0
    if p>=5:
        for k in range(1,9):
            if k%p: assert (b(k*p)-comb(k*(k*p+1)//2-1,k-1))%m==0,(p,k)
# A152749: literal claim fails at n=5; m | a(m) for all m == 2 mod 4 (hence for A182991)
def a(n): return (n+1)*(3*n+1)//4 if n%2 else n*(3*n+2)//4
def alt(m):
    d=divisors(m); return all((d[i]%2)!=(i%2) for i in range(len(d)))
A182991=[m for m in range(1,2000) if alt(m)]
assert A182991[:8]==[1,2,6,10,14,18,22,26]
assert a(A182991[4])%5!=0          # n = 5: a(14) = 154
assert all(a(m)%m==0 for m in A182991)
assert all(a(m)%m==0 for m in range(2,5000,4))
print("A114220, A107863, A152749 checks passed")
