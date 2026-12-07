"""Exact finite algebra for Hurwitz (e.g.f.) series mod p whose coefficients are eventually periodic.

Basis: g(i,c) = gamma_i(x) * exp(c x)  (i < M = p^e, c in F_p), with Hurwitz coefficients
       [x^n/n!] g(i,c) = C(n,i) * c^(n-i)   (for c = 0: [n == i]).
Closed under products because C(i+j,i) == 0 (mod p) whenever i,j < p^e <= i+j (Kummer).
An element is a dict {(i,c): coef mod p}.
"""
from math import comb
class HA:
    def __init__(s,p,M):
        s.p=p; s.M=M
    def el(s,d): return {k:v%s.p for k,v in d.items() if v%s.p}
    def add(s,*xs):
        out={}
        for x in xs:
            for k,v in x.items(): out[k]=(out.get(k,0)+v)%s.p
        return s.el(out)
    def scal(s,a,x): return s.el({k:a*v for k,v in x.items()})
    def mul(s,x,y):
        out={}
        for (i,c),u in x.items():
            for (j,d),v in y.items():
                if i+j>=s.M:
                    assert comb(i+j,i)%s.p==0
                    continue
                k=(i+j,(c+d)%s.p); out[k]=(out.get(k,0)+u*v*comb(i+j,i))%s.p
        return s.el(out)
    def one(s): return {(0,0):1}
    def gx(s,i): return {(i,0):1}            # gamma_i(x) = x^i/i!
    def ex(s,c): return s.el({(0,c%s.p):1})    # exp(c x)
    def coeff(s,x,n):
        t=0
        for (i,c),v in x.items():
            if n<i: continue
            t+=v*comb(n,i)*(pow(c,n-i,s.p) if c else (1 if n==i else 0))
        return t%s.p
    def seq(s,x,N): return [s.coeff(x,n) for n in range(N)]
    def D(s,x):
        out={}
        for (i,c),v in x.items():
            if i>0: out[(i-1,c)]=(out.get((i-1,c),0)+v)%s.p
            if c: out[(i,c)]=(out.get((i,c),0)+v*c)%s.p
        return s.el(out)
    def from_seq(s,f,check=None):
        """f: function n -> value mod p, defined for all n. Solve on n < M*p, verify on n < check."""
        keys=[(i,c) for c in range(s.p) for i in range(s.M)]
        K=len(keys); N=K
        rows=[[ (comb(n,i)*(pow(c,n-i,s.p) if c else (1 if n==i else 0)))%s.p for (i,c) in keys]+[f(n)%s.p] for n in range(N)]
        # gaussian elimination mod p
        p=s.p; piv=[]; r=0
        for col in range(K):
            pr=next((q for q in range(r,N) if rows[q][col]%p),None)
            if pr is None: continue
            rows[r],rows[pr]=rows[pr],rows[r]
            inv=pow(rows[r][col],p-2,p)
            rows[r]=[(v*inv)%p for v in rows[r]]
            for q in range(N):
                if q!=r and rows[q][col]%p:
                    m=rows[q][col]; rows[q]=[(a-m*b)%p for a,b in zip(rows[q],rows[r])]
            piv.append(col); r+=1
        sol={}
        for q,col in enumerate(piv): sol[keys[col]]=rows[q][K]
        x=s.el(sol)
        chk=check or 4*K
        for n in range(chk): assert s.coeff(x,n)==f(n)%p, ("not representable",n)
        return x
    def nilpow(s,A,m):
        """A^m for A with A(0)=1 (constant term), using A=1+B, B^p=0: sum_{k<p} C(m,k) B^k."""
        B=s.add(A,s.scal(-1,s.one())); out=s.one(); Bk=s.one()
        for k in range(1,s.p):
            Bk=s.mul(Bk,B); out=s.add(out,s.scal(comb(m,k),Bk))
        return out
    def xpow(s,j):  # x^j = j! gamma_j(x)
        from math import factorial
        return s.scal(factorial(j),s.gx(j)) if j<s.M else {}
    def sel(s,r,mod):  # sum_{n == r (mod mod)} gamma_n(x), mod must divide (period representable)
        return s.from_seq(lambda n: 1 if n%mod==r else 0)

def integrate(H,x):
    """y with D(y)=x and y(0)=0 (raises if it leaves the algebra)."""
    p=H.p; out={}
    def prim(i,c):
        if c==0:
            assert i+1<H.M, "integration overflow"
            return {(i+1,0):1}
        ci=pow(c,p-2,p)
        base=H.scal(ci,H.add({(i,c):1}, {(0,0):(-1 if i==0 else 0)}))
        if i==0: return base
        return H.add(base, H.scal(-ci, prim(i-1,c)))
    for (i,c),v in x.items(): out=H.add(out,H.scal(v,prim(i,c)))
    return out
def inverse_unit(H,A):
    B=H.add(A,H.scal(-1,H.one())); out=H.one(); t=H.one()
    for k in range(1,H.p):
        t=H.mul(t,H.scal(-1,B)); out=H.add(out,t)
    return out
