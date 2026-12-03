# lambda-Selmer group of E_m: x^3+y^3=m over K=Q(omega), lambda=sqrt(-3)-isogeny (mult by 1-omega).
# rank_Z E_m(Q) <= dim_F3 Sel - 1.   Elements x+y*w, w^2 = -1-w, stored as (x,y).
import itertools, sys
from functools import lru_cache
def mul(a,b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]-a[1]*b[1])
def powe(a,n):
    r=(1,0)
    while n:
        if n&1: r=mul(r,a)
        a=mul(a,a); n>>=1
    return r
LAM=(1,-1)   # 1-w, norm 3
def divlam(a):   # exact division by 1-w if divisible else None.  1/(1-w) = (2+w)/3
    x,y=mul(a,(2,1))
    if x%3 or y%3: return None
    return (x//3,y//3)
def vallam(a):
    v=0
    while True:
        b=divlam(a)
        if b is None: return v,a
        a=b; v+=1
# --- unit classes mod cubes at lambda: (Z/9)[w]^* / cubes  (order 27, -1 is a cube)
def red9(a): return (a[0]%9,a[1]%9)
units9=[(x,y) for x in range(9) for y in range(9) if (x*x-x*y+y*y)%3]
cubes9=set(red9(powe(u,3)) for u in units9)
assert len(cubes9)==2
gens=[]; table={}
def build():
    span={c:(0,0,0) for c in cubes9}
    for u in units9:
        if u in span: continue
        idx=len(gens); gens.append(u); new={}
        for s,vec in span.items():
            for e in (1,2):
                t=red9(mul(s,powe(u,e))); v=list(vec); v[idx]=e; new[t]=tuple(v)
        span.update(new)
        if len(span)==54: break
    assert len(span)==54 and len(gens)==3
    return span
table=build()
def lamclass(a):
    """class of a in K_lam^*/cubes as vector in F3^4: (val mod 3, unit dlog)"""
    v,u=vallam(a)
    return (v%3,)+table[red9(u)]
def normval(a):
    """multiply by cube power of lambda so valuation in 0..2 ; a given as (val,unit)"""
    return a
@lru_cache(None)
def local_lambda_subgroup(mclass):
    """mclass: F3^4 class of m.  Return list of beta classes (F3^4) with u^3+beta v^3+(m/beta) w^3=0 solvable in K_lam."""
    # representatives
    inv={}
    for u,vec in table.items(): inv.setdefault(vec,u)
    def rep(c):
        return powe(LAM,c[0]), inv[c[1:]], c[0]          # (lambda^k, unit, k)
    reps=[(x,y) for x in range(9) for y in range(9)]
    cub=[powe(r,3) for r in reps]
    sols=[]
    for bc in itertools.product(range(3),repeat=4):
        gc=tuple((mclass[i]-bc[i])%3 for i in range(4))
        coefs=[((1,0),0)]
        for c in (bc,gc):
            lk,u,k=rep(c); coefs.append((mul(lk,u),k))
        ok=False
        for i in range(3):
            j,k=[t for t in range(3) if t!=i]
            cj=coefs[j][0]; ck=coefs[k][0]; ci,vi=coefs[i]
            target=lamclass(ci)[1:]
            tj=[mul(cj,c) for c in cub]; tk=[mul(ck,c) for c in cub]
            for a in tj:
                for b in tk:
                    s=(-(a[0]+b[0]),-(a[1]+b[1]))
                    if s==(0,0): continue
                    v,u=vallam(s)
                    if v!=vi: continue
                    if table[red9(u)]==target: ok=True;break
                if ok: break
            if ok: break
        if ok: sols.append(bc)
    # must be a subgroup of order 9
    S=set(sols)
    assert (0,0,0,0) in S, mclass
    for a in S:
        for b in S:
            assert tuple((a[i]+b[i])%3 for i in range(4)) in S
    assert len(S)==9,(mclass,len(S))
    return sols
# --- global part
def factor(n):
    f={};d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
def split_prime(p):
    # find r with r^2+r+1=0 mod p, then reduce lattice {(x,y): x+y r = 0 mod p}
    g=2
    while pow(g,(p-1)//3,p)==1: g+=1
    r=pow(g,(p-1)//3,p)
    # Gauss reduction w.r.t. norm x^2-xy+y^2
    N=lambda v:v[0]*v[0]-v[0]*v[1]+v[1]*v[1]
    B=lambda u,v:2*u[0]*v[0]-u[0]*v[1]-u[1]*v[0]+2*u[1]*v[1]
    u=(p,0); v=((-r)%p,1)
    while True:
        if N(u)<N(v): u,v=v,u
        t=round(B(u,v)/(2*N(v)))  if N(v) else 0
        # use exact integer rounding
        num=B(u,v); den=2*N(v); t=(2*num+den)//(2*den)
        nu=(u[0]-t*v[0],u[1]-t*v[1])
        if N(nu)>=N(u): break
        u=nu
    w=v if N(v)==p else u
    assert N(w)==p
    return w,r
def chi_split(alpha,pi,p):
    a,b=pi; r=(-a*pow(b,-1,p))%p
    val=(alpha[0]+alpha[1]*r)%p
    assert val
    t=pow(val,(p-1)//3,p)
    return {1:0,r:1,(r*r)%p:2}[t]
def chi_inert(alpha,q):
    def mm(a,b): return ((a[0]*b[0]-a[1]*b[1])%q,(a[0]*b[1]+a[1]*b[0]-a[1]*b[1])%q)
    r=(1,0); a=(alpha[0]%q,alpha[1]%q); n=(q*q-1)//3
    while n:
        if n&1: r=mm(r,a)
        a=mm(a,a); n>>=1
    return {(1,0):0,(0,1):1,(q-1,q-1):2}[r]
def rank3(M):
    M=[list(r) for r in M]; rk=0
    if not M: return 0
    nc=len(M[0])
    for c in range(nc):
        piv=None
        for i in range(rk,len(M)):
            if M[i][c]%3: piv=i;break
        if piv is None: continue
        M[rk],M[piv]=M[piv],M[rk]
        inv=1 if M[rk][c]%3==1 else 2
        M[rk]=[(x*inv)%3 for x in M[rk]]
        for i in range(len(M)):
            if i!=rk and M[i][c]%3:
                f=M[i][c]; M[i]=[(M[i][k]-f*M[rk][k])%3 for k in range(nc)]
        rk+=1
    return rk
def selmer(m, relaxed=False):
    f=factor(m)
    assert all(e<3 for e in f.values())
    primes=[]   # (kind, p, pi, e)
    for p,e in f.items():
        if p==3: continue
        if p%3==1:
            pi,r=split_prime(p); pib=(pi[0]-pi[1],-pi[1])
            primes.append(('s',p,pi,e,pib)); primes.append(('s',p,pib,e,pi))
        else: primes.append(('i',p,(p,0),e,None))
    G=[(0,1),LAM]+[P[2] for P in primes]     # generators: omega, lambda, primes
    rows=[]
    for i,P in enumerate(primes):
        kind,p,pi,e,pib=P
        ch=(lambda a: chi_split(a,pi,p)) if kind=='s' else (lambda a: chi_inert(a,p))
        row=[]
        for j,g in enumerate(G):
            if j==i+2:
                if kind=='s':
                    mu=(ch((m//p**e,0))+e*ch(pib))%3
                else: mu=0
                einv=1 if e==1 else 2
                row.append((-einv*mu)%3)
            else: row.append(ch(g))
        rows.append(row)
    if not relaxed:
        mc=lamclass((m,0)); L=local_lambda_subgroup(mc)
        # annihilator of L in F3^4 : functionals f with f(l)=0 for all l in L
        ann=[f for f in itertools.product(range(3),repeat=4) if any(f) and all(sum(f[i]*l[i] for i in range(4))%3==0 for l in L)]
        # pick 2 independent
        f1=ann[0]; f2=next(f for f in ann if rank3([f1,f])==2)
        cl=[lamclass(g) for g in G]
        for fn in (f1,f2): rows.append([sum(fn[i]*c[i] for i in range(4))%3 for c in cl])
    return len(G)-rank3(rows)
if __name__=="__main__":
    for m in [6,7,9,12,13,15,19,30,657,1729,9902523]:
        print(m, selmer(m), selmer(m,True))
