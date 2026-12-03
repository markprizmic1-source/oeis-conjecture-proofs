# Analytic certification of PARI's bnf for the pure cubic field used in the 2-descent of x^3+y^3=m,
# followed by ellrank on the certified structure.
#   (1) exact checks: computed unit eps' has norm +-1; alpha_i generates g_i^{e_i}
#   (2) saturation: eps' is not a p-th power (up to sign) for all primes p <= R'/Rmin ;
#       for p | h': {-1 (p=2), eps', alpha_i (p|e_i)} independent modulo p-th powers
#       => R'=R and <g_i> has order exactly h' = prod e_i
#   (3) analytic class number formula: h*R <= S_M + tail < 2 h' R'  => h = h'
import cypari2, subprocess, sys, time, math, json
from fractions import Fraction
pari=cypari2.Pari(); pari.allocatemem(3*10**9)
# exact test that the principal ideal of a factored element equals a given ideal, by valuations at every relevant prime ideal
pari("""famideq(nf,F,J)={my(n=matsize(F)[1],N=idealnorm(nf,J),ps=[],pr,v);
  for(k=1,n, my(t=nfeltnorm(nf,F[k,1])); ps=concat(ps,factor(abs(numerator(t)))[,1]~); ps=concat(ps,factor(abs(denominator(t)))[,1]~));
  ps=concat(ps,factor(numerator(N))[,1]~); ps=concat(ps,factor(denominator(N))[,1]~); ps=Set(ps);
  for(i=1,#ps, pr=idealprimedec(nf,ps[i]);
    for(j=1,#pr, v=sum(k=1,n,F[k,2]*nfeltval(nf,F[k,1],pr[j])); if(v!=idealval(nf,J,pr[j]),return(0))));
  1}""")
def isprime(n): return bool(pari.isprime(n))
def famat_polys(name):
    """famat stored in gp variable `name` -> list of (coeffs num list (deg0..2), den, exponent)"""
    n=int(pari(f"matsize({name})[1]")); out=[]
    for k in range(1,n+1):
        g=pari(f"lift(nfbasistoalg(B,{name}[{k},1]))"); e=int(pari(f"{name}[{k},2]"))
        co=[Fraction(int(pari.numerator(pari.polcoef(g,i))),int(pari.denominator(pari.polcoef(g,i)))) for i in range(3)]
        den=1
        for c in co: den=den*c.denominator//math.gcd(den,c.denominator)
        out.append(([int(c*den) for c in co],den,e))
    return out
def evalfam(F,rho,q):
    """value of famat at x=rho mod q, or None if some factor is 0 mod q"""
    v=1
    for co,den,e in F:
        if den%q==0: return None
        t=(co[0]+co[1]*rho+co[2]*rho*rho)%q
        if t==0: return None
        t=t*pow(den,-1,q)%q
        v=v*pow(t,e%(q-1),q)%q
    return v
def certify(m, xM=6.0, verbose=True):
    t0=time.time(); log={"m":m}
    pari(f"E=ellinit([0,0,0,0,-432*{m}^2]); RI=ellrankinit(E); B=RI[3][1];")
    C=-int(pari("polcoef(B.pol,0)")); assert str(pari("B.pol"))==f"x^3 - {C}"
    d=abs(int(pari("B.disc"))); h=int(pari("B.no")); cyc=[int(c) for c in pari("B.cyc")]; R=float(pari("B.reg"))
    assert int(pari("B.r1"))==1 and int(pari("B.r2"))==1 and int(pari("B.tu[1]"))==2
    log.update(C=C,d=d,h=h,cyc=cyc,reg=R)
    # ---- (1) exact checks
    pari("U=bnfunits(B); EPS=U[1][1];")
    assert int(pari("#U[1]"))==2 and str(pari("U[1][2]"))=="Mat([-1, 1])"
    nrm=pari("prod(k=1,matsize(EPS)[1], nfeltnorm(B,EPS[k,1])^EPS[k,2])")
    assert nrm in (1,-1), nrm
    assert int(pari('famideq(B,EPS,idealhnf(B,1))'))==1
    # regulator from the factored unit, real embedding
    pari("default(realprecision,80)")
    lg=float(pari("my(th=sqrtn(%d,3)); abs(sum(k=1,matsize(EPS)[1], EPS[k,2]*log(abs(subst(lift(nfbasistoalg(B,EPS[k,1])),x,th)))))"%C))
    pari("default(realprecision,38)")
    assert abs(lg-R)<1e-6*R, (lg,R)
    FU=famat_polys("EPS"); AL=[]
    for i in range(1,len(cyc)+1):
        pari(f"IDL=idealpow(B,B.gen[{i}],B.cyc[{i}]); P=bnfisprincipal(B,IDL,5); AL{i}=P[2];")
        assert all(int(v)==0 for v in pari("P[1]"))
        ok=pari(f"famideq(B,AL{i},IDL)")
        assert int(ok)==1, ("alpha",i)
        AL.append(famat_polys(f"AL{i}"))
    log["exact_checks"]=True
    # ---- (2) saturation
    Rmin=math.log((d-24)/4)/3; kmax=int(R/Rmin)+1; log.update(Rmin=Rmin,kmax=kmax)
    hprimes=[int(p) for p in pari.factor(h)[0]] if h>1 else []
    def roots(q):
        if q%3==2: return [pow(C%q,(2*q-1)//3,q)]
        return [int(pari.lift(r)) for r in pari(f"polrootsmod(x^3-{C},{q})")]
    # small primes dividing h (and 2,3 always): rank test
    for p in sorted(set(hprimes+[2,3])):
        gens=[FU]+[AL[i] for i in range(len(cyc)) if cyc[i]%p==0]
        ncol=len(gens)+(1 if p==2 else 0)
        rows=[]; q=1; rank=0; tried=0
        while rank<ncol:
            q+=p
            if q<1000 or (C%q==0) or not isprime(q) or (d%q==0): continue
            for rho in roots(q):
                assert (rho**3-C)%q==0
                vals=[evalfam(F,rho,q) for F in gens]
                if any(v is None for v in vals): continue
                if p==2: vals=[q-1]+vals
                # dlog in mu_p
                z=1
                gq=2
                while True:
                    z=pow(gq,(q-1)//p,q)
                    if z!=1: break
                    gq+=1
                tab={pow(z,k,q):k for k in range(p)}
                rows.append([tab[pow(v,(q-1)//p,q)] for v in vals])
            tried+=1
            rank=int(pari.matrank(pari.matrix(len(rows),ncol,[x for r in rows for x in r])*pari.Mod(1,p))) if rows else 0
            if tried>400: raise RuntimeError(f"saturation fails at p={p} m={m}")
    log["sat_small"]=sorted(set(hprimes+[2,3]))
    # all primes p<=kmax : unit alone
    sieve=bytearray([1])*(kmax+1); cnt=0
    for p in range(2,kmax+1):
        if not sieve[p]: continue
        for j in range(p*p,kmax+1,p): sieve[j]=0
        if p in (2,3) or h%p==0: continue
        q=1; done=False; tries=0
        while not done:
            q+=p
            if q%3!=2 or q<1000 or C%q==0 or d%q==0 or not isprime(q): continue
            rho=pow(C%q,(2*q-1)//3,q)
            v=evalfam(FU,rho,q)
            if v is None: continue
            tries+=1
            if pow(v,(q-1)//p,q)!=1: done=True
            elif tries>60: raise RuntimeError(f"unit looks like a p-th power, p={p} m={m}")
        cnt+=1
    log["sat_unit_primes"]=cnt; log["t_sat"]=time.time()-t0
    # ---- (3) analytic bound
    f=pari.factor(C); c0=1
    for i in range(len(f[0])): c0*=int(f[0][i])**(int(f[1][i])%3)
    ram=[int(p) for p in pari.factor(d)[0] if int(p)!=3]
    three=1 if int(pari("#idealprimedec(B,3)"))==2 else 0
    while True:
        out=subprocess.run(["./lsum",str(c0),str(three),str(d),str(xM)]+[str(p) for p in ram],capture_output=True,text=True).stdout.split()
        S=float(out[3]); tail=float(out[7]); M=int(out[1])
        ratio_hi=(S+tail)/(h*R)
        if ratio_hi<1.9 or xM>12: break
        xM+=2
    log.update(M=M,S=S,tail=tail,ratio=S/(h*R),ratio_upper=ratio_hi)
    assert ratio_hi<1.9 and S/(h*R)>0.6, log
    r=pari("ellrank(RI)")
    log.update(rank_lo=int(r[0]),rank_hi=int(r[1]),t=time.time()-t0)
    return log
if __name__=="__main__":
    inf,outf=sys.argv[1],sys.argv[2]
    S=sorted(int(l.split()[0]) for l in open(inf))
    try: done=set(json.loads(l)["m"] for l in open(outf))
    except FileNotFoundError: done=set()
    out=open(outf,"a")
    for m in S:
        if m in done: continue
        try: out.write(json.dumps(certify(m))+"\n")
        except Exception as e: out.write(json.dumps({"m":m,"error":repr(e)})+"\n")
        out.flush()
