# rational functions over Z as (num, den) integer coefficient lists
def padd(a,b):
    n=max(len(a),len(b)); return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(n)]
def pmul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b): r[i+j]+=x*y
    return r
def pneg(a): return [-c for c in a]
def ppow(a,k):
    r=[1]
    for _ in range(k): r=pmul(r,a)
    return r
def trim(a):
    while len(a)>1 and a[-1]==0: a=a[:-1]
    return a
class R:
    def __init__(s,n,d=[1]): s.n=trim(list(n)); s.d=trim(list(d))
    def __add__(s,o): o=o if isinstance(o,R) else R([o]); return R(padd(pmul(s.n,o.d),pmul(o.n,s.d)),pmul(s.d,o.d))
    __radd__=__add__
    def __sub__(s,o): o=o if isinstance(o,R) else R([o]); return s+R(pneg(o.n),o.d)
    def __mul__(s,o): o=o if isinstance(o,R) else R([o]); return R(pmul(s.n,o.n),pmul(s.d,o.d))
    __rmul__=__mul__
    def __truediv__(s,o): o=o if isinstance(o,R) else R([o]); return R(pmul(s.n,o.d),pmul(s.d,o.n))
    def __pow__(s,k): return R(ppow(s.n,k),ppow(s.d,k))
    def comp(s,G):  # s(G)
        dn=len(s.n)-1; dd=len(s.d)-1; D=max(dn,dd)
        U,V=G.n,G.d
        num=[0]; den=[0]
        for i,c in enumerate(s.n):
            if c: num=padd(num,[c*t for t in pmul(ppow(U,i),ppow(V,D-i))])
        for i,c in enumerate(s.d):
            if c: den=padd(den,[c*t for t in pmul(ppow(U,i),ppow(V,D-i))])
        return R(num,den)
X=R([0,1])
def eqmod(L,Rr,m):
    num=padd(pmul(L.n,Rr.d),pneg(pmul(Rr.n,L.d)))
    from math import gcd
    ok=gcd(L.d[0],m)==1 and gcd(Rr.d[0],m)==1
    return ok and all(c%m==0 for c in num), len(num)
def strip(r):
    n,d=r.n,r.d
    while n and d and n[0]==0 and d[0]==0: n=n[1:]; d=d[1:]
    return R(n,d)
