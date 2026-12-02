from fractions import Fraction as F
from math import floor, gcd, lcm
def gfun(A,B):
    def g(t): return sum(floor(a*t) for a in A)-sum(floor(b*t) for b in B)
    return g
def primes_upto(N):
    s=bytearray([1])*(N+1); s[0]=s[1]=0
    for i in range(2,int(N**.5)+1):
        if s[i]: s[i*i::i]=bytearray(len(s[i*i::i]))
    return [i for i in range(N+1) if s[i]]
def check(A,B,alpha,beta):
    """Return (landau_min, fails). Each fail is a prime power q and residue m with q | alpha m + beta and g(m/q) < 1.
    Asymptotic classes are checked symbolically; all q below the computed bound explicitly."""
    g=gfun(A,B); D=lcm(*A,*B)
    assert sum(A)==sum(B)
    landau=min(g(F(j,D)) for j in range(D))
    units=[u for u in range(alpha) if gcd(u,alpha)==1] if alpha>1 else [0]
    fails=[]; PB=2
    ks=range(1,alpha+1) if beta>0 else range(0,alpha)
    for k in ks:
        if alpha>1 and not any((k*u-beta)%alpha==0 for u in units): continue
        x=F(k,alpha)
        if beta>0:
            prev=F(-((-x*D)//1)-1,D) if (x*D).denominator==1 else F(floor(x*D),D)
            val=g((prev+x)/2); dist=x-prev
        else:
            nxt=F(floor(x*D)+1,D)
            val=g(x); dist=nxt-x
        PB=max(PB,int(abs(beta)/(alpha*dist))+2)
        if val<1: fails.append(('asymptotic k=%d'%k,val))
    for p in primes_upto(PB):
        if alpha%p==0:
            if beta%p==0: fails.append(('p divides alpha and beta',p))
            continue
        q=p
        while q<=PB:
            for m in range(q):
                if (alpha*m+beta)%q==0 and g(F(m,q))<1: fails.append((q,m,g(F(m,q))))
            q*=p
    return landau,fails
if __name__=='__main__':
    for L in [(4,1),(1,1),(6,-1)]: print('A211419',L,check([6,2],[4,3,1],*L))
