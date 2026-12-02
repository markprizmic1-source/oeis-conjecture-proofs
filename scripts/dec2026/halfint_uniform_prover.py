# Exact valuation-margin automaton for affine factorial ratios prod ((a k + b)!)^sg * 2^{e k + f}, all primes,
# using digit-interval classes (cost independent of p) and residue-class uniformity for large p.
from math import lcm, gcd
from halfint_factorial import affine_terms, primes_upto, vp_E
from fractions import Fraction as F
def margin_classes(terms,p):
    start=tuple(b for a,b,sg in terms)
    def trans(state):
        cuts={0}
        for q,(a,b,sg) in zip(state,terms):
            for j in range(1,a+2):
                d=-((-(j*p-q))//a)  # ceil((j p - q)/a)
                if 0<d<p: cuts.add(d)
        out=set()
        for d in sorted(cuts):
            nq=tuple((q+a*d)//p for q,(a,b,sg) in zip(state,terms))
            w=sum(sg*x for x,(a,b,sg) in zip(nq,terms))
            out.add((nq,w))
        return out
    def tail(s):
        tot=0
        while any(s):
            s=tuple(q//p for q in s); tot+=sum(sg*x for x,(a,b,sg) in zip(s,terms))
        return tot
    dist={start:0}; frontier=[start]; it=0; cache={}
    while frontier:
        it+=1
        if it>5000: return None
        nf=set()
        for s in frontier:
            if s not in cache: cache[s]=trans(s)
            for s2,w in cache[s]:
                nd=dist[s]+w
                if s2 not in dist or nd<dist[s2]: dist[s2]=nd; nf.add(s2)
        frontier=list(nf)
    return min(dist[s]+tail(s) for s in dist)
def next_prime_in_class(r,M,lo):
    from sympy import isprime
    x=lo+((r-lo)%M)
    while not isprime(x): x+=M
    return x
def prove_affine(terms,e,f,P1=None):
    A=max(a for a,b,sg in terms); Bm=max(b for a,b,sg in terms)
    M=1
    for a,b,sg in terms: M=lcm(M,a)
    if P1 is None: P1=4*A*A*(A+Bm+2)
    bad=[]
    for p in primes_upto(P1):
        m=margin_classes(terms,p)
        if m is None: bad.append((p,'nc')); continue
        if p==2 and (e or f):
            if e<0 or (e==0 and f+m<0): bad.append((2,'e',e,f,m)); continue
            K0=0
            while e*K0+f+m<0: K0+=1
            if any(vp_E(terms,e,f,k,2)<0 for k in range(K0+1)): bad.append((2,'small k'))
        elif m<0: bad.append((p,m))
    reps=[]
    for r in range(M):
        if gcd(r,M)!=1: continue
        p=next_prime_in_class(r,M,P1+1)
        m=margin_classes(terms,p)
        reps.append((r,p,m))
        if m is None or m<0: bad.append(('class',r,p,m))
    return dict(P1=P1,M=M,nclasses=len(reps),bad=bad)
def prove_halfint(num,den):
    num=[F(x) for x in num]; den=[F(x) for x in den]
    res={}
    for parity in (0,1):
        terms,e,f,bal=affine_terms(num,den,parity)
        if bal: return 'unbalanced'
        res[parity]=prove_affine(terms,e,f)
    return res
