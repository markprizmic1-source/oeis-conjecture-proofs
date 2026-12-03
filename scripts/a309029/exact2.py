# Exact phi-Selmer groups for E_a: y^2 = x^3 + a x and E_{-4a}, giving rank <= s + s' - 2 with no class groups.
# Torsor for d: N^2 = d M^4 + (a/d) e^4.  Local solubility at odd p | a by residue symbols, at 2 by the
# a residue-class refinement test (see cls), at infinity by signs.
import sys, itertools, random
def v2(n):
    if n==0: return 10**9
    v=0
    while n%2==0: n//=2; v+=1
    return v
def cls(d,b,x0,n,depth=0):
    """Is g(x)=d x^4+b a square in Q_2 for some x in x0+2^n Z_2 ?  Rigorous: a class is decided only when
    every x in it gives the same square class, or when Hensel gives an exact root (N=0)."""
    t=d*x0**4+b
    if t==0: return True
    lam=v2(t); mu=v2(4*d*x0**3)
    if lam>2*mu: return True                       # Hensel: exact root of g in the class of x0
    vx=v2(x0) if x0 else 10**9
    vx=min(vx,n)                                   # every x in the class has valuation >= min(v(x0),n)
    delta=v2(d)+min(n+2+3*vx, 2*n+1+2*vx, 3*n+2+vx, 4*n)   # v(g(x)-g(x0)) >= delta on the class
    if delta>=lam+3: return lam%2==0 and (t>>lam)%8==1
    if depth>200: raise RuntimeError("depth")
    return cls(d,b,x0,n+1,depth+1) or cls(d,b,x0+(1<<n),n+1,depth+1)
def q2sol(d,b):
    """N^2 = d M^4 + b e^4 soluble in Q_2 with (M,e) != (0,0)"""
    return cls(d,b,0,0) or cls(b,d,0,1)           # e=1, M in Z_2 ; or M=1, e in 2Z_2
def factor(n):
    f={};p=2
    while p*p<=n:
        while n%p==0: f[p]=f.get(p,0)+1; n//=p
        p+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
def issq(x,p): return pow(x%p,(p-1)//2,p)==1
def is4(x,p): return pow(x%p,(p-1)//4,p)==1 if p%4==1 else issq(x,p)
def selsize(A, use2=True):
    f=factor(abs(A)); odd=[p for p in f if p!=2]; gens=odd+([2] if 2 in f else [])
    cnt=0
    for mask in itertools.product((0,1),repeat=len(gens)):
        for sg in (1,-1):
            d=sg
            for p,m in zip(gens,mask):
                if m: d*=p
            b=A//d
            if d<0 and b<0: continue
            ok=True
            for p,m in zip(gens,mask):
                if p==2: continue
                v=f[p]
                if not m:
                    if issq(d,p): continue
                    if v==2:
                        if not issq(b//(p*p),p): ok=False
                    else: ok=False
                else:
                    d1=d//p
                    if v==1:
                        if not issq(b,p): ok=False
                    elif v==2:
                        b1=b//p
                        if not is4((-b1*pow(d1,-1,p))%p,p): ok=False
                    else:
                        if not issq(b//(p*p),p): ok=False
                if not ok: break
            if ok and use2 and not q2sol(d,b): ok=False
            cnt+=ok
    return cnt
def bound(a,use2=True):
    c1=selsize(a,use2); c2=selsize(-4*a,use2)
    assert c1&(c1-1)==0 and c2&(c2-1)==0,(a,c1,c2)
    return c1.bit_length()-1 + c2.bit_length()-1 - 2
if __name__=="__main__":
    # self-test of the 2-adic routine against brute force (soluble direction) on random d,b
    random.seed(1); miss=0; n=0; deep=0
    for _ in range(3000):
        d=random.choice([1,-1])*random.choice([1,2,3,5,6,7,10,11,13,14,15]); b=random.randint(-200,200)
        if b==0: continue
        brute=False
        for M in range(64):
            for e in range(64):
                if M%2==0 and e%2==0: continue
                V=d*M**4+b*e**4
                if V==0: brute=True; break
                w=v2(V)
                if w%2==0 and w<=4 and (V>>w)%8==1: brute=True; break
            if brute: break
        n+=1
        if brute and not q2sol(d,b): miss+=1; print("WRONG: insoluble but a solution exists",d,b)
        if (not brute) and q2sol(d,b): deep+=1
    print("2-adic self-test",n,"cases; soluble-by-search but declared insoluble:",miss,"; declared soluble beyond the shallow search:",deep)
