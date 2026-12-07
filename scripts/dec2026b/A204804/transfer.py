"""Symbolic transfer matrices for tree-like convex polyominoes (row automaton).
Moves from row i to row i+1 (lengths L, L2): returns list of (ds_sign, de_sign, multiplicity-type)."""
import sympy as sp
x,u,z=sp.symbols('x u z')
def build(w, forbid_ds_neg=False):
    """Return dict of end-state g.f.s for automaton runs, cells weighted by w.
    States: (a,b,kind) kind in {'S','Lg'}; for 'Lg' also W (L-weighted)."""
    S2=w**2/(1-w); S2L=w**2*(2-w)/(1-w)**2; S3m2=w**3/(1-w)**2; S3m2L=w**3*(3-w)/(1-w)**3
    P={(a,b):sp.Symbol(f'P{a}{b}') for a in (0,1) for b in (0,1)}
    Q={(a,b):sp.Symbol(f'Q{a}{b}') for a in (0,1) for b in (0,1)}
    W={(a,b):sp.Symbol(f'W{a}{b}') for a in (0,1) for b in (0,1)}
    eqs=[]
    for a in (0,1):
        for b in (0,1):
            init=1 if (a,b)==(0,0) else 0
            rP=init*w + w*P[(a,b)]
            if b==1:
                for A in (0,1):
                    for B in (0,1):
                        if A==a: rP+=w*Q[(A,B)]                 # contraction t=0: ds=0, de<0 -> (A,1)
            if a==1:
                for A in (0,1):
                    for B in (0,1):
                        if B==b: rP+=w*Q[(A,B)]                 # contraction t=L-1: ds>0, de=0 -> (1,B)
            if (a,b)==(1,1):
                for A in (0,1):
                    for B in (0,1): rP+=w*(W[(A,B)]-2*Q[(A,B)]) # interior, multiplicity L-2
            eqs.append(sp.Eq(P[(a,b)],rP))
            rq=init*S2; rw=init*S2L
            # expansions from single rows (phase kept): t=0 (ds=0,de>0) needs b=0; t=L-1 (ds<0,de=0) needs a=0; interior needs a=b=0
            cnt=(1 if b==0 else 0)+(1 if (a==0 and not forbid_ds_neg) else 0)
            rq+=P[(a,b)]*cnt*S2; rw+=P[(a,b)]*cnt*S2L
            if (a,b)==(0,0) and not forbid_ds_neg:
                rq+=P[(0,0)]*S3m2; rw+=P[(0,0)]*S3m2L
            if (a,b)==(1,0):
                for A in (0,1): rq+=Q[(A,0)]*S2; rw+=Q[(A,0)]*S2L       # R move needs b=0 -> (1,0)
            if (a,b)==(0,1) and not forbid_ds_neg:
                for B in (0,1): rq+=Q[(0,B)]*S2; rw+=Q[(0,B)]*S2L       # L move needs a=0 -> (0,1)
            eqs.append(sp.Eq(Q[(a,b)],rq)); eqs.append(sp.Eq(W[(a,b)],rw))
    sol=sp.solve(eqs,list(P.values())+list(Q.values())+list(W.values()),dict=True)[0]
    return {k:(sp.simplify(sol[P[k]]),sp.simplify(sol[Q[k]]),sp.simplify(sol[W[k]])) for k in P}
def coeffs(e,var,N):
    s=sp.series(e,var,0,N+1).removeO(); return [s.coeff(var,n) for n in range(1,N+1)]
if __name__=="__main__":
    N=16
    G=build(x)
    f=sp.factor(sum(p+q for p,q,_ in G.values())); print("f =",f); print(coeffs(f,x,N))
    Gc=build(x,forbid_ds_neg=True)
    g=sp.factor(sum(p+q for p,q,_ in Gc.values())); print("corner g =",g); print(coeffs(g,x,N))
