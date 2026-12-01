from math import isqrt
from sympy import divisors
bad=[]
for n in range(1,5000):
    D=divisors(n); O=[d for d in D if d%2]
    mid=[d for d in D if 2*d*d>=n and d*d<2*n]
    a=len(O)-len(mid)
    c1=2*len([d for d in O if d*d>2*n])
    c2=len([d for d in O if d*d<2*n and d not in mid])+len([d for d in O if d*d>2*n])
    if a!=c1 or a!=c2: bad.append((n,a,c1,c2))
print(len(bad),bad[:10])
