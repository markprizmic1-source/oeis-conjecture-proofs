exec(open('ranges.py').read().split('for p in')[0])
from sympy import bernoulli
def modp2(x,p):
    x=Fr(x); return x.numerator*pow(x.denominator,-1,p*p)%(p*p)
def modp3(x,p):
    x=Fr(x); return x.numerator*pow(x.denominator,-1,p**3)%(p**3)
for p in [7,11,13,17,19,23,29]:
    n=2*p-1
    H2=sum(Fr(1,s*s) for s in range(1,p)); H3=sum(Fr(1,s**3) for s in range(1,p))
    I=sum(term(n,k) for k in range(1,p)); III=sum(term(n,k) for k in range(p+1,2*p))
    # per-term checks mod p^3
    okI=all(modp3(term(n,k)-Fr(1,k*k)*(1-Fr(4*p,k)-12*p*p*sum(Fr(1,i*i) for i in range(1,k))),p)==0 for k in range(1,p))
    okIII=True
    for j in range(1,p):
        h2=sum(Fr(1,i*i) for i in range(1,j)); u=Fr(1,j)
        pred=-11*u**2+50*p*u**3+p*p*(68*h2*u**2-117*u**4)
        if modp3(term(n,p+j)-pred,p)!=0: okIII=False
    print(p,'termI',okI,'termIII',okIII,'I==H2',modp2(I-H2,p)==0,'III',modp2(III+11*H2-50*p*H3,p)==0)
