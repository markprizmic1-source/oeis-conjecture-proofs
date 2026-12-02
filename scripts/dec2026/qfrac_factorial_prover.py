# Integrality prover for  E(n) = prod_num (c n)! / prod_den (c n)!,  c in Q_{>0} with denominators q_t,
# where Gamma-constants cancel (multiset of fractional parts balanced).  Proof per residue s = n mod Q, n = Q k + s.
from fractions import Fraction as F
from math import gcd, lcm
from sympy import isprime, n_order
def primes_upto(N):
    sv=bytearray([1])*(N+1); sv[0]=sv[1]=0
    for i in range(2,int(N**.5)+1):
        if sv[i]: sv[i*i::i]=bytearray(len(sv[i*i::i]))
    return [i for i in range(N+1) if sv[i]]
def setup(num,den,Q,s):
    """terms: list of dict(a,b,sg,q,r): x = a k + b + r/q  (0<=r<q, gcd(r,q)=1 or r=0,q=1)."""
    T=[]
    for lst,sg in ((num,1),(den,-1)):
        for c in lst:
            c=F(c); x0=c*s; a=c*Q
            assert a.denominator==1
            b=x0.numerator//x0.denominator; fr=x0-b
            q=fr.denominator; r=fr.numerator
            T.append(dict(a=int(a),b=int(b),sg=sg,q=q,r=r))
    # Gamma constant balance
    from collections import Counter
    C=Counter()
    for t in T:
        if t['r']: C[(t['q'],t['r'])]+=t['sg']
    assert all(v==0 for v in C.values()), ('unbalanced constants',C)
    assert sum(t['sg']*t['a'] for t in T)==0
    return T
def vp_int(x,p):
    k=0
    while x%p==0 and x: x//=p; k+=1
    return k
def vp_term_exact(t,k,p):
    """v_p of Gamma(x+1)/Gamma(r/q+1), x = a k + b + r/q."""
    m=t['a']*k+t['b']
    if t['r']==0:
        s=0; pp=p
        while pp<=m: s+=m//pp; pp*=p
        return s
    q,r=t['q'],t['r']
    return sum(vp_int(q*j+r,p) for j in range(1,m+1)) - m*vp_int(q,p)
def vp_exact(T,k,p): return sum(t['sg']*vp_term_exact(t,k,p) for t in T)
def gamma_digits(t,p):
    """periodic base-p digits (LSB first) of gamma = -r/q in Z_p (p not dividing q); returns block of length T."""
    q,r=t['q'],t['r']
    Tn=n_order(p,q) if q>1 else 1
    N=r*(p**Tn-1)//q
    dg=[]
    for _ in range(Tn): dg.append(N%p); N//=p
    return dg
def margin(T,p):
    """exact min over k>=0 of v_p(E) for primes p not dividing any q_t; finite automaton with digit classes."""
    fr=[i for i,t in enumerate(T) if t['r']]
    G={i:gamma_digits(T[i],p) for i in fr}
    per=1
    for i in fr: per=lcm(per,len(G[i]))
    # state: (carries tuple, cmps tuple for fractional terms (0:<,1:>=), pos mod per)
    E0={i:vp_int(T[i]['r'],p) for i in fr}
    cap=max([E0[i] for i in fr]+[0])+1
    start=(tuple(t['b'] for t in T), tuple(1 for i in fr), 0, 0)
    def trans(state):
        car,cmp,pos,lev=state
        cuts={0}
        for c,t in zip(car,T):
            a=t['a']
            for j in range(0,a+2):
                for off in (0,):
                    d=-((-(j*p-c))//a) if a else 0
                    if 0<d<p: cuts.add(d)
        # digit-of-m thresholds vs gamma digits: (c + a d) mod p compared with g: crossing at d where c + a d = j p + g (+1)
        for idx,i in enumerate(fr):
            t=T[i]; a=t['a']; c=car[i]; g=G[i][pos%len(G[i])]
            for j in range(0,a+2):
                for gg in (g,g+1):
                    d=-((-(j*p+gg-c))//a)
                    if 0<d<p: cuts.add(d)
        out=set()
        for d in sorted(cuts):
            ncar=[]; ncmp=[]; w=0
            for c,t in zip(car,T):
                ncar.append((c+t['a']*d)//p)
            ncar=tuple(ncar)
            for idx,i in enumerate(fr):
                t=T[i]; c=car[i]; dm=(c+t['a']*d)%p; g=G[i][pos%len(G[i])]
                ncmp.append(1 if dm>g else (0 if dm<g else cmp[idx]))
            ncmp=tuple(ncmp)
            # level weight: sum sg*(carry_{i+1}) + for fractional terms sg*[m mod p^{i+1} >= c_{i+1}] ; with c=0 -> p^i (never)
            w=sum(t['sg']*x for x,t in zip(ncar,T))
            for idx,i in enumerate(fr):
                if lev+1>E0[i]: w+=T[i]['sg']*ncmp[idx]
            out.add(((ncar,ncmp,(pos+1)%per,min(lev+1,cap)),w))
        return out
    # NOTE zero-gamma prefix: if gamma ≡ 0 mod p^{i}, the true count uses c=p^i, i.e. indicator 0 instead of (cmp EQ->1).
    def tail(state):
        # remaining digits all zero; stop when carries zero and pattern of cmps stabilizes -> but indicator terms continue!
        # with k's remaining digits 0, m's digits come only from carries; once carries are 0, m mod p^i = m (fixed) < c_i eventually
        tot=0; s=state; steps=0
        while True:
            car,cmp,pos,lev=s
            if not any(car) and all(x==0 for x in cmp) and lev>=cap: break
            (s,w),=[x for x in trans_zero(s)]
            tot+=w; steps+=1
            if steps>200: return None
        return tot
    def trans_zero(state):
        car,cmp,pos,lev=state
        ncar=tuple(c//p for c in car)
        ncmp=[]
        for idx,i in enumerate(fr):
            dm=car[i]%p; g=G[i][pos%len(G[i])]
            ncmp.append(1 if dm>g else (0 if dm<g else cmp[idx]))
        ncmp=tuple(ncmp)
        w=sum(t['sg']*x for x,t in zip(ncar,T))+sum(T[i]['sg']*ncmp[idx] for idx,i in enumerate(fr) if lev+1>E0[i])
        return [((ncar,ncmp,(pos+1)%per,min(lev+1,cap)),w)]
    dist={start:0}; frontier=[start]; it=0; cache={}
    while frontier:
        it+=1
        if it>3000: return 'negcycle'
        nf=set()
        for s in frontier:
            if s not in cache: cache[s]=trans(s)
            for s2,w in cache[s]:
                nd=dist[s]+w
                if s2 not in dist or nd<dist[s2]: dist[s2]=nd; nf.add(s2)
        frontier=list(nf)
    best=None
    for s,v in dist.items():
        tl=tail(s)
        if tl is None: return 'tailfail'
        best=v+tl if best is None else min(best,v+tl)
    return best

def margin_general(T,p):
    """Terms with p | q_t are linear (-v_p(q_t)*(a k + b)); others go to the automaton. Returns (min over k) or status."""
    lin=[t for t in T if t['r'] and t['q']%p==0]
    rest=[t for t in T if not (t['r'] and t['q']%p==0)]
    e=-sum(t['sg']*vp_int(t['q'],p)*t['a'] for t in lin)
    f=-sum(t['sg']*vp_int(t['q'],p)*t['b'] for t in lin)
    # automaton on 'rest' requires balance of a's within rest? the a*floor(k/p^i) parts: sum over rest of sg*a must be 0
    sa=sum(t['sg']*t['a'] for t in rest)
    m=margin(rest,p) if rest else 0
    if not isinstance(m,int):
        if not lin: return m
        # crude fallback: all rest terms are integer factorials (p | q for fractional ones) or fractional with p∤q.
        if any(t['r'] for t in rest): return m
        from math import log
        c=F(sa,p-1)+e
        if c<=0: return ('crude c<=0',c)
        def lb(k):
            v=e*k+f
            for t in rest:
                X=t['a']*k+t['b']
                if t['sg']>0: v+=F(X,p-1)-(log(X+1)/log(p)+1)
                else: v-=F(X,p-1)
            return v
        K0=1
        while not all(lb(K0*2**j)>=0 for j in range(0,4)): K0+=1
        # lb(k) - lb(K0) increasing for k>=K0 once c*k dominates the log terms: ensure derivative positive
        nnum=sum(1 for t in rest if t['sg']>0)
        while float(c)*K0*log(p) < nnum*2: K0+=1
        mn=min(vp_exact(T,k,p) for k in range(K0+1))
        return mn if mn<0 else 0
    if sa==0:
        if e<0: return ('e<0',e)
        if e==0: return f+m
        K0=0
        while e*K0+f+m<0: K0+=1
        return min([vp_exact(T,k,p) for k in range(K0+1)]+[f+m] if K0==0 else [vp_exact(T,k,p) for k in range(K0+1)])
    from math import log, ceil
    c=F(sa,p-1)+e
    if c<=0: return ('c<=0',c)
    # margin(k) >= m + c*k + f - max(sa,0)*nd(k), nd(k)=#base-p digits <= log_p(k)+1.
    # h(k)=c*k - max(sa,0)*(log_p k + 1) is increasing for k >= k1 = max(sa,0)/(c*ln p)
    sp=max(sa,0)
    k1=int(ceil(sp/(float(c)*log(p))))+1
    K0=max(k1,1)
    while m+c*K0+f-sp*(log(K0)/log(p)+1)<0: K0+=1
    mn=min(vp_exact(T,k,p) for k in range(K0+1))
    return mn if mn<0 else 0
