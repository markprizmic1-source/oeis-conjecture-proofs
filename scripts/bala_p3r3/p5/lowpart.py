# Low part (a+b<=K) of the expansion, reduced exactly to the moment basis; certified 5-adic valuations.
import sympy as sp, pickle, sys
from moments import *
p=5
PREC,T=80,50
D=pickle.load(open('kappa_%d_%d.pkl'%(PREC,T),'rb'))
K=int(sys.argv[1]) if len(sys.argv)>1 else 10
def vi(x,prec):
    x=int(x)
    if x==0: return prec
    c=0
    while x%p==0 and c<prec: x//=p;c+=1
    return c
def vq(x,prec):  # rational with unit-or-5 denominators
    x=sp.Rational(x)
    if x==0: return prec
    a,b=int(x.p),int(x.q); c=0
    while b%p==0: b//=p;c-=1
    while a%p==0 and c<prec: a//=p;c+=1
    return c
d3=D['d'][3]
res={}
for w in ['B','Bp']:
    kap=D[w]; prec=D[w+'prec']
    M=momentsB(K) if w=='B' else momentsBp(K)
    tot=0
    for (a,b),c in kap.items():
        if a+b<=K and c: tot+=c*N**a*M[b]
    if w=='B': tot+= -3*d3*N**3*(2*B-Bm)
    else:      tot+= -sp.Rational(1,2)*d3*N**3*(17*B-Bm)   # (d3/2)N^3(17B-Bm); 1/2 unit
    if w=='B':
        Dk=5*sp.prod([N-c for c in range(1,K)])
        num=sp.expand(sp.cancel(tot*Dk))
        basis=[B,Bm]
    else:
        Dk=sp.Integer(1); num=sp.expand(tot); basis=[B,Bm,M1p]
    out={}
    for s in basis:
        poly=sp.Poly(num.coeff(s),N)
        coeffs={m[0]:co for m,co in zip(poly.monoms(),poly.coeffs())}
        vals={k:vq(co,prec-2) for k,co in sorted(coeffs.items())}
        out[str(s)]=vals
        print(w,s,'deg',poly.degree(),'v(r_k):',vals)
    res[w]=(out,str(Dk))
pickle.dump(res,open('low_K%d.pkl'%K,'wb'))
