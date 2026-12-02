# search primes p, M < p with p^2 | numerator(sum_{j<=M} 1/j^2); then test n=(M+1)p: does p divide numerator(H2_{n-1})?
from sympy import primerange
import sys
P=int(sys.argv[1])
hits=[]
for p in primerange(5,P):
    m2=p*p; m3=p**3
    s=0  # sum mod p^3 of j^-2
    for M in range(1,p):
        s=(s+pow(M*M,-1,m3))%m3
        if s%m2==0:
            hits.append((p,M,s))
print('hits (p,M) with p^2 | S_M:', [(p,M) for p,M,_ in hits][:50], len(hits))
for p,M,s in hits:
    n=(M+1)*p
    T1=(s//(p*p))%p
    T2=0
    for k in range(1,n):
        if k%p: T2=(T2+pow(k*k,-1,p))%p
    bad=(T1+T2)%p==0
    print('p=%d M=%d n=%d : p | numerator(H2_{n-1})? %s' % (p,M,n,bad))
