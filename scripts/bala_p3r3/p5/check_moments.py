# numeric check of moment relations for many integers N (incl. negative)
from moments import *
from fractions import Fraction as Fr
def gbin(x,k):  # generalized binomial for integer x
    r=Fr(1)
    for i in range(k): r=r*(x-i)/(i+1)
    return r
def F(x,k): return gbin(x,k)**2*gbin(x+k,k)
def Fp(x,k): return gbin(x,k)**2*gbin(x+k,k)**2
def supp(x): return range(0,max(x,-1-x)+1)
def frak(x,f): return sum(f(x,k) for k in supp(x))
K=14
MB=momentsB(K); MP=momentsBp(K)
ok=True
for n in list(range(-25,26)):
    for b in range(0,K+1):
        mb=sum(F(n,k)*k**b for k in supp(n))
        if b in MB:
            expr=MB[b]
            num,den=sp.fraction(sp.together(expr))
            if den.subs(N,n)!=0:
                val=expr.subs({N:n,B:frak(n,F),Bm:frak(n-1,F)})
                if sp.Rational(val)!=sp.Rational(mb.numerator,mb.denominator): ok=False;print('B fail',n,b)
        mp=sum(Fp(n,k)*k**b for k in supp(n))
        if b in MP:
            m1=sum(Fp(n,k)*k for k in supp(n))
            val=MP[b].subs({N:n,B:frak(n,Fp),Bm:frak(n-1,Fp),M1p:sp.Rational(m1.numerator,m1.denominator)})
            if sp.Rational(val)!=sp.Rational(mp.numerator,mp.denominator): ok=False;print('Bp fail',n,b)
print('moment relations OK for |N|<=25, b<=%d:'%K,ok)
# structural: N^3 | numerators (b>=3), denominators
for b in range(3,K+1):
    e=sp.together(MB[b]); num,den=sp.fraction(e)
    cB=sp.Poly(sp.expand(num).coeff(B),N); cBm=sp.Poly(sp.expand(num).coeff(Bm),N)
    lowB=min(m[0] for m in cB.monoms()); lowBm=min(m[0] for m in cBm.monoms())
    e2=sp.expand(MP[b]); 
    lowP=[min(m[0] for m in sp.Poly(e2.coeff(s),N).monoms()) for s in (B,Bm,M1p)]
    print(b,'B: N-order',lowB,lowBm,'den',sp.factor(den),'| Bp N-orders',lowP)
