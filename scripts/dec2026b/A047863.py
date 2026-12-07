# A047863: a(n) = Sum_k C(n,k) 2^(k(n-k)).  Theorem: for every odd prime p and n >= 1,
# a(n) == a(1 + ((n-1) mod (p-1))) (mod p).  Stephan's five claims follow.
from math import comb
N=400
a=[sum(comb(n,k)*pow(2,k*(n-k)) for k in range(n+1)) for n in range(N+1)]
assert a[:6]==[1,2,6,26,162,1442]
primes=[p for p in range(3,60) if all(p%q for q in range(2,p))]
for p in primes:
    for n in range(1,N+1):
        assert a[n]%p == a[1+(n-1)%(p-1)]%p, (p,n)
# Stephan's claims
for n in range(N+1):
    assert a[n]%5!=0
    if n>0: assert a[n]%2==0
    if n>0 and n%2==0: assert a[n]%3==0
    if n%6==5: assert a[n]%7==0
    if n%12==3: assert a[n]%13==0
print("A047863: periodicity mod p (p<60, n<=%d) and all five claims verified"%N)
