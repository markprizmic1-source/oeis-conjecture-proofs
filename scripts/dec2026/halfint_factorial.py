# Prover for integrality of  E(n) = prod_num Gamma(u n + 1) / prod_den Gamma(w n + 1),  u,w in (1/2)Z, balanced.
from fractions import Fraction as F
from math import floor, gcd, lcm, log2
def primes_upto(N):
    s=bytearray([1])*(N+1); s[0]=s[1]=0
    for i in range(2,int(N**.5)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return [i for i in range(N+1) if s[i]]
def affine_terms(num,den,parity):
    """Return (terms, e, f, sqrtpi_balance): terms = list of (a,b,sign) meaning ((a k + b)!)^sign,
    plus 2^(e k + f) factor; n = 2k + parity."""
    terms=[]; e=0; f=0; bal=0
    for lst,sg in ((num,1),(den,-1)):
        for u in lst:
            # u n = u(2k+parity) = 2u k + u*parity
            A=2*u; Bv=u*parity
            if Bv.denominator==1:
                terms.append((int(A),int(Bv),sg))
            else:
                # half-integer argument X = A k + Bv, N = 2X = 2A k + 2Bv (odd integer); X! = N! sqrt(pi) / (2^N ((N-1)/2)!)
                N_a=int(2*A); N_b=int(2*Bv)
                terms.append((N_a,N_b,sg)); terms.append((int(A),int((N_b-1)//2),-sg))
                e+=-sg*N_a; f+=-sg*N_b; bal+=sg
    return terms,e,f,bal
def vp_fact(m,p):
    s=0; q=p
    while q<=m: s+=m//q; q*=p
    return s
def vp_E(terms,e,f,k,p):
    v=sum(sg*vp_fact(a*k+b,p) for a,b,sg in terms)
    if p==2: v+=e*k+f
    return v
def margin_auto(terms,p):
    """min over k>=0 of sum_levels  sum sg*floor((a k+b)/p^i) minus the a*floor(k/p^i) parts (which cancel when balanced).
    Exact finite automaton on base-p digits of k; state = tuple of q-values."""
    assert sum(sg*a for a,b,sg in terms)==0
    start=tuple(b for a,b,sg in terms)
    def step(state,d):
        nq=tuple((q+a*d)//p for q,(a,b,sg) in zip(state,terms))
        w=sum(sg*q for q,(a,b,sg) in zip(nq,terms))
        return nq,w
    def tail(s):
        tot=0
        while any(s):
            s,w=step(s,0); tot+=w
        return tot
    dist={start:0}; frontier=[start]; it=0
    while frontier:
        it+=1
        if it>20000: return None
        nf=set()
        for s in frontier:
            for d in range(p):
                s2,w=step(s,d); nd=dist[s]+w
                if s2 not in dist or nd<dist[s2]: dist[s2]=nd; nf.add(s2)
        frontier=list(nf)
    return min(dist[s]+tail(s) for s in dist), max(abs(dist[s]) for s in dist), len(dist)
def large_prime_bound(terms):
    """Find P such that for all p > P every Landau level contribution is >= 0; return (P, minlevel)."""
    # level contribution for level i (beyond integer parts): sum sg*floor(a t + b*delta), t in [0,1), delta=p^-i <= 1/P
    pts=set()
    crit=[]
    for (a1,b1,s1) in terms:
        for (a2,b2,s2) in terms:
            for j1 in range(0,a1+1):
                for j2 in range(0,a2+1):
                    den=b1*a2-b2*a1
                    if den!=0:
                        dl=F(j1*a2-j2*a1,den)
                        if dl>0: crit.append(dl)
    dmax=min(crit+[F(1,2)])/2
    def level(t,delta): return sum(sg*floor(a*t+b*delta) for a,b,sg in terms)
    # breakpoints at (j - b delta)/a for delta = dmax (order is fixed for 0<delta<=dmax)
    delta=dmax
    bps=sorted(set([F(0),F(1)]+[ (F(j)-b*delta)/a for a,b,sg in terms for j in range(0,a+2) if 0<=(F(j)-b*delta)/a<=1]))
    mn=min(level((x+y)/2,delta) for x,y in zip(bps,bps[1:]))
    mn=min(mn,min(level(x,delta) for x in bps if x<1))
    P=int(1/dmax)+1
    return P,mn
def prove(num,den,verbose=False):
    num=[F(x) for x in num]; den=[F(x) for x in den]
    res={}
    for parity in (0,1):
        terms,e,f,bal=affine_terms(num,den,parity)
        if bal!=0: return ('sqrt(pi) unbalanced',parity)
        P,mn=large_prime_bound(terms)
        out={'P':P,'large_p_level_min':mn,'e':e,'f':f}
        bad=[]
        for p in primes_upto(P):
            r=margin_auto(terms,p)
            if r is None: bad.append((p,'no convergence')); continue
            m,W,ns=r
            if p==2 and (e!=0 or f!=0):
                # margin(k) = e k + f + levels(k) >= e k + f + m ; need e>=0; check small k directly up to where e k + f + m >=0
                if e<0: bad.append((2,'e<0',e)); continue
                if e==0:
                    if f+m<0: bad.append((2,'margin',f+m))
                    out['p2']=dict(levels_min=m,K0=None); continue
                K0=0
                while e*K0+f+m<0: K0+=1
                for k in range(0,K0+1):
                    if vp_E(terms,e,f,k,2)<0: bad.append((2,'k',k)); break
                out['p2']=dict(levels_min=m,K0=K0)
            else:
                if m<0: bad.append((p,m))
        out['bad']=bad
        res['even' if parity==0 else 'odd']=out
    return res
if __name__=='__main__':
    # A347856: (6n)! (n/2)! / ((4n)! (3n/2)! n!)
    print(prove([6,F(1,2)],[4,F(3,2),1]))
