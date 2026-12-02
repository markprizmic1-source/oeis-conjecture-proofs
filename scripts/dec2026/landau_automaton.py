# Exact digit-automaton prover for  v_p( C * prod (a n)! / prod (b n)! ) >= sum_j v_p(alpha_j n + beta_j)  for all n>=0.
# Landau: v_p(R(n)) = sum_{i>=1} g(t_i), t_i = frac(n/p^i), t_{i+1} = (d_i + t_i)/p (digits d_i of n, least significant first).
# g is constant on cells [j/D,(j+1)/D); the image of a cell under t->(d+t)/p lies inside cell floor((d*D+j)/p). So
# cell(t_{i+1}) = floor((d*D + cell(t_i))/p) exactly.  Charges: p^i | alpha m_i + beta  <=>  c_i=(alpha m_i+beta)/p^i integral,
# c_{i+1} = (c_i + alpha d_i)/p.  Exact finite graph; min-plus shortest path = exact min over n of the valuation margin.
from math import floor, lcm
from fractions import Fraction as F
def gcell(A,B,D):
    return [sum((a*j)//D for a in A)-sum((b*j)//D for b in B) for j in range(D)]
def margin(A,B,Ls,p,vC=0):
    D=lcm(*A,*B); G=gcell(A,B,D)
    DEAD=None
    def step(state,d):
        j,cs=state
        j2=(d*D+j)//p
        cs2=[]; ch=0
        for (al,be),c in zip(Ls,cs):
            if c is DEAD: cs2.append(DEAD); continue
            x=c+al*d
            if x%p==0: cs2.append(x//p); ch+=1
            else: cs2.append(DEAD)
        return (j2,tuple(cs2)), G[j2]-ch
    start=(0,tuple(be for (al,be) in Ls))
    # zero tail cost from a state
    def tail(s):
        tot=0; seen=0
        while not (s[0]==0 and all(c is DEAD for c in s[1])):
            s,w=step(s,0); tot+=w; seen+=1
            if seen>10000: raise Exception('tail loop')
        return tot
    # Bellman-Ford style relaxation over reachable states
    dist={start:0}; frontier=[start]; it=0
    while frontier:
        it+=1
        if it>5000: return ('possible negative cycle',None)
        nf=[]
        for s in frontier:
            for d in range(p):
                s2,w=step(s,d)
                nd=dist[s]+w
                if s2 not in dist or nd<dist[s2]:
                    dist[s2]=nd; nf.append(s2)
        frontier=list(set(nf))
    best=min(dist[s]+tail(s) for s in dist)
    return best+vC, len(dist)
def prove(A,B,Ls,C,pmax=None):
    # primes to check: all primes up to bound where local failures can occur, plus resultant primes; others handled by local check
    from landau_brackets import check, primes_upto
    ps=set()
    for (al,be) in Ls:
        _,f=check(A,B,al,be)
        for x in f:
            if isinstance(x[0],str): ps.add(('asym',x))
            else:
                q=x[0]
                for p in primes_upto(q):
                    if q%p==0: ps.add(p)
    for (a1,b1) in Ls:
        for (a2,b2) in Ls:
            r=abs(a1*b2-a2*b1)
            for p in primes_upto(max(r,2)):
                if r and r%p==0: ps.add(p)
    out={}
    for p in sorted(x for x in ps if isinstance(x,int)):
        vC=0; c=C
        while c%p==0: c//=p; vC+=1
        out[p]=margin(A,B,Ls,p,vC)
    asym=[x for x in ps if not isinstance(x,int)]
    return out,asym
if __name__=='__main__':
    print(prove([6,2],[4,3,1],[(1,1)],5))
    print(prove([6,2],[4,3,1],[(1,1)],1))
