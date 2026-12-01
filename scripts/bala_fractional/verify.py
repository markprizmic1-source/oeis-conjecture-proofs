"""Rigorous verification of the criterion in proof.md for every conjecture in family.py.
Theorem A (p not dividing D): pairing + L(v)=sum eps_i floor(c_i v) >= 0 for all real v.
Lemma B (p | D, D a prime power): per residue class r != 0, v_p is lam*m + mu - (digit sums)/(p-1) with lam>0."""
from fractions import Fraction as F
from math import lcm, gcd
from collections import Counter
from family import FAM
fl=lambda x: x.numerator//x.denominator
def frac(x): return x-fl(x)
def data(top,bot):
    D=1
    for c in top+bot: D=lcm(D,c.denominator)
    return D,[(c,1) for c in top]+[(c,-1) for c in bot]
def pairing(D,T):
    for r in range(D):
        if Counter(frac(c*r) for c,e in T if e>0 and frac(c*r))!=Counter(frac(c*r) for c,e in T if e<0 and frac(c*r)): return r
    return None
def Lmin(D,T):
    L=lambda v: sum(e*fl(c*v) for c,e in T)
    pts={F(0)}
    for c,e in T:
        for N in range(0,int(c*D)+1): pts.add(F(N)/c)
    pts=[v for v in pts if 0<=v<D]
    return min((L(v),v) for v in pts)
def vfact(K,p):
    v=0;q=p
    while q<=K: v+=K//q; q*=p
    return v
def pD(D,T):
    p=[p for p in (2,3,5,7) if D%p==0]; assert len(p)==1; p=p[0]   # D prime power
    out=[]
    for r in range(1,D):
        terms=[]
        for c,e in T:
            A=int(c*D); B=fl(c*r); f=frac(c*r)
            vb=0
            if f:
                b=f.denominator
                while b%p==0: b//=p; vb+=1
                assert vb>=1
            terms.append((A,B,f,e,vb))
        lam=F(sum(e*A for A,B,f,e,vb in terms if f==0),p-1)-sum(e*vb*A for A,B,f,e,vb in terms if f)
        mu=F(sum(e*B for A,B,f,e,vb in terms if f==0),p-1)-sum(e*vb*B for A,B,f,e,vb in terms if f)
        val=lambda m: sum(e*vfact(A*m+B,p) for A,B,f,e,vb in terms if f==0)-sum(e*vb*(A*m+B) for A,B,f,e,vb in terms if f)
        ntop=sum(1 for A,B,f,e,vb in terms if f==0 and e>0)
        # exact tail bound: s_p(K) <= (p-1)*ndigits_p(K) <= (p-1)*(K.bit_length()) ; so val(m) >= lam*m+mu-ntop*bitlen(Kmax)
        Amax=max(t[0] for t in terms); Bmax=max(t[1] for t in terms)
        # g(m)=lam*m+mu-ntop*(log2(Amax*m+Bmax)+1) is convex; s_p(K)<=(p-1)(log_p K+1)<=(p-1)(log2 K+1).
        # pick M1 with g(M1)>0 and g'(M1)=lam-ntop*Amax/((Amax*M1+Bmax)ln2)>0  => g>0 for all m>=M1.
        from math import log2, log
        g=lambda m: float(lam)*m+float(mu)-ntop*(log2(Amax*m+Bmax)+1)
        M1=next(m for m in range(1,10**6) if g(m)>1e-6 and float(lam)-ntop*Amax/((Amax*m+Bmax)*log(2))>1e-9)
        bad=[m for m in range(M1+1) if val(m)<0]
        minv=min(val(m) for m in range(M1+1))
        out.append((r,p,lam,mu,M1,bad,minv))
    return out
if __name__=='__main__':
    allok=True
    for name,(top,bot) in FAM.items():
        D,T=data(top,bot)
        pr=pairing(D,T); lm=Lmin(D,T); pdv=pD(D,T)
        ok = pr is None and lm[0]>=0 and all(x[2]>0 and not x[5] for x in pdv)
        allok&=ok
        print(f"{'PROVED' if ok else 'FAIL  '} {name:38s} D={D} pairing={'ok' if pr is None else pr} minL={lm[0]} " + '; '.join(f"r={x[0]}:p={x[1]} lam={x[2]} M1={x[4]}" for x in pdv))
    print('ALL OK' if allok else 'SOME FAIL')
