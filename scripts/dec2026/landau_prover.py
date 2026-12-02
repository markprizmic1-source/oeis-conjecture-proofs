# Automated rigorous proof of  v_p( C*R(n) ) >= v_p( prod_j L_j(n) )  for all n>=1 and all primes p,
# R(n) = prod (a n)!/prod (b n)!.  Strategy per prime p:
#  * levels i: bracket g(t_i), t_i = frac(n/p^i) (Landau). v_p(L_j(n)) = #{i: p^i | L_j(n)}.
#  * "charged" levels must have g >= (#L_j charged there). Local failures are finitely many (small p^i) [check()].
#  * deficiency for each residue class n mod p^I (I = max failing level) computed exactly.
#  * compensation: disjoint p-octaves [x,px) inside (0, min(1/p, tau)) on which g>=1; each yields an uncharged level.
from fractions import Fraction as F
from math import floor, gcd, lcm, log
from landau_brackets import gfun, primes_upto, check
def octaves(g,D,p,tau):
    # region where g>=1 inside (0,tau): union of [j/D,(j+1)/D)
    comps=[]; j=0
    while F(j,D)<tau:
        if g(F(j,D))>=1:
            s=F(j,D)
            while F(j,D)<tau and g(F(j,D))>=1: j+=1
            comps.append((s,min(F(j,D),tau)))
        else: j+=1
    cnt=0
    for s,e in comps:
        if s==0: continue
        x=s
        while x*p<=e: cnt+=1; x*=p
    return cnt
def prove(A,B,Ls,C,Nmax_check=2000):
    g=gfun(A,B); D=lcm(*A,*B)
    report={}
    # collect local failures for each L
    bad={}
    allq=set()
    for (al,be) in Ls:
        _,f=check(A,B,al,be)
        for x in f:
            if isinstance(x[0],str): return ('asymptotic failure',(al,be),x)
            q,m,val=x; allq.add(q)
    # also joint charging (two L's at same level) -> handle by brute residue enumeration below
    ps=sorted({q for q in allq}|set())
    primes=set()
    for q in allq:
        for p in primes_upto(q):
            if q%p==0: primes.add(p)
    # tau: for n>=1, t_i < tau implies p^i > max_j L_j(n)
    tau=min(F(1,al+be) for (al,be) in Ls)
    for p in sorted(primes):
        vC=0; c=C
        while c%p==0: c//=p; vC+=1
        I=1
        while p**I<=max(allq): I+=1
        mod=p**I
        # max deficiency over residues r mod p^I, counting levels i<=I-? : levels i with p^i<=max(allq) are fully determined by r
        maxdef=0
        for r in range(mod):
            d=0
            for i in range(1,I+1):
                q=p**i
                if q>max(allq): break
                charge=sum(1 for (al,be) in Ls if (al*r+be)%q==0)
                gi=g(F(r%q,q))
                if charge>gi: d+=charge-gi
            maxdef=max(maxdef,d)
        oc=octaves(g,D,p,min(tau,F(1,p)))
        report[p]=(maxdef,vC,oc, maxdef<=vC+oc)
    return report
if __name__=='__main__':
    print('A211419 n+1',prove([6,2],[4,3,1],[(1,1)],5))

def min_hits(g,D,p,tau):
    """min over s in [1/p,1) of #{k>=0: s/p^k in (0,tau) and g(s/p^k)>=1}. Exact via breakpoints."""
    # R components
    R=[]; j=0
    while F(j,D)<tau:
        if g(F(j,D))>=1:
            s=F(j,D)
            while F(j,D)<tau and g(F(j,D))>=1: j+=1
            R.append((s,min(F(j,D),tau)))
        else: j+=1
    if not R or R[0][0]==0 and len(R)==1 and R[0][1]==0: return 0
    minleft=min(a for a,b in R if a>0) if any(a>0 for a,b in R) else None
    if minleft is None: return 0
    K=0
    while F(1,p)/p**K>=minleft/p: K+=1
    pts={F(1,p),F(1)}
    for k in range(K+1):
        for a,b in R:
            for x in (a*p**k,b*p**k):
                if F(1,p)<x<1: pts.add(x)
    pts=sorted(pts); best=None
    for u,v in zip(pts,pts[1:]):
        s=(u+v)/2; c=0
        for k in range(K+1):
            t=s/p**k
            if 0<t<tau and any(a<=t<b for a,b in R): c+=1
        best=c if best is None else min(best,c)
    return best
def prove2(A,B,Ls,C):
    g=gfun(A,B); D=lcm(*A,*B)
    allq=set()
    for (al,be) in Ls:
        _,f=check(A,B,al,be)
        for x in f:
            if isinstance(x[0],str): return ('asymptotic failure',(al,be),x)
            allq.add(x[0])
    primes=set(p for q in allq for p in primes_upto(q) if q%p==0)
    tau=min(F(1,al+be) for (al,be) in Ls)
    rep={}
    for p in sorted(primes):
        vC=0; c=C
        while c%p==0: c//=p; vC+=1
        Q=max(q for q in allq if q%p==0)
        I=1
        while p**I<=Q: I+=1
        maxdef=0
        for r in range(p**I):
            d=0
            for i in range(1,I+1):
                q=p**i
                if q>Q: break
                charge=sum(1 for (al,be) in Ls if (al*r+be)%q==0)
                gi=g(F(r%q,q))
                if charge>gi: d+=charge-gi
            maxdef=max(maxdef,d)
        h=min_hits(g,D,p,tau)
        rep[p]=(maxdef,vC,h,maxdef<=vC+h)
    return rep
