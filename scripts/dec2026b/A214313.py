# A214313: a(n) = C(n,5)*b(n), b = bracelets with exactly 5 colors. Claim 12 | a(n).
# Identity: a(n) = 12*C(n-1,4)*Q(n), Q(n) = sum over the 2n dihedral symmetries g of S2(cyc(g),5).
from math import comb, gcd
from functools import lru_cache
@lru_cache(None)
def S2(m,k):
    if m==k: return 1
    if k==0 or m<k: return 0
    return k*S2(m-1,k)+S2(m-1,k-1)
def Q(n):
    t=sum(S2(gcd(n,j),5) for j in range(n))      # rotations
    if n%2: t+=n*S2((n+1)//2,5)
    else: t+=(n//2)*S2(n//2+1,5)+(n//2)*S2(n//2,5)
    return t
data=[12,900,25200,442680,5846400,64420272,622175400,5466166200,44611306740,343916472900]
for n in range(5,200):
    a=comb(n,5)*120*Q(n)//(2*n)
    assert comb(n,5)*120*Q(n)%(2*n)==0
    assert a==12*comb(n-1,4)*Q(n)
    if n-5<len(data): assert a==data[n-5]
    assert a%12==0
print("A214313: a(n) = 12*C(n-1,4)*Q(n) verified, matches data, n<200")
