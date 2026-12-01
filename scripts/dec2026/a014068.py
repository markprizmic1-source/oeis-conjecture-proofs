from math import comb
from sympy import primerange
bad=[p for p in primerange(5,300) if (comb(p*(2*p+1),2*p)-p*(2*p+1))%p**4]
print("a(2p) == p(2p+1) mod p^4 failures for 5<=p<300:",bad)
v=lambda d,p: next(i for i in range(60) if d%p**(i+1))
print("exact valuations of a(2p)-p(2p+1):",[(p,v(comb(p*(2*p+1),2*p)-p*(2*p+1),p)) for p in primerange(5,40)])
