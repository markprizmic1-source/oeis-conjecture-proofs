# exact check a(n) integer for n<=N using Pochhammer pairing (exact rationals)
import sys
from fractions import Fraction as F
from math import factorial, lcm
from family import FAM
def value(top,bot,n):
    # group by fractional part; Gamma(K+f+1)=Gamma(f+1)*prod_{j=1..K}(j+f)
    from collections import defaultdict
    g=defaultdict(lambda:[[],[]])
    for e,L in ((0,top),(1,bot)):
        for c in L:
            x=c*n; K=x.numerator//x.denominator; f=x-K; g[f][e].append(K)
    v=F(1)
    for f,(T,B) in g.items():
        if f!=0 and len(T)!=len(B): return None
        def pr(K):
            if f==0: return F(factorial(K))
            r=F(1)
            for j in range(1,K+1): r*=j+f
            return r
        for K in T: v*=pr(K)
        for K in B: v/=pr(K)
    return v
N=int(sys.argv[1])
for k,(t,b) in FAM.items():
    bad=[];irr=[]
    for n in range(N+1):
        v=value(t,b,n)
        if v is None: irr.append(n)
        elif v.denominator!=1: bad.append(n)
    print(f'{k:40s} nonint:{bad[:5]} unpaired:{irr[:5]}')
