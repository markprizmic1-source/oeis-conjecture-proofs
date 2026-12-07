# A211149: nonsingular 2x2 matrices with entries in [-n,n]; claim 16 | a(n).
# Proof uses S(n) = (4n+1)^2 + 8*sum_m t(m)^2,  t(m) = #{(x,y) in [1,n]^2 : xy = m}.
from collections import Counter
data=[48,496,2112,6016,13808,27248,48896,81152,127280,190576]
for n in range(1,41):
    t=Counter(x*y for x in range(1,n+1) for y in range(1,n+1))
    S=(4*n+1)**2+8*sum(v*v for v in t.values())
    N=(2*n+1)**4-S
    if n<=10: assert N==data[n-1]
    if n<=6:  # brute force cross-check
        R=range(-n,n+1); assert N==sum(1 for a in R for b in R for c in R for d in R if a*d!=b*c)
    assert N%16==0 and S%16==1
print("A211149: 16 | a(n) for n<=40; formula cross-checked by brute force for n<=6")
